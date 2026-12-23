# Agent templates

Four agents that have done real work, ready to set up in another company.

| Agent | What it does | You need at minimum |
|---|---|---|
| [**SEO / AEO**](agents/seo-aeo) (Sierra) | Finds what buyers search and ask AI assistants, writes the page, publishes it, learns from the results | A website |
| [**Content manager**](agents/content-manager) (Leo) | Interviews the owner once a week, then makes the posts, clips, article and newsletter, and publishes them on every platform | 15 minutes a week with the owner |
| [**Cold email**](agents/cold-email) (Becca) | Finds and researches prospects, writes the emails, runs campaigns, sorts replies | An offer and a sending inbox |
| [**Bookkeeper**](agents/bookkeeper) (Penny) | Categorizes transactions, books receipts from photos, asks about what is unclear | QuickBooks Online or Xero |

All four **draft first and act only after the owner approves**.

## Set one up

Give your agent this message:

> Set up the **content manager** agent from https://github.com/OscarH30/agent-templates.
> Read SETUP.md and follow it.

If this repo is private and your agent cannot open it, download the ZIP (Code > Download
ZIP) and give it the folder for the agent you want, plus `SETUP.md`.

Setup ends with onboarding: about 20 minutes of questions about the business. The agent
starts with no access to anything. You connect each tool yourself.

## What is in each folder

| File | What it is | Where it goes |
|---|---|---|
| `SOUL.md` | Who the agent is, how it works, what it never does | The agent's instructions |
| `skills/` | How to do each job, one folder per skill | The agent's skills or knowledge |
| `ROUTINES.md` | Suggested schedule, with the prompts | Scheduled tasks, after onboarding |
| `TOOLS.md` | What to connect, and what works without it | Connectors |

No platform is assumed. They work in Claude, Grok Bots, and other agents that accept
instructions and files. A few skills include scripts, which need an agent with a shell;
each one says what to do without it.

## One company, one agent

Set up a **separate agent for each company**, with its own connections and its own
`brain/` (what onboarding learns). Never copy one company's `brain/` to another, and never
commit it here.

## Change or add a template

Improve a skill here, then copy the changed files to the agents that use it. Leave their
`brain/` alone. A new agent is a new folder in `agents/` with the same four parts. Before
you push:

```bash
python3 scripts/validate.py
python3 scripts/test_content_manager.py   # needs ffmpeg
```

MIT licensed. Credits are in [NOTICE.md](NOTICE.md).
