#!/bin/sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
mkdir -p /var/lib/prompt-studio
export DATABASE_URL="${DATABASE_URL:-sqlite:////var/lib/prompt-studio/prompt_studio.db}"
export CORS_ORIGINS="${CORS_ORIGINS:-http://192.168.100.40:3003}"
cd "$ROOT/backend"
exec .venv/bin/uvicorn app.main:app --host 0.0.0.0 --port "${PORT:?HomeDroid did not set PORT}"
