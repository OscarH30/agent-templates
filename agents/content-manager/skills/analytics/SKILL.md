---
name: analytics
description: Use for the weekly content review - read post performance from connected tools or an export, compare with honest sample sizes, and write one to three rules for next week.
license: MIT
---

# What worked

Numbers come from a connected tool or an export the owner gives you. No fresh data?
Say "no new numbers since <date>" and stop there. Never estimate.

## Collect

Keep `workspace/analytics/posts.csv`, one row per post:

`date, id, platform, url, topic, format, seconds, impressions, reactions, comments, shares, saves, clicks, avg_watch_seconds, leads, read_at`

Leave a cell empty when the platform does not report it. Empty is not zero. Read
posts at a similar age, about seven days, so old ones do not look better.

## Compare

- Compare inside one platform only. A view means something different on each.
- Engagement rate = (reactions + comments + shares) / impressions. Show both numbers.
- For clips, average watch time divided by length says more than views.
- Fewer than five posts in a group is **LOW N**: mention it, conclude nothing.
- One viral post is an event, not a trend. Use the median.
- What counts most is who responded: buyers, or other marketers? Ask the owner which
  posts people brought up in real conversations.

## Write

`workspace/analytics/<week>.md`, half a page:

1. Best and weakest post, with numbers and a likely reason, marked as a guess.
2. **One to three rules for next week,** each testable: "Open two of three clips with
   the number. Last month those held 61% of viewers against 38% (n=7 and 9)."
3. One thing to stop.
4. Leads or conversations that came from content, if the owner tracks them.

Add the rules to `brain/learning.md` with the date. Next week, say whether each one
held. Remove rules that did not.
