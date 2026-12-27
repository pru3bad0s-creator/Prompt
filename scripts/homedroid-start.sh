#!/bin/sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
mkdir -p /var/lib/prompt-studio
export DATABASE_URL="${DATABASE_URL:-sqlite:////var/lib/prompt-studio/prompt_studio.db}"
cd "$ROOT/backend"
exec python -m uvicorn app.main:app --host 0.0.0.0 --port "${PORT:-3003}"
