#!/usr/bin/env bash
# Start self-hosted OpenSEO in Docker on this machine (loopback only).
# Never prints your DataForSEO key.
set -euo pipefail

DIR="${OPENSEO_DIR:-$HOME/open-seo}"
REPO="${OPENSEO_REPO:-https://github.com/every-app/open-seo.git}"

command -v docker >/dev/null 2>&1 || { echo "Docker is not installed." >&2; exit 127; }
docker info >/dev/null 2>&1 || { echo "Docker is installed but not running. Start it and try again." >&2; exit 2; }

if [[ ! -d "$DIR/.git" ]]; then
  mkdir -p "$(dirname "$DIR")"
  git clone --depth 1 "$REPO" "$DIR"
fi
cd "$DIR"

if [[ ! -f .env ]]; then
  cp .env.example .env
  printf '\nOPENSEO_TELEMETRY_DISABLED=1\nDO_NOT_TRACK=1\nPORT=3001\n' >> .env
  chmod 600 .env
fi
if ! grep -Eq '^DATAFORSEO_API_KEY=.+' .env; then
  echo "Open $DIR/.env and set DATAFORSEO_API_KEY (the Base64 value from" >&2
  echo "https://app.dataforseo.com/api-access). Do not paste it into a chat. Then run this again." >&2
  exit 2
fi

docker compose up -d
echo "Waiting for OpenSEO on 127.0.0.1:3001 ..."
for _ in $(seq 1 60); do
  if curl -fsS http://127.0.0.1:3001/api/health >/dev/null 2>&1; then
    echo "OpenSEO is up: http://127.0.0.1:3001"
    echo "Add this MCP server to the agent: http://127.0.0.1:3001/mcp"
    exit 0
  fi
  sleep 2
done
echo "OpenSEO did not become healthy. Recent logs:" >&2
docker compose logs --tail 80 >&2
exit 3
