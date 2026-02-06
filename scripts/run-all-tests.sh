#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="${1:-/mnt/c/Users/beatr/yacht3d}"

pushd "$PROJECT_ROOT/frontend" >/dev/null
npm run lint
npm run build
popd >/dev/null

if [ -x "$PROJECT_ROOT/.venv-win/Scripts/python.exe" ]; then
  "$PROJECT_ROOT/.venv-win/Scripts/python.exe" -m pytest "$PROJECT_ROOT/backend/tests"
else
  echo "Python venv not found at $PROJECT_ROOT/.venv-win/Scripts/python.exe"
  exit 1
fi

echo "All tests passed."
