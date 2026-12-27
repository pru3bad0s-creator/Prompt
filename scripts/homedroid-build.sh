#!/bin/sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
if command -v apk >/dev/null 2>&1; then
  # HomeDroid's Alpine Python runtime does not include pip by default.
  apk add --no-cache nodejs npm py3-pip
else
  echo "No se encontró apk para instalar Node.js/npm y pip en el runtime HomeDroid." >&2
  exit 1
fi
# Alpine marks its system Python as externally managed; this deployment owns
# the runtime environment, so allow pip to install the app's dependencies.
python -m pip install --break-system-packages --upgrade pip
python -m pip install --break-system-packages -r "$ROOT/backend/requirements.txt"
cd "$ROOT/frontend"
npm install
npm run build
rm -rf "$ROOT/backend/dist"
cp -R "$ROOT/frontend/dist" "$ROOT/backend/dist"
