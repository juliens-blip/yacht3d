from __future__ import annotations

import json
import logging
import os
import shutil
import subprocess
from pathlib import Path
from typing import Dict, List, Optional


logger = logging.getLogger(__name__)

DEFAULT_TIMEOUT_SEC = 180


def find_blender_executable() -> Optional[str]:
    env_var = os.environ.get("BLENDER_PATH")
    if env_var:
        return env_var
    return shutil.which("blender")


def generate_with_blender(
    boat_params: Dict,
    silhouette: List[List[float]],
    output_path: Path,
    work_dir: Path,
    width_profile: Optional[List[List[float]]] = None,
    blender_path: Optional[str] = None,
) -> Path:
    blender_exec = blender_path or find_blender_executable()
    if not blender_exec:
        raise RuntimeError("Blender executable not found. Set BLENDER_PATH.")

    work_dir.mkdir(parents=True, exist_ok=True)
    input_path = work_dir / "input.json"
    payload = {
        "boat_params": boat_params,
        "silhouette": silhouette,
        "width_profile": width_profile or [],
    }
    input_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    script_path = Path(__file__).resolve().parent.parent / "scripts" / "blender_generate.py"
    if not script_path.exists():
        raise RuntimeError(f"Blender script missing: {script_path}")

    cmd = [
        blender_exec,
        "--background",
        "--factory-startup",
        "--python",
        str(script_path),
        "--",
        str(input_path),
        str(output_path),
    ]
    logger.info("Running Blender: %s", " ".join(cmd))
    result = subprocess.run(cmd, check=False, capture_output=True, text=True, timeout=DEFAULT_TIMEOUT_SEC)
    if result.returncode != 0:
        raise RuntimeError(f"Blender failed: {result.stderr.strip()}")

    return output_path
