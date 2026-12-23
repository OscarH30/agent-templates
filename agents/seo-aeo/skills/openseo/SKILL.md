---
name: openseo
description: Use when Sierra needs keyword, search result, competitor, backlink, site audit, rank tracking or AI visibility data from OpenSEO, or when setting OpenSEO up (hosted or self-hosted).
license: MIT
---

# OpenSEO

OpenSEO answers "what could we rank for?" Search Console answers "what do we
already appear for?" Keep the two apart.

## Set it up

Let the owner choose. Check current pricing with them on the vendor's page; do
not quote it from memory.

**Hosted.** Least work. The owner makes an account at openseo.so and adds it as
a connector with its MCP address (currently `https://app.openseo.so/mcp`; confirm at
https://openseo.so/docs/mcp), signing in on OpenSEO's own page.

**Self-hosted.** Runs in Docker on the owner's machine, and they pay DataForSEO
directly. Only works for an agent running on that same machine. From this skill's
folder:

```bash
bash scripts/openseo-docker-up.sh
```

Then add `http://127.0.0.1:3001/mcp` as an MCP server.

The script stops the first time and tells the owner where to type their
DataForSEO key. Keep the container on `127.0.0.1`. Its local mode has no login,
so anyone who can reach the port is an admin.

Using Ahrefs, Semrush or another tool instead is fine. Name the tool in every
deliverable and do not blend its numbers with OpenSEO's.

## First run

1. List projects. Confirm with the owner which one is theirs, or ask before
   creating one. Record the project ID in `brain/access.md`.
2. Read the project context. If it is empty, propose text from
   `brain/business.md`, `brain/icp.md` and `brain/voice.md`, and save it once
   the owner agrees.

## Spending

Most data calls cost credits. Before a paid call:

1. Check `brain/learning.md` and the project's research log. If the same query
   ran in the last 30 days, reuse it.
2. Check `paid_research_cap_per_week` in `brain/config.md`. At 0, ask first.
3. Use a cost estimate tool when there is one, and tell the owner the number.

Creating rank trackers or schedules commits future spend. Always ask.

## Which source answers which question

| Question | Source |
|---|---|
| What do we already appear for? | Search Console |
| What could we appear for? | OpenSEO keywords and search results |
| Do AI assistants mention us? | `aeo-visibility` |
| Did the page produce leads? | Analytics or PostHog |
| Is the page live and correct? | Open the page |

Report the query, location, date and filters with every number. A search volume
is an estimate, not a traffic promise.
