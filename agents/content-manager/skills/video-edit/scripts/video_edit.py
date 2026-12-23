#!/usr/bin/env python3
"""Cut a long recording into captioned clips. Needs ffmpeg and ffprobe.

  video_edit.py probe SOURCE
  video_edit.py transcribe SOURCE -o transcript.json [--model small] [--language en]
  video_edit.py transcribe --srt captions.srt -o transcript.json
  video_edit.py silences SOURCE [--min 0.8] [--db -35]
  video_edit.py render SPEC.json -o clip.mp4
  video_edit.py check CLIP [--aspect 9:16] [--max-seconds 90] [--sheet sheet.png]

SPEC.json (times are seconds in the source; paths are relative to the spec):
  {
    "source": "interview.mp4",
    "keep": [[62.4, 71.0], [75.2, 98.6]],     ranges to keep, in playing order
    "aspect": "9:16",                          9:16 | 1:1 | 4:5 | 16:9
    "fit": "crop",                             crop | blur (whole frame on a blurred background)
    "crop_x": 0.5,                             0 = left edge, 0.5 = centre, 1 = right edge
    "captions": "transcript.json",             leave out for no captions
    "title": "What broke first",               optional, shown for title_seconds
    "title_seconds": 3
  }

render also writes CLIP.srt, for platforms that accept a caption file.
The source is never modified. Transcribing needs `pip install faster-whisper`
(it runs locally; the first run downloads a model).
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SIZES = {"9:16": (1080, 1920), "1:1": (1080, 1080), "4:5": (1080, 1350), "16:9": (1920, 1080)}


def die(msg):
    sys.exit(f"error: {msg}")


def run(cmd, cwd=None):
    p = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, cwd=cwd)
    if p.returncode:
        die(f"{cmd[0]} failed:\n{p.stderr[-1500:]}")
    return p


def existing(path):
    p = Path(path).expanduser().resolve()
    if not p.is_file():
        die(f"no such file: {p}")
    return p


def probe(path):
    raw = json.loads(run(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", path]).stdout)
    video = next((s for s in raw["streams"] if s["codec_type"] == "video"
                  and not s.get("disposition", {}).get("attached_pic")), None)
    audio = next((s for s in raw["streams"] if s["codec_type"] == "audio"), None)
    info = {"duration": round(float(raw["format"].get("duration", 0)), 3), "has_audio": bool(audio)}
    if video:
        w, h = video["width"], video["height"]
        turn = next((int(d["rotation"]) for d in video.get("side_data_list", []) if "rotation" in d), 0)
        if abs(turn) % 180 == 90:
            w, h = h, w
        num, den = (video.get("avg_frame_rate") or "30/1").split("/")
        info.update(width=w, height=h, fps=round(int(num) / int(den), 3) if int(den) else 30.0,
                    hdr=video.get("color_transfer") in ("arib-std-b67", "smpte2084"))
    return info


def parse_time(s):
    h, m, rest = s.strip().replace(",", ".").split(":")
    return int(h) * 3600 + int(m) * 60 + float(rest)


def read_srt(path):
    segments = []
    for block in re.split(r"\n\s*\n", path.read_text(encoding="utf-8-sig").replace("\r", "")):
        lines = [l for l in block.split("\n") if l.strip()]
        i = next((n for n, l in enumerate(lines) if "-->" in l), None)
        if i is None:
            continue
        start, end = lines[i].split("-->")
        text = re.sub(r"<[^>]+>", "", " ".join(lines[i + 1:])).strip()
        if text:
            segments.append({"start": parse_time(start), "end": parse_time(end.split()[0]), "text": text})
    if not segments:
        die(f"no captions found in {path}")
    return segments


def words_of(transcript):
    """Word timings, spread evenly inside a segment when the transcript has none."""
    out = []
    for seg in transcript["segments"]:
        if seg.get("words"):
            out += [(w["start"], w["end"], w["word"].strip()) for w in seg["words"] if w["word"].strip()]
            continue
        parts = seg["text"].split()
        total = sum(len(p) + 1 for p in parts) or 1
        t = seg["start"]
        for p in parts:
            step = (seg["end"] - seg["start"]) * (len(p) + 1) / total
            out.append((t, t + step, p))
            t += step
    return out


def caption_lines(words, keep, max_chars):
    """Move words onto the cut timeline and group them into short lines."""
    placed, offset = [], 0.0
    for n, (a, b) in enumerate(keep):
        for s, e, w in words:
            if a <= (s + e) / 2 < b:
                placed.append((max(s, a) - a + offset, min(e, b) - a + offset, w, n))
        offset += b - a
    lines = []
    for s, e, w, n in placed:
        cur = lines[-1] if lines else None
        if (cur and cur["part"] == n and s - cur["end"] < 0.6
                and len(cur["text"]) + 1 + len(w) <= max_chars and cur["text"][-1] not in ".?!"):
            cur["text"] += " " + w
            cur["end"] = e
        else:
            lines.append({"start": s, "end": e, "text": w, "part": n})
    for a, b in zip(lines, lines[1:]):      # hold short gaps, never overlap
        a["end"] = b["start"] if b["start"] - a["end"] < 0.4 else min(a["end"], b["start"])
    return [l for l in lines if l["end"] > l["start"]]


def stamp(t, sep):
    units = 1000 if sep == "," else 100
    total = round(t * units)
    s, frac = divmod(total, units)
    width = 3 if units == 1000 else 2
    hours = f"{s // 3600:02d}" if sep == "," else str(s // 3600)
    return f"{hours}:{s // 60 % 60:02d}:{s % 60:02d}{sep}{frac:0{width}d}"


def ass_text(t):
    return t.replace("\\", "/").replace("{", "(").replace("}", ")").replace("\n", " ")


def write_ass(path, size, lines, title, title_seconds):
    w, h = size
    fs, tall = round(min(w, h) * 0.066), h > w
    margin = round(h * (0.22 if tall else 0.08))    # clear of the app's own buttons and text
    style = "Arial,{fs},&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,{border},{o},0,{al},{m},{m},{v},1"
    side = round(w * 0.08)
    doc = [
        "[Script Info]", "ScriptType: v4.00+", f"PlayResX: {w}", f"PlayResY: {h}", "WrapStyle: 0", "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
        "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, "
        "MarginR, MarginV, Encoding",
        "Style: Cap," + style.format(fs=fs, border=1, o=max(2, fs // 14), al=2, m=side, v=margin),
        "Style: Title," + style.format(fs=round(fs * 1.1), border=3, o=fs // 4, al=8, m=side,
                                       v=round(h * (0.14 if tall else 0.08))),
        "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
    ]
    if title:
        doc.append(f"Dialogue: 1,{stamp(0, '.')},{stamp(title_seconds, '.')},Title,,0,0,0,,{ass_text(title)}")
    for l in lines:
        doc.append(f"Dialogue: 0,{stamp(l['start'], '.')},{stamp(l['end'], '.')},Cap,,0,0,0,,{ass_text(l['text'])}")
    path.write_text("\n".join(doc) + "\n", encoding="utf-8")


def cmd_probe(a):
    print(json.dumps(probe(existing(a.source)), indent=2))


def cmd_transcribe(a):
    if a.srt:
        data = {"source": str(a.srt), "engine": "imported", "segments": read_srt(existing(a.srt))}
    else:
        if not a.source:
            die("give a SOURCE to transcribe, or --srt FILE to import")
        src = existing(a.source)
        try:
            import numpy as np
            from faster_whisper import WhisperModel
        except ImportError:
            die("faster-whisper is not installed. Run `pip install faster-whisper`, or export an SRT from your "
                "recorder or editor and use --srt.")
        if not probe(src)["has_audio"]:
            die("the source has no audio")
        pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-map", "0:a:0", "-ac", "1", "-ar", "16000",
                              "-f", "f32le", "-"], capture_output=True, check=True).stdout
        model = WhisperModel(a.model, device="auto", compute_type="auto")
        found, info = model.transcribe(np.frombuffer(pcm, np.float32), language=a.language, word_timestamps=True, vad_filter=True)
        data = {"source": str(src), "engine": f"faster-whisper {a.model}", "language": info.language, "segments": [
            {"start": round(s.start, 3), "end": round(s.end, 3), "text": s.text.strip(),
             "words": [{"start": round(float(w.start), 3), "end": round(float(w.end), 3), "word": w.word}
                       for w in s.words or []]} for s in found]}
        if not data["segments"]:
            die("no speech found")
    Path(a.out).write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"{len(data['segments'])} segments -> {a.out}")
    for s in data["segments"]:
        print(f"[{s['start']:8.2f} - {s['end']:8.2f}] {s['text']}")


def cmd_silences(a):
    src = existing(a.source)
    if not probe(src)["has_audio"]:
        die("the source has no audio")
    log = run(["ffmpeg", "-hide_banner", "-nostats", "-i", src, "-map", "0:a:0", "-af",
               f"silencedetect=noise={a.db}dB:d={a.min}", "-f", "null", "-"]).stderr
    starts = [max(0.0, float(x)) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    total = probe(src)["duration"]
    print(json.dumps([[round(s, 2), round(ends[i] if i < len(ends) else total, 2)] for i, s in enumerate(starts)]))


def cmd_render(a):
    spec_path = existing(a.spec)
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    known = {"source", "keep", "aspect", "fit", "crop_x", "captions", "title", "title_seconds"}
    if set(spec) - known:
        die(f"unknown keys in the spec: {', '.join(sorted(set(spec) - known))}")
    src = existing(spec_path.parent / spec["source"])
    out = Path(a.out).expanduser().resolve()
    if out == src:
        die("the output would overwrite the source")
    info = probe(src)
    if "width" not in info:
        die("the source has no video")
    keep = [(float(s), float(e)) for s, e in spec.get("keep") or [[0, info["duration"]]]]
    for s, e in keep:
        if not 0 <= s < e <= info["duration"] + 0.1:
            die(f"range {s}-{e} is outside the source (0-{info['duration']})")
    aspect = spec.get("aspect", "9:16")
    if aspect not in SIZES:
        die(f"aspect must be one of {', '.join(SIZES)}")
    w, h = SIZES[aspect]
    fit = spec.get("fit", "crop")
    crop_x = float(spec.get("crop_x", 0.5))
    if not 0 <= crop_x <= 1 or fit not in ("crop", "blur"):
        die("crop_x must be 0 to 1, and fit must be crop or blur")
    fps = info["fps"] if 1 <= info["fps"] <= 60 else 30

    g, audio = [], info["has_audio"]
    for i, (s, e) in enumerate(keep):
        g.append(f"[0:v:0]trim={s}:{e},setpts=PTS-STARTPTS,fps={fps}[v{i}]")
        if audio:
            fade = min(0.015, (e - s) / 4)
            g.append(f"[0:a:0]atrim={s}:{e},asetpts=PTS-STARTPTS,afade=t=in:d={fade},"
                     f"afade=t=out:st={e - s - fade}:d={fade}[a{i}]")
    g.append("".join(f"[v{i}]" + (f"[a{i}]" if audio else "") for i in range(len(keep)))
             + f"concat=n={len(keep)}:v=1:a={int(audio)}[vc]" + ("[ac]" if audio else ""))
    base = "[vc]"
    if info["hdr"]:
        if " zscale " not in run(["ffmpeg", "-hide_banner", "-filters"]).stdout:
            die("this is an HDR recording and your ffmpeg has no zscale filter, so colours would look washed out. "
                "Export an SDR copy from the phone or editor first.")
        g.append("[vc]zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,"
                 "zscale=t=bt709:m=bt709:r=tv,format=yuv420p[vt]")
        base = "[vt]"
    if fit == "crop":
        g.append(f"{base}scale={w}:{h}:force_original_aspect_ratio=increase,"
                 f"crop={w}:{h}:(iw-{w})*{crop_x}:(ih-{h})/2,setsar=1[vf]")
    else:
        g.append(f"{base}split[b0][f0];[b0]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},"
                 f"boxblur=30:2,eq=brightness=-0.15[b1];[f0]scale={w}:{h}:force_original_aspect_ratio=decrease[f1];"
                 f"[b1][f1]overlay=(W-w)/2:(H-h)/2,setsar=1[vf]")

    lines = []
    if spec.get("captions"):
        transcript = json.loads(existing(spec_path.parent / spec["captions"]).read_text(encoding="utf-8"))
        lines = caption_lines(words_of(transcript), keep, 24 if w <= h else 42)
        if not lines:
            die("the transcript has no words inside the kept ranges")
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        last = "[vf]"
        if lines or spec.get("title"):
            write_ass(Path(tmp) / "text.ass", (w, h), lines, spec.get("title"), float(spec.get("title_seconds", 3)))
            g.append("[vf]ass=text.ass[vo]")
            last = "[vo]"
        g.append(f"{last}format=yuv420p[vx]")
        cmd = ["ffmpeg", "-y", "-v", "error", "-i", src]
        if audio:
            g.append("[ac]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[ax]")
        cmd += ["-filter_complex", ";".join(g), "-map", "[vx]"]
        cmd += ["-map", "[ax]", "-c:a", "aac", "-b:a", "192k"] if audio else []
        part = Path(tmp) / "out.mp4"
        cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "19", "-colorspace", "bt709", "-color_primaries",
                "bt709", "-color_trc", "bt709", "-map_metadata", "-1", "-movflags", "+faststart", part]
        run(cmd, cwd=tmp)
        shutil.move(part, out)
    if lines:
        out.with_suffix(".srt").write_text("\n".join(
            f"{i}\n{stamp(l['start'], ',')} --> {stamp(l['end'], ',')}\n{l['text']}\n"
            for i, l in enumerate(lines, 1)), encoding="utf-8")
    print(json.dumps({"output": str(out), "captions": len(lines), **probe(out)}, indent=2))


def cmd_check(a):
    clip = existing(a.clip)
    info, problems = probe(clip), []
    if "width" not in info:
        die("no video stream")
    if a.aspect:
        x, y = map(int, a.aspect.split(":"))
        if abs(info["width"] / info["height"] - x / y) > 0.01:
            problems.append(f"aspect is {info['width']}x{info['height']}, expected {a.aspect}")
    if a.max_seconds and info["duration"] > a.max_seconds:
        problems.append(f"{info['duration']}s is longer than {a.max_seconds}s")
    log = run(["ffmpeg", "-hide_banner", "-nostats", "-i", clip, "-map", "0:v:0", "-vf",
               "blackdetect=d=0.3:pix_th=0.1", "-f", "null", "-"]).stderr
    black = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", log)
    if black:
        problems.append(f"black frames at {', '.join('-'.join(b) for b in black)}")
    if info["has_audio"]:
        log = run(["ffmpeg", "-hide_banner", "-nostats", "-i", clip, "-map", "0:a:0", "-af", "ebur128", "-f", "null",
                   "-"]).stderr
        info["loudness_lufs"] = float(re.findall(r"I:\s+(-?[\d.]+|-inf) LUFS", log)[-1])
        if not -20 <= info["loudness_lufs"] <= -10:
            problems.append(f"loudness {info['loudness_lufs']} LUFS, aim for about -14")
    else:
        problems.append("no audio")
    if a.sheet:
        step = max(info["duration"], 0.1) / 9.5
        run(["ffmpeg", "-y", "-v", "error", "-i", clip, "-vf",
             f"fps=1/{step:.4f}:start_time=0:round=down,scale=360:-2,tile=3x3", "-frames:v", "1", a.sheet])
        info["sheet"] = str(Path(a.sheet).resolve())
    print(json.dumps({**info, "problems": problems, "ok": not problems}, indent=2))
    return 1 if problems else 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("probe"); c.add_argument("source"); c.set_defaults(fn=cmd_probe)
    c = sub.add_parser("transcribe"); c.add_argument("source", nargs="?"); c.add_argument("--srt")
    c.add_argument("-o", "--out", required=True); c.add_argument("--model", default="small")
    c.add_argument("--language"); c.set_defaults(fn=cmd_transcribe)
    c = sub.add_parser("silences"); c.add_argument("source"); c.add_argument("--min", type=float, default=0.8)
    c.add_argument("--db", type=float, default=-35); c.set_defaults(fn=cmd_silences)
    c = sub.add_parser("render"); c.add_argument("spec"); c.add_argument("-o", "--out", required=True)
    c.set_defaults(fn=cmd_render)
    c = sub.add_parser("check"); c.add_argument("clip"); c.add_argument("--aspect", choices=SIZES)
    c.add_argument("--max-seconds", type=float); c.add_argument("--sheet"); c.set_defaults(fn=cmd_check)
    a = p.parse_args()
    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            die(f"{tool} is not installed (https://ffmpeg.org/download.html)")
    return a.fn(a) or 0


if __name__ == "__main__":
    sys.exit(main())
