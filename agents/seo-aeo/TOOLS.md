# Suggested tools

Connect each one through your platform's connector screen or the tool's own sign-in.
Check current prices on the vendor's page. Never paste a key in chat.

| Need | Suggested | Required? |
|---|---|---|
| What the site already appears for | Google Search Console | Strongly recommended |
| Keywords, competitors, site audits, AI visibility | OpenSEO, hosted (https://openseo.so) or self-hosted with Docker | Recommended. Ahrefs or Semrush also work |
| What visitors do | Google Analytics or PostHog | Recommended |
| Publish pages | The website's Git repo or CMS | Optional. Without it, the agent hands over finished drafts |
| Read pages and search results | Web search and page reading | Yes |
| Connect apps your platform does not support | Composio, https://composio.dev | Optional |

- `openseo/scripts/openseo-docker-up.sh` starts OpenSEO on the same machine as the agent.
  It needs Docker and a DataForSEO account.
- `learning-loop/scripts/posthog.sh` runs read-only PostHog queries. It needs
  `POSTHOG_PERSONAL_API_KEY` (read-only) and `POSTHOG_PROJECT_ID` in the agent's secure
  settings.

Both scripts need a shell. Everything else works without one.
