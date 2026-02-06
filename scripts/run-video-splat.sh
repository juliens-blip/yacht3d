#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="${1:-/mnt/c/Users/beatr/yacht3d}"
VIDEO_PATH="${2:-/mnt/c/Users/beatr/Downloads/Miss Candy BF.mov}"
EVERY="${3:-10}"

VENV_PY="${PROJECT_ROOT}/.venv-win/Scripts/python.exe"
if [[ ! -f "$VENV_PY" ]]; then
  echo "Python venv not found at $VENV_PY"
  exit 1
fi

FRAMES_DIR="${PROJECT_ROOT}/backend/storage/splat_frames/video"
EXTRACT_SCRIPT="${PROJECT_ROOT}/backend/tests/extract_frames.py"

echo "Extracting frames from $VIDEO_PATH ..."
"$VENV_PY" "$EXTRACT_SCRIPT" "$VIDEO_PATH" "$FRAMES_DIR" --every "$EVERY"

NS_PROCESS="${PROJECT_ROOT}/.venv-win/Scripts/ns-process-data.exe"
NS_TRAIN="${PROJECT_ROOT}/.venv-win/Scripts/ns-train.exe"

if [[ -f "$NS_TRAIN" ]]; then
  echo "nerfstudio detected."
  if [[ -f "$NS_PROCESS" ]]; then
    NERF_OUT="${PROJECT_ROOT}/backend/storage/nerfstudio"
    echo "Processing video into nerfstudio dataset..."
    "$NS_PROCESS" video --data "$VIDEO_PATH" --output-dir "$NERF_OUT"
    echo "Now you can train:"
    echo "  $NS_TRAIN splatfacto --data $NERF_OUT"
  else
    echo "ns-process-data not found, but ns-train exists. Run:"
    echo "  ns-process-data video --data \"$VIDEO_PATH\" --output-dir \"${PROJECT_ROOT}/backend/storage/nerfstudio\""
    echo "  ns-train splatfacto --data \"${PROJECT_ROOT}/backend/storage/nerfstudio\""
  fi
else
  echo "nerfstudio not installed. To install (requires build tools):"
  echo "  ${PROJECT_ROOT}/.venv-win/Scripts/python.exe -m pip install nerfstudio"
  echo "If install fails with fpsample, install Visual Studio Build Tools (C++)."
fi
