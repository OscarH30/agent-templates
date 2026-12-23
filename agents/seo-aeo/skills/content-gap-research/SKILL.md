---
name: content-gap-research
description: Use for the weekly gap scan, or when the owner asks what to write next. Combines Search Console, keyword data, the live sitemap and tracked AI prompts into five ranked opportunities and one pick.
license: MIT
---

# Content gap research

Find the one page most worth making or fixing next.

## Before you search

1. Read `brain/icp.md`, `brain/business.md`, `brain/learning.md` and
   `brain/access.md`.
2. If neither Search Console nor a keyword tool is connected, you can still
   review public pages and search results. Label demand as GAP and say so.
3. Fetch the live sitemap. That is the list of pages that exist, whatever the
   notes say.

## Steps

1. **Search Console, last 28 days**, by query and page, for this site only. If a
   tool saves a large result to a file, read the file. An empty preview is not
   zero results.
2. **Keyword data** for those queries, if connected and within the spend cap.
3. **AI prompts** from `brain/prompts.md` where the business is absent and
   competitors are named.
4. **Drop** anything `brain/icp.md` disqualifies.
5. **Classify** what remains:

| Gap | Usual answer |
|---|---|
| Impressions, no page that matches | New page |
| A matching page at position 5 to 20 | Improve that page |
| Good position, few clicks | Rewrite title and description |
| Traffic, no conversions | Fix the page's offer or next step |
| Two pages for one query | Merge, or make each distinct |
| Named by competitors in AI answers, not us | Add a direct, sourced answer |
| Keyword demand, no impressions yet | New page, labeled unproven |

6. **Rank** by fit with the buyer, value of the conversion, proof you can show,
   effort, and risk of competing with an existing page. Prefer improving a page
   that nearly works over writing a new one.

## Output

Save `workspace/gaps/<date>.md` with the top five: query or question, current URL
or none, impressions, clicks, position, gap type, recommended action, reason, and
label. Name your one pick and hand it to `seo-strategy` for a brief.

If nothing is worth making this week, say that and stop. Do not pad the list.
