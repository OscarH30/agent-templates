---
name: content-qa
description: Use before any content is shown for approval - an independent pass/fail check for invented claims, private details, AI-sounding writing, media rights, misleading cuts and platform fit. Returns verdicts, never rewrites.
license: MIT
---

# Content check

Run this in a fresh context: a subagent, a new chat, or a second model. The writer
is the worst person to check the writing. If you must do it yourself, say so in the
report.

Read only the items, their notes, the transcript, `brain/business.md` and
`brain/voice.md`. Do not fix anything. For each item return:

```json
{"id": "W10-L1", "version": 1, "verdict": "FAIL",
 "failures": [{"rule": 1, "span": "exact words", "why": "not in the transcript"}],
 "voice": 4}
```

Any hit is a FAIL unless it says WARN. If you could not check something, it fails.

1. **Unsourced:** a fact, number, result, quote or first-person event not found in
   the transcript or an opened source.
2. **Private:** a client, employee, address, screen or detail not cleared in
   `brain/business.md`, or an "anonymous" story someone could still identify.
3. **Forbidden claims:** anything on the list, any guarantee, or legal, medical or
   financial advice.
4. **Meaning:** a post or cut that says more, or something other, than the owner
   said. Compare clips with the full passage around them.
5. **Sounds generated:** any phrase on the never list in `owner-voice`. Other tells:
   WARN for one, FAIL for two.
6. **Bait:** "agree?", "comment YES", "tag someone", invented urgency.
7. **No point:** nothing specific in the first line, or no opinion anywhere.
8. **Voice:** score 1 to 5 against `brain/voice.md`. 2 or less fails.
9. **Offer:** more calls to action than `cta_max_per_week`, or a pushy one.
10. **Media:** no proof of rights, wrong shape, claims a scene the picture does not
    show, a generated real person, or missing alt text (WARN).
11. **Captions:** a wrong word that changes the meaning, or a misspelled name.
12. **Fit:** over the platform limit, no media where it is required, or the same
    text pasted across platforms.
13. **Links:** every link opened, and goes where it says.

A false PASS puts something embarrassing under the owner's name. When unsure, fail
it and say why in one line.
