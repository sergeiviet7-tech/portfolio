#!/usr/bin/env bash
# Обёртка над REST API n8n.
# Ключ лежит ВНЕ репозитория: ~/Documents/AI-секреты/n8n.env
#
# Примеры:
#   ./tools/n8n.sh GET /workflows
#   ./tools/n8n.sh GET /workflows/ID
#   ./tools/n8n.sh PUT /workflows/ID -d @workflow.json

set -euo pipefail

KEY_FILE="$HOME/Documents/AI-секреты/n8n.env"

if [ ! -f "$KEY_FILE" ]; then
  echo "✗ Нет файла с ключом: $KEY_FILE" >&2
  echo "  Создай его строкой:  N8N_API_KEY=твой_ключ" >&2
  exit 1
fi

# shellcheck disable=SC1090
source "$KEY_FILE"

if [ -z "${N8N_API_KEY:-}" ]; then
  echo "✗ В $KEY_FILE нет переменной N8N_API_KEY" >&2
  exit 1
fi

BASE="${N8N_URL:-https://n8n.avtomatiq.ru}/api/v1"
METHOD="${1:-GET}"
ENDPOINT="${2:-/workflows}"
shift 2 2>/dev/null || true

curl -sS -X "$METHOD" "${BASE}${ENDPOINT}" \
  -H "X-N8N-API-KEY: ${N8N_API_KEY}" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json" \
  "$@"
