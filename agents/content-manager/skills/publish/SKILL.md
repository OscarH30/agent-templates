---
name: publish
description: Use to record the owner's approvals and publish or schedule approved content on any connected platform, then confirm it is live. Triggers on an approval reply, the daily publishing routine, and "post this".
license: MIT
---

# Approve and publish

Publish only what the owner approved, exactly as they saw it, once.

`scripts/content_queue.py` in this skill keeps the record. It ties each approval to
the exact text, media, platform and time, and refuses to release anything changed
or already sent. Run it from the folder that holds `brain/`; `--help` lists every
command. It never contacts a platform; you do that with your connected tools.

**No shell?** Keep the same fields in a table (id, version, platform, slot, state,
owner's words, post ID, URL) and follow the same steps.

## 1. Draft

```bash
python3 <skill>/scripts/content_queue.py add W10-L1 --platform linkedin \
  --text workspace/weeks/2026-W10/posts/W10-L1.md --slot 2026-03-02T08:00-06:00 \
  --media workspace/weeks/2026-W10/photo.jpg
```

YouTube needs `--extra title="…"`. Put a first comment or link in `--extra` too, so
it is part of what gets approved. If anything changes, use `update`: new version,
new approval.

## 2. Approve

Check that the message was typed by the owner, in the approval chat, after you
showed this version. Then record their words:

```bash
python3 <skill>/scripts/content_queue.py approve W10-L1 --version 1 --quote "approve all W10"
```

- "Approve 1, change 2 to…": approve the first. Make only that change to the
  second and show it again.
- "Looks good" with several versions open, or "approve if…": ask which, or make the
  change and ask again.
- Save the owner's edits to `brain/edits.md`.

## 3. Send

```bash
python3 <skill>/scripts/content_queue.py due
```

For each ID under `send`:

1. **Check the account.** The channel must match `brain/access.md` by ID and name.
2. **Upload the media** by the tool's own method, and get everything ready.
3. `begin <id>` as the last step before sending. Use the text it prints, unchanged.
   If it refuses, stop.
4. **Create the post** at the slot time, one call.
5. **Record it** at once: `record <id> scheduled --ref <post id>`, or `published`
   with `--url` if it went straight out.

If the platform clearly rejected it, `record <id> failed --note "<error>"`, fix the
cause, then `retry` once. If you **do not know** (a timeout, a lost connection),
`record <id> unverified` and look at the account. Never send again to find out.

With a scheduler, load approved items ahead of time. Posting directly, use
`due --horizon 1` close to each slot.

## 4. Verify

`due` lists posts whose time has passed under `verify`. For each, get the status
from the tool **and** open the public link. Check the right account, whole text,
media playing, and no duplicate. Then `record <id> published --url <link>`.

"Scheduled" is not live, and neither is "sent" when the tool only sends the owner a
reminder to post. Say which one it is.

## 5. Things that catch people out

These were true when written. Check the tool's own description of each channel.

- **Reminder only:** through Buffer, personal Instagram profiles and Facebook groups
  cannot be posted to automatically. A Business or Creator account can.
- **LinkedIn articles** cannot be published by most tools. Hand over title, subtitle,
  cover and body ready to paste. A PDF carousel must be the only attachment.
- **TikTok** through a self-hosted app that TikTok has not audited can only post
  privately. A scheduler with an audited app avoids this.
- **YouTube** needs a title, a category and one video. Set "made for kids" and any
  paid promotion honestly; ask the owner.
- **Realistic AI media** needs the platform's AI label.

## 6. No publishing tool

Put each approved item in `workspace/weeks/<week>/ready/<date>-<platform>/`: the
text, the media, and one line of steps. On the day, run `begin` and hand it to the
owner. When they say it is up, open the link, then `record <id> published --ref
manual --url <link>`.

## Report

What is scheduled, what is live with links, what failed with the exact error, and
what needs them. Replies and comments: draft answers, never send them. If someone
asks to buy, tell the owner the same day.
