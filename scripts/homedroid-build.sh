#!/bin/sh
set -eu

ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)

# HomeDroid's Python runtime may include Python without pip. Install the
# complete build toolchain before invoking Python package installation.
if command -v apk >/dev/null 2>&1; then
  apk add --no-cache python3 py3-pip nodejs npm
else
  echo "No se encontró apk para instalar Python/pip y Node.js/npm en el runtime HomeDroid." >&2
  exit 1
fi

if ! python -m pip --version >/dev/null 2>&1; then
  if command -v pip3 >/dev/null 2>&1; then
    echo "pip está disponible como pip3, pero no como módulo de Python." >&2
    PIP_CMD=pip3
  else
    echo "No se pudo habilitar pip. Verifica que el paquete Alpine py3-pip esté disponible." >&2
    exit 1
  fi
else
  PIP_CMD="python -m pip"
fi

# Alpine may mark its system Python as externally managed. The environment
# flag allows pip to install this application's isolated runtime dependencies.
if [ "$PIP_CMD" = "pip3" ]; then
  PIP_BREAK_SYSTEM_PACKAGES=1 pip3 install --upgrade pip
  PIP_BREAK_SYSTEM_PACKAGES=1 pip3 install -r "$ROOT/backend/requirements.txt"
else
  PIP_BREAK_SYSTEM_PACKAGES=1 python -m pip install --upgrade pip
  PIP_BREAK_SYSTEM_PACKAGES=1 python -m pip install -r "$ROOT/backend/requirements.txt"
fi

cd "$ROOT/frontend"
npm install
npm run build

rm -rf "$ROOT/backend/dist"
cp -R "$ROOT/frontend/dist" "$ROOT/backend/dist"
