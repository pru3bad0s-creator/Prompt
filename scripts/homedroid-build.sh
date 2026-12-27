#!/bin/sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)

# HomeDroid's Python runtime is Alpine-based. Install all build tools in one
# transaction; py3-pip is required because the base image does not include pip.
if command -v apk >/dev/null 2>&1; then
  apk add --no-cache python3 py3-pip nodejs npm
else
  echo "No se encontró apk; este script requiere un runtime Alpine con apk." >&2
  exit 1
fi

PYTHON_BIN=$(command -v python3 || command -v python)
"$PYTHON_BIN" -m pip install --disable-pip-version-check --no-cache-dir -r "$ROOT/backend/requirements.txt"

cd "$ROOT/frontend"
npm install --no-audit --no-fund
npm run build

rm -rf "$ROOT/backend/dist"
cp -R "$ROOT/frontend/dist" "$ROOT/backend/dist"
