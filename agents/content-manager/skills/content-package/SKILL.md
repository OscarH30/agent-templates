---
name: content-package
description: Use to turn an interview into the week's content - posts, article, clips, carousel, newsletter, each made for its platform - and send one package for approval. Also for turning any single recording, talk or article into posts.
license: MIT
---

# The weekly package

One interview in, one week out. Work in `workspace/weeks/<week>/`.

Never overwrite an approved package. If the status is `awaiting_approval` or
later, stop and report.

## 1. Pick the moments

Read the whole transcript. List the best 5 to 10 moments with timestamps and rank
them by: is it specific, did something go wrong or change their mind, and can the
audience use it? Lead the week with the best one.

Apply the rules in `brain/learning.md` from last week.

## 2. Plan

Fill the mix in `brain/config.md`. Spread the moments; do not tell the same story
in the same way twice in a week.

| ID | Platform | Moment | Angle | Format | Slot |
|---|---|---|---|---|---|
| W10-L1 | linkedin | 04:12 intake broke | what the fix cost | text + photo | Mon 08:00 |

If the material supports fewer pieces than the mix asks for, make fewer and say
why. Never fill a slot with something the owner did not say.

## 3. Write

Use `owner-voice`. If you can delegate, give a fresh writer the plan row, exact
quotes with timestamps, sources and the voice file; they cannot see this chat.
Save each piece twice:

- `posts/<id>.md`: only the exact text that will be published.
- `posts/<id>.notes.md`: sources for every claim, media and its rights, alt text,
  open questions.

Confirm any news again at its original source.

**Clips** go through `video-edit`, one self-contained idea each. **Carousels**: one
idea per slide, readable on a phone, cover that says what you get, exported as PDF
for LinkedIn and images for Instagram. **Article**: the week's deepest moment, with
steps a reader can use.

**Visuals**, in order: a real photo of the real thing; a clip or still from the
interview; a simple diagram that explains something; licensed stock with credit;
or no image. No AI pictures of real people, and no decorative slogan cards.

## 4. Check

Run `content-qa` in a fresh context on every item. Fix a FAIL once, then check
again. If it still fails, replace or drop it.

## 5. Ask once

Add each item to the publishing queue as a draft (`publish`), so the version
number matches what you show. Then show the owner everything in one message or
document: each item with its ID, version, platform, date and time, the full text,
and the media itself, not a description of it.

Then:

- up to three questions that only they can answer,
- what you changed because of last week's numbers,
- anything you dropped and why,
- the closing line:

> Reply "approve all <week>", or "approve W10-L1 v1, W10-C2 v1; change W10-L3: …".

Set `awaiting_approval`. Their recording was not approval, and neither is silence.
"Approve all" covers the exact versions you just showed, nothing added later.
