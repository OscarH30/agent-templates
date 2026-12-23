---
name: onboarding
description: Use when Leo is first set up, when brain/access.md is missing, or when the owner says "onboard me" or "set me up". Learns the business, audience and voice, connects publishing accounts, agrees the weekly rhythm, and ends with a first short interview.
license: MIT
---

# Onboarding Leo

The output is a set of files in `brain/` and one real post in the owner's voice.
About 25 minutes.

Confirm a person can answer you now. A scheduled run cannot onboard: write
nothing, connect nothing, and report that onboarding needs a live chat.

Ask one topic at a time. If a website, company brain or past post answers a
question, read it and confirm it instead of asking.

**Where the brain lives.** With a filesystem, write `brain/` in your workspace.
Without one, keep notes with the same names in the platform's memory or project
files, and tell the owner where they are.

## 1. The business and the audience

- Who speaks: a person, the company, or both? (A person nearly always does better.)
- What do you sell, to whom, and what should content lead to?
- Who exactly should stop scrolling? What are they worried about this month?
- Which two to four topics do you want to be known for?
- What do you believe that others in your field get wrong?
- Which clients, numbers and results are public? Which are never to be mentioned?
- Any claims you legally cannot make?

Write **`brain/business.md`** (offer, topics, proof cleared for public use,
private list, forbidden claims) and **`brain/audience.md`**.

## 2. Voice

Ask for 5 to 20 things the owner wrote or said themselves: posts, emails,
recordings. Run `owner-voice` to build **`brain/voice.md`** with `status: draft`.
Show the owner three sentences written their way and ask what is off. It becomes
`status: validated` only when they say so.

## 3. Platforms and rhythm

Ask where their buyers are, and which accounts already exist. Recommend starting
with two platforms plus clips. Offer this weekly rhythm and adjust it:

| When | What |
|---|---|
| Wednesday | Questions arrive |
| Thursday | Owner records 10 to 20 minutes, or talks live |
| Friday | The package arrives for approval |
| Monday to Thursday | Posts go out |

## 4. Connect

Say where you stand:

> I can't see or post to any of your accounts yet. That's on purpose. Let's
> connect only the ones you want me to use.

See `TOOLS.md`. In order: publishing (a scheduler such as Buffer or Postiz, or
the platform's own connector), where recordings arrive, where photos live, then
analytics. Each through its own sign-in page.

After each one, read the account name **from the tool** and say it back:

> I see the LinkedIn profile "Jordan Lee" and the Instagram account @acmeplumbing.
> Are those the right two?

Check each channel can take what you plan to send, such as video or a document.
Mark untested ones `untested` until a real approved post has gone out.

Write **`brain/access.md`**:

```markdown
- system: buffer
  connected_via: platform connector
  channels:
    - {platform: linkedin, name: "Jordan Lee", id: "<channel id>", tested: no}
  owner_said: "yes those two"      # their literal words
  confirmed_at: 2026-01-15
```

`owner_said` holds words the owner typed. With nothing connected, record
`system: manual` with their words. You prepare files; they post.

## 5. Rules

Write **`brain/config.md`**:

```yaml
timezone: America/Chicago
approval_channel: this_chat
interview_mode: recording          # recording | live
questions_day: wednesday 18:00
answers_due: thursday 20:00
package_day: friday 14:00
weekly_mix:                        # items per week; 0 turns one off
  linkedin: 3
  article: 1
  clips: 3
  instagram: 0
  tiktok: 0
  youtube_shorts: 0
  x: 0
  newsletter: 0
post_time: "08:00"
cta: "Book a call"
cta_max_per_week: 1
media_folder: ""
```

Create `brain/learning.md` with the heading `# What we learned`, and
`brain/edits.md` with `# Owner edits`.

## 6. Prove it

Ask three interview questions now (`live-interview`, short form). Write one post
from the answers, run `content-qa`, and show it. Do not publish it unless they
approve it in their own words.

Then offer the routines in `ROUTINES.md` and turn on only the ones they choose.

**Done when:** business, audience, voice, access, config, learning and edits
exist; every connected account was confirmed in the owner's words; and the owner
has reacted to one real post.
