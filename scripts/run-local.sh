#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="${1:-/mnt/c/Users/beatr/yacht3d}"
BACKEND="$PROJECT_ROOT/backend"
FRONTEND="$PROJECT_ROOT/frontend"
VENVPY="$PROJECT_ROOT/.venv-win/Scripts/python.exe"

if [ ! -x "$VENVPY" ]; then
  echo "Python venv not found at $VENVPY"
  exit 1
fi

pushd "$BACKEND" >/dev/null
"$VENVPY" -m uvicorn main:app --host 0.0.0.0 --port 8000 &
BACK_PID=$!
popd >/dev/null

pushd "$FRONTEND" >/dev/null
npm run dev &
FRONT_PID=$!
popd >/dev/null

echo "Backend: http://localhost:8000"
echo "Frontend: http://localhost:5173"

echo "Press Ctrl+C to stop."
trap "kill $BACK_PID $FRONT_PID" INT TERM
wait
