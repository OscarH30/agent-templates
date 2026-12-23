---
name: video-edit
description: Use to edit video - find the best moments in a recording, cut out mistakes and pauses, reframe for vertical or square, add captions and a title, and check the result. Triggers on "make clips", "edit this video", "add captions", "turn this into a reel".
license: MIT
---

# Edit video

`scripts/video_edit.py` in this skill does the cutting, reframing, captions, sound
level and checks. It needs a shell, ffmpeg and ffprobe. Run it with `--help` for
every option.

**No shell?** Use a video tool from `TOOLS.md`, or give the owner an edit sheet:
clip name, start and end, words to cut, title, and the caption text. Say plainly
which one you did.

Originals are read-only. Work in `workspace/weeks/<week>/video/`.

## 1. Look and transcribe

```bash
python3 scripts/video_edit.py probe interview.mp4
python3 scripts/video_edit.py transcribe interview.mp4 -o transcript.json
python3 scripts/video_edit.py transcribe --srt from-recorder.srt -o transcript.json
```

Transcribing is local and needs `pip install faster-whisper`. Ask before
installing. If the recorder already gives an SRT with times, import that instead.

Fix names and jargon in the transcript before making captions. Correct what was
misheard; never improve what was said.

## 2. Choose clips

A good clip is 20 to 60 seconds, makes sense to someone who saw nothing else, and
earns attention in its first two seconds. Start on the strongest true sentence,
not on "so, yeah, I think". End when the point lands.

## 3. Cut

```bash
python3 scripts/video_edit.py silences interview.mp4 --min 0.8
```

Write one spec per clip, using transcript times. Leave about 0.15 seconds around
words.

```json
{
  "source": "interview.mp4",
  "keep": [[62.4, 71.0], [75.2, 98.6]],
  "aspect": "9:16",
  "crop_x": 0.5,
  "captions": "transcript.json",
  "title": "The fix that cost us a week"
}
```

- Cut false starts, long pauses, and anything private said on camera.
- **Never change the meaning.** Keep "but" and "only if". If a cut hides a
  condition or answers a different question, do not make it.
- `fit: "blur"` keeps a whole wide shot, for screens or two people. `crop_x` moves
  the crop toward the speaker: look at a frame first.
- Check the frame for screens, whiteboards, badges, faces of other people, and
  addresses.

| Aspect | For |
|---|---|
| 9:16 | TikTok, Reels, Shorts, Stories |
| 4:5 or 1:1 | LinkedIn, Instagram and Facebook feeds |
| 16:9 | YouTube, website |

## 4. Render and check

```bash
python3 scripts/video_edit.py render clip-1.json -o clip-1.mp4
python3 scripts/video_edit.py check clip-1.mp4 --aspect 9:16 --max-seconds 90 --sheet clip-1.png
```

Then **look** at the contact sheet: face in frame, captions readable and not over
the mouth, title not cut off. Read the `.srt` against the transcript. The script
cannot hear: if you cannot listen either, tell the owner which joins to check.

It does not add music, b-roll, zooms or motion graphics. If the owner wants those,
use a video tool from `TOOLS.md`, with music licensed for business use.

## 5. Deliver

The clip, its `.srt`, a cover frame, the source times used, and anything the owner
should hear before approving. The clip they approve is the exact file you publish;
a new render needs a new yes.
