#!/usr/bin/env python3
"""End-to-end tests for the content manager's two scripts, on generated video. Needs ffmpeg."""
import datetime as dt
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILLS = Path(__file__).resolve().parent.parent / "agents/content-manager/skills"
VIDEO = SKILLS / "video-edit/scripts/video_edit.py"
QUEUE = SKILLS / "publish/scripts/content_queue.py"


class Base(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.dir = Path(t.name)

    def call(self, script, *args, ok=True):
        p = subprocess.run([sys.executable, script, *map(str, args)], cwd=self.dir, capture_output=True, text=True)
        self.assertEqual(p.returncode == 0, ok, p.stdout + p.stderr)
        return p.stdout if ok else p.stdout + p.stderr


class Video(Base):
    def source(self, name="in.mp4", audio=True, extra=()):
        cmd = ["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "testsrc2=s=1280x720:r=30:d=12"]
        if audio:
            cmd += ["-f", "lavfi", "-i", "aevalsrc='0.2*sin(880*t)*(1-between(t,4,6))':d=12"]
        subprocess.run([*cmd, "-c:v", "libx264", "-pix_fmt", "yuv420p", *extra, self.dir / name], check=True)

    def render(self, **spec):
        (self.dir / "spec.json").write_text(json.dumps({"source": "in.mp4", **spec}))
        return json.loads(self.call(VIDEO, "render", "spec.json", "-o", "out.mp4"))

    def test_cut_caption_and_check(self):
        self.source()
        (self.dir / "c.srt").write_text(
            "1\n00:00:01,000 --> 00:00:03,000\nFirst kept line.\n\n"
            "2\n00:00:04,200 --> 00:00:05,800\nremoved words\n\n"
            "3\n00:00:07,000 --> 00:00:09,000\nSecond {kept} line\n")
        self.call(VIDEO, "transcribe", "--srt", "c.srt", "-o", "t.json")
        r = self.render(keep=[[1, 4], [6, 10]], aspect="9:16", captions="t.json", title="It's 50%: a, b")
        self.assertEqual((r["width"], r["height"]), (1080, 1920))
        self.assertAlmostEqual(r["duration"], 7, delta=0.15)
        srt = (self.dir / "out.srt").read_text()
        self.assertNotIn("removed", srt)
        self.assertIn("00:00:04,000", srt)          # 7.0s in the source is 4.0s after the cut
        c = json.loads(self.call(VIDEO, "check", "out.mp4", "--aspect", "9:16", "--max-seconds", 90,
                                 "--sheet", "sheet.png"))
        self.assertTrue(c["ok"] and (self.dir / "sheet.png").stat().st_size)
        self.call(VIDEO, "check", "out.mp4", "--aspect", "1:1", ok=False)

    def test_silence_blur_and_no_audio(self):
        self.source()
        s = json.loads(self.call(VIDEO, "silences", "in.mp4"))
        self.assertEqual(len(s), 1)
        self.assertAlmostEqual(s[0][0], 4, delta=0.1)
        self.assertEqual(self.render(aspect="1:1", fit="blur")["width"], 1080)
        self.source(audio=False)
        self.assertFalse(self.render(keep=[[0, 2]], aspect="4:5")["has_audio"])

    def test_hdr_and_bad_input(self):
        self.source(extra=["-x264-params", "colorprim=bt2020:transfer=arib-std-b67:colormatrix=bt2020nc"])
        self.assertTrue(json.loads(self.call(VIDEO, "probe", "in.mp4"))["hdr"])
        self.assertFalse(self.render(keep=[[0, 2]])["hdr"])
        (self.dir / "spec.json").write_text('{"source": "in.mp4", "keep": [[5, 50]]}')
        self.call(VIDEO, "render", "spec.json", "-o", "x.mp4", ok=False)
        (self.dir / "spec.json").write_text('{"source": "in.mp4"}')
        self.call(VIDEO, "render", "spec.json", "-o", "in.mp4", ok=False)


class Queue(Base):
    def setUp(self):
        super().setUp()
        (self.dir / "brain").mkdir()
        (self.dir / "a.md").write_text("Hello")

    def q(self, *args, ok=True):
        return self.call(QUEUE, *args, ok=ok)

    def add(self, item="A1", hours=5, platform="linkedin", *more, ok=True):
        slot = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=hours)).isoformat(timespec="seconds")
        return self.q("add", item, "--platform", platform, "--text", "a.md", "--slot", slot, *more, ok=ok)

    def due(self, *args):
        return json.loads(self.q("due", *args))

    def test_happy_path_never_sends_twice(self):
        self.add()
        self.q("begin", "A1", ok=False)
        self.q("approve", "A1", "--version", 2, "--quote", "approve", ok=False)
        self.q("approve", "A1", "--version", 1, "--quote", "approve A1 v1")
        self.assertEqual(self.due()["send"], ["A1"])
        self.assertEqual(self.due("--horizon", 1)["send"], [])
        self.assertEqual(json.loads(self.q("begin", "A1"))["text"], "Hello")
        self.q("begin", "A1", ok=False)
        self.q("record", "A1", "scheduled", ok=False)
        self.q("record", "A1", "scheduled", "--ref", "p1")
        self.q("record", "A1", "published", "--url", "https://example.com/p1")
        self.q("update", "A1", ok=False)

    def test_edit_after_approval_blocks(self):
        (self.dir / "m.png").write_bytes(b"one")
        self.add("A1", 5, "instagram", "--media", "m.png")
        self.q("approve", "A1", "--version", 1, "--quote", "yes A1 v1")
        (self.dir / "m.png").write_bytes(b"two")
        self.assertEqual(self.due()["changed"], ["A1"])
        self.q("begin", "A1", ok=False)
        self.q("update", "A1")
        self.q("begin", "A1", ok=False)

    def test_unknown_outcome_and_missed(self):
        self.add("A1"); self.add("A2", -3)
        for i in ("A1", "A2"):
            self.q("approve", i, "--version", 1, "--quote", f"approve {i} v1")
        self.q("begin", "A1")
        self.q("record", "A1", "unverified", "--note", "timeout")
        self.q("retry", "A1", ok=False)
        d = self.due()
        self.assertEqual((d["stuck"], d["missed"], d["send"]), (["A1"], ["A2"], []))
        self.q("begin", "A2", ok=False)

    def test_limits(self):
        self.add("B1", 5, "instagram", ok=False)
        (self.dir / "a.md").write_text("x" * 281)
        self.add("B2", 5, "x", ok=False)
        self.q("add", "B3", "--platform", "linkedin", "--text", "a.md", "--slot", "2030-01-01T08:00", ok=False)


if __name__ == "__main__":
    unittest.main()
