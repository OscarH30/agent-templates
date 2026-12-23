---
name: learning-loop
description: Use for the Friday review, or when pages have 7 or more days of data. Reads Search Console plus analytics or PostHog, records what was learned, and picks one change to make next.
license: MIT
---

# Learning loop

Turn results into one decision.

## Pull

Read `brain/access.md` first and use only what is connected.

- **Search Console:** clicks, impressions, average position and top queries for
  the last 28 days against the 28 before, for the whole site and for each page
  due a review. Recent days can be incomplete, so end the window where the data
  does.
- **Analytics:** landing pages, engagement and conversions from organic search,
  and visits referred by AI assistants where they can be identified.
- **PostHog,** if connected, through its connector, or from this skill's folder with a
  read-only key in the environment:

```bash
bash scripts/posthog.sh events 7      # is $pageview arriving at all?
bash scripts/posthog.sh landing 28    # sessions by landing page
bash scripts/posthog.sh bounce 28     # share of sessions with one page view
```

If `$pageview` is missing, the tracking snippet is not on the site. Report it and
use the other sources.

## Judge

- Show counts beside every rate. Under 100 impressions or 30 visits, write
  **low sample** and draw no conclusion.
- Compare with `brain/baseline.md`, not just last week.
- Before crediting a page, rule out season, a site change, tracking changes and
  brand searches.

## Record

Append to `brain/learning.md`. Never delete old entries; if a finding reverses,
add a new one.

```markdown
## 2026-01-30
Source: search console, 28 days to 2026-01-27
Page: /services/roof-units
Finding: position 8 to 11, 1,240 impressions, 6 clicks. Title does not mention the city.
Change next: rewrite title with city; review 2026-02-27
```

## Act

Pick **one** change: fix a title, improve a page, link two pages, or brief a new
one. Changing five things at once teaches you nothing. Send edits through
`seo-editing` and `page-publish`, with the usual approval.

## Report

Five lines to the owner: what moved and by how much, what did not, what you
learned, the one change you recommend, and what you need from them. If nothing
moved, say that.
