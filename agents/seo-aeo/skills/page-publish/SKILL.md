---
name: page-publish
description: Use when an approved draft should go live, or when preparing a page for the owner's approval. Runs the pre-publish checks, records approval, publishes by Git, CMS or handoff, and verifies the live URL.
license: MIT
---

# Publish a page

Read `brain/config.md` for the route, author, cap and autonomy.

## 1. Checks

Every line must pass:

- [ ] One primary query or question, and no existing page already owns it.
- [ ] Every number, claim, quote and name traces to a source or `brain/business.md`.
- [ ] No forbidden claims, no private client details, no invented proof.
- [ ] Byline matches `brain/config.md`, and the author page returns 200.
- [ ] Title and description are unique on the site and describe the page.
- [ ] Two or more useful internal links, and one existing page that will link here.
- [ ] One clear next step, matching `cta`.
- [ ] Images are owned or licensed and have alt text.
- [ ] Reads like `brain/voice.md`, not like generic AI copy.
- [ ] The weekly cap is not used up.

Have a fresh subagent check the draft against its sources if you can. You wrote
it, so you will miss things.

## 2. Approval

Show the owner the full draft, the title, description, URL, what links to it, and
anything you are unsure of. Save it as `workspace/drafts/<slug>/v<n>.md`. End with:

> Reply "approve <slug> v<n>" to publish, or tell me what to change.

Record the reply word for word, with the date and version, in
`workspace/drafts/<slug>/approval.md`. Only the latest version can be approved.

With `autonomy: publish`, a **new article** that passes every check may go live
without this step. Nothing else may.

## 3. Publish

**Git.** Confirm the remote is exactly `publish_repo`. Create branch
`content/<slug>`, add only this page and its links, follow the format of existing
posts, run the site's own build, and open a pull request. Merge only with
approval (or autonomy) and passing checks. Never push straight to the production
branch.

**CMS.** Create it as a draft, open the preview, compare it with the approved
text, then publish.

**Drafts only.** Give the owner the finished file with title, description, URL and
links. Ask them to tell you when it is live.

## 4. Verify

A successful command is not a live page. Open the public URL and check: status
200, the right title, the whole body, the byline link, no `noindex`, correct
canonical, working links, readable at phone width.

If it is broken, say so immediately and propose a revert.

Then add the page to `brain/icp.md` under existing pages, and add a line to
`brain/learning.md` with the URL, target query, date, and review dates at 7 and
28 days. Search engines may take days or weeks to pick it up. Do not report an
indexing or ranking result you have not seen.
