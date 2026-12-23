#!/usr/bin/env bash
# Read-only PostHog queries. Never prints the key.
set -euo pipefail

usage() {
  cat <<'EOF'
Usage: posthog.sh events  [days]     event names and counts
       posthog.sh landing [days]     sessions by landing page
       posthog.sh bounce  [days]     share of sessions with one page view, by landing page
       posthog.sh query '<hogql>'    your own SELECT
Env:   POSTHOG_PERSONAL_API_KEY, POSTHOG_PROJECT_ID, POSTHOG_HOST (default https://us.posthog.com)
EOF
}

case "${1:-}" in -h|--help|"") usage; exit 0 ;; esac

days="${2:-28}"
if [[ "$1" != "query" && ! "$days" =~ ^[0-9]{1,4}$ ]]; then
  echo "days must be a whole number" >&2; exit 1
fi

sessions="SELECT properties.\$session_id AS sid, argMin(properties.\$pathname, timestamp) AS path, count() AS views FROM events WHERE event = '\$pageview' AND timestamp >= now() - INTERVAL ${days} DAY GROUP BY sid"
case "$1" in
  events)  q="SELECT event, count() AS n FROM events WHERE timestamp >= now() - INTERVAL ${days} DAY GROUP BY event ORDER BY n DESC LIMIT 50" ;;
  landing) q="SELECT path, count() AS sessions FROM (${sessions}) GROUP BY path ORDER BY sessions DESC LIMIT 50" ;;
  bounce)  q="SELECT path, count() AS sessions, round(countIf(views = 1) / count(), 3) AS single_page_share FROM (${sessions}) GROUP BY path ORDER BY sessions DESC LIMIT 50" ;;
  query)   q="${2:-}"; [[ -n "$q" ]] || { echo "Missing query" >&2; exit 1; } ;;
  *)       usage >&2; exit 1 ;;
esac

if [[ -z "${POSTHOG_PERSONAL_API_KEY:-}" || -z "${POSTHOG_PROJECT_ID:-}" ]]; then
  echo "PostHog is not connected. Set POSTHOG_PERSONAL_API_KEY and POSTHOG_PROJECT_ID in the agent's secure settings." >&2
  exit 2
fi

payload=$(python3 -c 'import json,sys; print(json.dumps({"query":{"kind":"HogQLQuery","query":sys.argv[1]}}))' "$q")

# The key goes in through stdin so it never appears in the process list.
printf 'header = "Authorization: Bearer %s"\n' "$POSTHOG_PERSONAL_API_KEY" |
  curl -fsS --config - -X POST \
    "${POSTHOG_HOST:-https://us.posthog.com}/api/projects/${POSTHOG_PROJECT_ID}/query/" \
    -H "Content-Type: application/json" -d "$payload"
echo
