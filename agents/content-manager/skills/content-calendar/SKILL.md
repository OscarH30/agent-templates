---
name: content-calendar
description: Use to plan or show the content calendar - what goes out when and where, what is approved, how many days are covered, and what to move when something slips.
license: MIT
---

# Content calendar

The publishing queue is the truth (`content_queue.py list` in the `publish`
skill). The calendar is how the owner sees it. If they disagree, the queue is
right.

## Show it

| Date | Platform | Item | State | Needs |
|---|---|---|---|---|

Then one line: how many days ahead are **approved**. Drafts do not count.

## Plan it

- Take the mix and times from `brain/config.md`. Use times that did well in the
  owner's own numbers, once there are enough of them.
- Do not put two big pieces on one platform the same day.
- Put time-bound pieces first. Keep two or three approved pieces that will not date
  as a reserve.
- Check the calendar for holidays, launches, and days when a cheerful post would
  look wrong.
- A free scheduler plan caps how many posts can wait per channel. Load in date
  order.

## When something slips

- **Not approved in time:** the slot stays empty. Never post an old draft to fill it.
- **Approved but missed:** ask for a new time. Do not post it late on your own.
- **Something serious happens** in the news or the company: propose pausing the
  week, and wait for the answer.
- **The owner is away:** offer to bank two weeks from one longer interview.
