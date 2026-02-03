#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="${1:-/mnt/c/Users/beatr/yacht3d}"
BLENDER_PATH="${BLENDER_PATH:-}" 
GEMINI_KEY="${GEMINI_API_KEY:-}" 

ENV_FILE="$PROJECT_ROOT/backend/.env"
ENV_EXAMPLE="$PROJECT_ROOT/backend/.env.example"

if [ ! -f "$ENV_FILE" ]; then
  cp "$ENV_EXAMPLE" "$ENV_FILE"
fi

if command -v blender >/dev/null 2>&1; then
  BLENDER_PATH="$(command -v blender)"
  echo "Blender found: $BLENDER_PATH"
else
  echo "Blender not found in PATH. Install and set BLENDER_PATH manually."
fi

# Rewrite .env with updated keys
grep -v '^BLENDER_PATH=' "$ENV_FILE" | grep -v '^GEMINI_API_KEY=' > "$ENV_FILE.tmp"
{
  echo "BLENDER_PATH=${BLENDER_PATH}"
  if [ -n "$GEMINI_KEY" ]; then
    echo "GEMINI_API_KEY=${GEMINI_KEY}"
  fi
} >> "$ENV_FILE.tmp"

mv "$ENV_FILE.tmp" "$ENV_FILE"

echo "Updated $ENV_FILE"

echo "Verify Blender:" 
if [ -n "$BLENDER_PATH" ]; then
  "$BLENDER_PATH" --version || true
fi
