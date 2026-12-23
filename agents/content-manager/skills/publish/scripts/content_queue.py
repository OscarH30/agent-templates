#!/usr/bin/env python3
"""The approval and publishing record. It never talks to a social network.

An approval is tied to the exact text, media, platform and time that were shown.
Change any of them and the item is a draft again.

  content_queue.py add ID --platform linkedin --text post.md --slot 2026-03-04T08:00-06:00
                          [--media clip.mp4 ...] [--extra title="..."] [--limit N]
  content_queue.py update ID [same options]        new version, back to draft
  content_queue.py approve ID --version N --quote "approve A1 v1"
  content_queue.py list
  content_queue.py due [--horizon HOURS]           what to send, verify or report
  content_queue.py begin ID                        claim it, right before sending
  content_queue.py record ID scheduled|published --ref POST_ID [--url URL]
  content_queue.py record ID failed|unverified --note "exact error"
  content_queue.py retry ID                        only after a confirmed failure
  content_queue.py cancel ID

States: draft -> approved -> sending -> scheduled -> published
        sending -> failed      the platform rejected it, nothing was created
        sending -> unverified  the outcome is unknown; look at the account, never resend
Run it from the folder that holds brain/. The record is workspace/queue.json.
"""
import argparse
import contextlib
import datetime as dt
import hashlib
import json
import os
import sys
from pathlib import Path

QUEUE = Path("workspace/queue.json")
LIMITS = {"linkedin": 3000, "instagram": 2200, "facebook": 5000, "tiktok": 2200, "youtube": 5000,
          "x": 280, "threads": 500, "bluesky": 300, "pinterest": 500, "mastodon": 500,
          "google_business": 1500, "newsletter": 0, "blog": 0}
NEEDS_MEDIA = {"instagram", "tiktok", "youtube", "pinterest"}
MOVES = {"scheduled": {"sending", "unverified"}, "published": {"sending", "scheduled", "unverified"},
         "failed": {"sending", "scheduled", "unverified"}, "unverified": {"sending", "scheduled"}}


def die(msg):
    sys.exit(f"error: {msg}")


def now():
    return dt.datetime.now(dt.timezone.utc)


@contextlib.contextmanager
def queue(write=True):
    if not Path("brain").is_dir():
        die("run this from the folder that holds brain/")
    QUEUE.parent.mkdir(exist_ok=True)
    lock = QUEUE.with_suffix(".lock")
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL)
    except FileExistsError:
        die(f"another run is using the queue. If none is, delete {lock}")
    try:
        data = json.loads(QUEUE.read_text(encoding="utf-8")) if QUEUE.exists() else {}
        yield data
        if write:
            tmp = QUEUE.with_suffix(".tmp")
            tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
            os.replace(tmp, QUEUE)
    finally:
        os.close(fd)
        lock.unlink()


def get(data, item_id):
    return data.get(item_id) or die(f"no item called {item_id}")


def note(item, event, **more):
    item.setdefault("log", []).append({"at": now().isoformat(timespec="seconds"), "event": event, **more})


def fingerprint(item):
    h = hashlib.sha256()
    for f in ("platform", "slot", "extra"):
        h.update(json.dumps(item[f], sort_keys=True).encode() + b"\0")
    for path in [item["text"], *item["media"]]:
        if not Path(path).is_file():
            die(f"missing file: {path}")
        with open(path, "rb") as fh:
            h.update(hashlib.file_digest(fh, "sha256").digest() if hasattr(hashlib, "file_digest")
                     else hashlib.sha256(fh.read()).digest())
    return h.hexdigest()


def fill(item, a):
    for field in ("platform", "text", "slot", "limit"):
        if getattr(a, field) is not None:
            item[field] = getattr(a, field)
    if a.media is not None:
        item["media"] = a.media
    if a.extra is not None:
        bad = [e for e in a.extra if "=" not in e]
        if bad:
            die(f"--extra needs name=value, got {bad[0]}")
        item["extra"] = dict(e.split("=", 1) for e in a.extra)
    try:
        slot = dt.datetime.fromisoformat(item["slot"])
    except ValueError:
        die("--slot must look like 2026-03-04T08:00-06:00")
    if slot.tzinfo is None:
        die("--slot needs a UTC offset, for example 2026-03-04T08:00-06:00")
    item["hash"] = fingerprint(item)
    text = Path(item["text"]).read_text(encoding="utf-8").strip()
    limit = item.get("limit") or LIMITS[item["platform"]]
    if limit and len(text) > limit:
        die(f"{len(text)} characters; the {item['platform']} limit is {limit}")
    if item["platform"] in NEEDS_MEDIA and not item["media"]:
        die(f"{item['platform']} needs an image or video")
    if not text and not item["media"]:
        die("nothing to post")
    if item["platform"] == "youtube" and not 0 < len(item["extra"].get("title", "")) <= 100:
        die('youtube needs --extra title="..." of 1 to 100 characters')
    item.update(state="draft", approval=None, version=item.get("version", 0) + 1)
    note(item, f"v{item['version']} drafted")


def cmd_add(a):
    if a.platform is None or a.text is None or a.slot is None:
        die("add needs --platform, --text and --slot")
    with queue() as q:
        if a.id in q:
            die(f"{a.id} exists; use update")
        item = {"media": [], "extra": {}}
        fill(item, a)
        q[a.id] = item
    print(f"{a.id} v1 draft")


def cmd_update(a):
    with queue() as q:
        item = get(q, a.id)
        if item["state"] not in ("draft", "approved", "failed"):
            die(f"{a.id} is {item['state']}; it can't be changed here")
        fill(item, a)
        print(f"{a.id} v{item['version']} draft, needs a new approval")


def cmd_approve(a):
    if not a.quote.strip():
        die("--quote must hold the owner's own words")
    with queue() as q:
        item = get(q, a.id)
        if item["state"] != "draft":
            die(f"{a.id} is {item['state']}, not a draft")
        if a.version != item["version"]:
            die(f"the current version is v{item['version']}, not v{a.version}")
        if fingerprint(item) != item["hash"]:
            die("the files changed after this version was drafted. Run update and show it again")
        item.update(state="approved", approval={"quote": a.quote, "version": a.version, "hash": item["hash"]})
        note(item, "approved", quote=a.quote)
    print(f"{a.id} v{a.version} approved")


def cmd_list(a):
    with queue(write=False) as q:
        for k, i in sorted(q.items(), key=lambda kv: dt.datetime.fromisoformat(kv[1]["slot"])):
            print(f"{i['slot']}  {i['platform']:<15} {i['state']:<10} {k} v{i['version']}  {i.get('url', '')}")


def cmd_due(a):
    out = {"send": [], "missed": [], "changed": [], "verify": [], "stuck": []}
    t = now()
    with queue(write=False) as q:
        for k, i in q.items():
            slot = dt.datetime.fromisoformat(i["slot"])
            if i["state"] == "approved":
                files_ok = all(Path(p).is_file() for p in [i["text"], *i["media"]])
                if not files_ok or fingerprint(i) != i["approval"]["hash"]:
                    out["changed"].append(k)
                elif slot < t - dt.timedelta(hours=1):
                    out["missed"].append(k)
                elif a.horizon is None or slot <= t + dt.timedelta(hours=a.horizon):
                    out["send"].append(k)
            elif i["state"] == "scheduled" and slot <= t:
                out["verify"].append(k)
            elif i["state"] in ("sending", "unverified"):
                out["stuck"].append(k)
    print(json.dumps(out, indent=2))


def cmd_begin(a):
    with queue() as q:
        item = get(q, a.id)
        if item["state"] != "approved":
            die(f"{a.id} is {item['state']}, not approved. Do not send it")
        if fingerprint(item) != item["approval"]["hash"]:
            die("the content changed after approval. Do not send it")
        if dt.datetime.fromisoformat(item["slot"]) < now() - dt.timedelta(hours=1):
            die("its time has passed. Ask the owner for a new one")
        item["state"] = "sending"
        note(item, "sending")
        print(json.dumps({"id": a.id, "platform": item["platform"], "slot": item["slot"], "extra": item["extra"],
                          "media": [str(Path(m).resolve()) for m in item["media"]],
                          "text": Path(item["text"]).read_text(encoding="utf-8").strip()},
                         indent=2, ensure_ascii=False))


def cmd_record(a):
    with queue() as q:
        item = get(q, a.id)
        if item["state"] not in MOVES[a.state]:
            die(f"{a.id} is {item['state']}; it can't become {a.state}")
        if a.state in ("scheduled", "published") and not (a.ref or item.get("ref")):
            die("--ref is required: the id the platform or scheduler returned")
        if a.state in ("failed", "unverified") and not a.note:
            die("--note is required: the exact error")
        item["state"] = a.state
        item.update({k: v for k, v in (("ref", a.ref), ("url", a.url)) if v})
        note(item, a.state, ref=a.ref, url=a.url, note=a.note)
    print(f"{a.id} {a.state}")


def cmd_retry(a):
    with queue() as q:
        item = get(q, a.id)
        if item["state"] != "failed":
            die(f"{a.id} is {item['state']}; only a confirmed failure can be retried")
        item["state"] = "approved"
        note(item, "retry")
    print(f"{a.id} approved again, same version")


def cmd_cancel(a):
    with queue() as q:
        item = get(q, a.id)
        if item["state"] not in ("draft", "approved", "failed"):
            die(f"{a.id} is {item['state']}. Remove it at the scheduler or platform first, then record failed")
        item["state"] = "cancelled"
        note(item, "cancelled")
    print(f"{a.id} cancelled")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    for name, fn in (("add", cmd_add), ("update", cmd_update)):
        c = sub.add_parser(name); c.add_argument("id"); c.add_argument("--platform", choices=LIMITS)
        c.add_argument("--text"); c.add_argument("--slot"); c.add_argument("--media", nargs="*")
        c.add_argument("--extra", action="append"); c.add_argument("--limit", type=int); c.set_defaults(fn=fn)
    c = sub.add_parser("approve"); c.add_argument("id"); c.add_argument("--version", type=int, required=True)
    c.add_argument("--quote", required=True); c.set_defaults(fn=cmd_approve)
    c = sub.add_parser("list"); c.set_defaults(fn=cmd_list)
    c = sub.add_parser("due"); c.add_argument("--horizon", type=float); c.set_defaults(fn=cmd_due)
    c = sub.add_parser("record"); c.add_argument("id"); c.add_argument("state", choices=MOVES)
    c.add_argument("--ref"); c.add_argument("--url"); c.add_argument("--note"); c.set_defaults(fn=cmd_record)
    for name, fn in (("begin", cmd_begin), ("retry", cmd_retry), ("cancel", cmd_cancel)):
        c = sub.add_parser(name); c.add_argument("id"); c.set_defaults(fn=fn)
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
