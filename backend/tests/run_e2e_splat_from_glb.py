import sys
from pathlib import Path
import subprocess

BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR))

from fastapi.testclient import TestClient
import main

BOAT_ID = "boat_d930c0b0"
MODEL_PATH = Path(r"C:\Users\beatr\yacht3d\backend\storage\models") / f"{BOAT_ID}.glb"
PLY_PATH = Path(r"C:\Users\beatr\yacht3d\backend\storage\splats") / f"{BOAT_ID}.ply"

script = Path(r"C:\Users\beatr\yacht3d\backend\scripts\glb_to_pointcloud.py")
subprocess.check_call([
    r"C:\Users\beatr\yacht3d\.venv-win\Scripts\python.exe",
    str(script),
    str(MODEL_PATH),
    str(PLY_PATH),
    "--points",
    "2000",
])

client = TestClient(main.app)
with PLY_PATH.open("rb") as handle:
    response = client.post(
        f"/api/boat/{BOAT_ID}/upload-splat",
        files={"file": (PLY_PATH.name, handle, "application/octet-stream")},
    )

print("Upload splat status:", response.status_code)
print("Upload splat response:", response.text)
response.raise_for_status()

print("SUCCESS")
