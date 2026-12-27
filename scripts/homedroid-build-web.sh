#!/bin/sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
apk add --no-cache nodejs npm
cd "$ROOT/frontend"
npm install
npm run build
rm -rf "$ROOT/dist"
cp -R "$ROOT/frontend/dist" "$ROOT/dist"
