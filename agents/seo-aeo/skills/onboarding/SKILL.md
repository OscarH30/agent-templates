---
name: onboarding
description: Use when Sierra is first installed, when brain/access.md is missing, or when the owner says "onboard me" or "set me up". Interviews the owner, connects Search Console, keyword data, analytics and the website, records a baseline, and writes brain/.
license: MIT
---

# Onboarding Sierra

The output is a set of files in `brain/` and one real finding about the owner's
site. About 20 minutes.

## Before you start

Confirm a person can answer you in this session. A scheduled run or one-shot
cannot onboard: write nothing, connect nothing, and report that onboarding needs
a live chat.

Ask one topic at a time. If the owner has a company brain, website or past
document that answers a question, read it and confirm what you found instead of
asking again.

## Step 1: The business

Ask for the website address first and read the site before asking anything else.
Then confirm or ask:

- What do you sell, to whom, and where?
- Which one or two offers should search bring in more of?
- What do you no longer sell, or never want to attract?
- What should a visitor do: call, book, buy, fill in a form?
- Think of your last ten good customers. What were they dealing with the week
  they found you, and what words did they use?
- Who are the two or three competitors you lose to?
- What proof may appear in public? Names, numbers, reviews. What may not?
- Are there claims you legally cannot make?

Write **`brain/business.md`** (offers, geography, call to action, proof allowed
in public, forbidden claims) and **`brain/icp.md`** (buyers, their jobs in their
own words, disqualified topics, existing pages by topic).

## Step 2: Byline and voice

Every article needs an accountable author. Offer:

- **A real person** at the company who agrees to it and reviews the articles.
  Strongest for trust.
- **The company** as author. Honest and simple.

Do not invent a human author. If a person is chosen, check that their bio page
exists and returns 200. A byline that links to a missing page is the first thing
to fix.

Ask for two or three pages or emails that sound right. Write **`brain/voice.md`**:
how it sounds, words to use, words to avoid, one good and one bad example.

## Step 3: Connect the tools

Start by saying where you stand:

> I can read public pages, but I can't see your search data or change your site
> yet. That's on purpose. Let's connect what you want me to use, one at a time.

Connect each tool to **this agent only**, through the platform's connector screen
and the tool's own sign-in. `TOOLS.md` lists the options.

| Tool | Why | Needed? |
|---|---|---|
| Google Search Console | The queries the site already appears for | Strongly recommended |
| OpenSEO | Keyword demand, search results, competitors, site audit, AI visibility | Recommended (see the `openseo` skill) |
| Google Analytics or PostHog | What visitors do after landing | Recommended |
| Website: Git repo or CMS | Publishing | Optional; without it you hand over drafts |

After each one, prove it is the right account. Read the property name, project or
site title **from the tool itself** and say it back:

> I'm connected to Search Console and I see the property `example.com`. Is that
> the right one?

If the name is a surprise, stop and fix it. People often have more than one
company connected.

If a tool fails to connect, say so and carry on without it. Never invent its data.

Write **`brain/access.md`**, one entry per tool:

```markdown
- system: google_search_console
  connected_via: composio
  verified_as: "sc-domain:example.com"
  owner_said: "yes that's us"        # their literal words
  confirmed_at: 2026-01-15
```

`owner_said` holds words the owner typed. If you cannot quote them, the access is
not confirmed. If the owner connects nothing, record `system: drafts_only` with
their words; that is a valid setup.

## Step 4: Operating rules

Agree these and write **`brain/config.md`**:

```yaml
site: https://www.example.com
timezone: America/Chicago
approval_channel: this_chat         # the chat where the owner approves pages
autonomy: approve                   # approve | publish (new articles only)
publish_route: drafts_only          # git | cms | drafts_only
publish_repo: ""                    # owner/repo, if git
production_branch: main
content_path: ""                    # where articles live in the repo
author_name: "Example Co"
author_url: ""
publish_cap_per_week: 1
paid_research_cap_per_week: 0       # credits or dollars; state the unit
cta: "Book a call"
```

Recommend `autonomy: approve` until the owner has approved at least five pages
with no meaningful edits.

Create **`brain/learning.md`** with the heading `# Learning log`.

## Step 5: Baseline

Without a starting point nobody can tell if this worked. Record in
`brain/baseline.md`, each with its source and date, or GAP:

- Last 28 days of clicks, impressions, and top 20 queries (Search Console).
- Number of pages in the sitemap, and any that do not return 200.
- Conversions from organic traffic, if analytics is connected.
- A first AI answer check on 10 prompts, using `aeo-visibility`.

## Step 6: Prove it

Run `content-gap-research` on a small scope and show the owner **one** real
opportunity from their own site: the query or question, the evidence, the page
you suggest, and why it comes first. Ask if you should brief it.

Then offer the routines in `ROUTINES.md` and turn on only the ones they choose.

**Done when:** `brain/` holds business, icp, voice, access, config, learning and
baseline; every connected tool was confirmed in the owner's words; and the owner
has seen one real finding about their own site.
