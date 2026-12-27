#!/bin/sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
if command -v apk >/dev/null 2>&1; then
  apk add --no-cache nodejs npm
else
  echo "No se encontró apk para instalar Node.js/npm en el runtime HomeDroid." >&2
  exit 1
fi
python -m pip install --upgrade pip
python -m pip install -r "$ROOT/backend/requirements.txt"
cd "$ROOT/frontend"
npm install
npm run build
rm -rf "$ROOT/backend/dist"
cp -R "$ROOT/frontend/dist" "$ROOT/backend/dist"
