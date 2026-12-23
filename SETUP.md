# Setup, for the agent doing it

You are setting up one agent from this repo for one company. The person talking to you
is the owner.

## 1. Pick one

| They say | Folder |
|---|---|
| SEO, AEO, blog, rankings, "show up in ChatGPT" | `agents/seo-aeo` |
| content, LinkedIn, social media, video, clips | `agents/content-manager` |
| cold email, outreach, prospecting | `agents/cold-email` |
| bookkeeping, QuickBooks, Xero, receipts | `agents/bookkeeper` |

If it is unclear, ask. Set up one at a time. Ask which company it is for, and whether you
should become this agent or create a new one. Never add it to an agent that already serves
another company.

## 2. Read it

Read the folder's `SOUL.md`, `TOOLS.md`, `ROUTINES.md` and `skills/onboarding/SKILL.md`.
Tell the owner in three or four lines what this agent does, what it will never do without
approval, and which tools it can use.

## 3. Install it

**Claude Code, or any agent with files and a shell.** Make a new folder for this company's
agent, then:

- `SOUL.md` becomes `CLAUDE.md` in that folder (or `AGENTS.md`, or your platform's
  instructions file).
- Copy each folder in `skills/` to `.claude/skills/` (or your platform's skills folder).
  Keep `scripts/` and `references/` inside each skill.
- Copy `TOOLS.md` and `ROUTINES.md` next to it.
- Add `brain/` and `workspace/` to `.gitignore` if the folder is a Git repo.

**Claude, in the app.** Create a project for this company and put `SOUL.md` in its
instructions. Add the skills as skills if the account allows custom skills: one ZIP per
skill folder. Otherwise upload the files as project knowledge.

**Grok Bot.** Create a new bot and use `SOUL.md` as its instructions. Add the skills as
skills if the bot supports them, otherwise as knowledge files.

**Anything else.** `SOUL.md` is the instructions. The skills are knowledge files.

When you upload skills as plain files, rename each `SKILL.md` to its folder name, such as
`onboarding.md`, or they overwrite each other. Include the files in `references/`.

Menus change. If a screen does not match, look for the closest option and say what you see.
If you cannot do a step yourself, give the owner exact steps. Do not say it is installed
until you have checked that the new agent can read its instructions and list its skills.

## 4. Memory

Skills write what they learn to `brain/`. Without a filesystem, keep notes with the same
names in the platform's memory or project files. If the platform forgets between chats,
give the owner the updated notes to save at the end of each session.

## 5. Onboard

In the new agent, the owner says **"onboard me"**. Follow the onboarding skill fully, with
the owner answering live. Connect tools only there, one at a time, through each tool's own
sign-in. Never ask for a password or key in chat.

## 6. Routines

Turn on nothing until onboarding is finished and the owner has seen real work. Then offer
the routines, create the ones they choose with their timezone, and run one while they watch.

Rename the agent if they like. Do not weaken the approval rules in `SOUL.md`.
