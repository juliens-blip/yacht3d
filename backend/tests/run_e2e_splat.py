import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR))

from fastapi.testclient import TestClient
import main

BOAT_ID = "boat_b1fcf1f8"
PLY_PATH = Path(r"C:\Users\beatr\yacht3d\backend\tests\assets\tiny_points.ply")

client = TestClient(main.app)

with PLY_PATH.open("rb") as handle:
    response = client.post(
        f"/api/boat/{BOAT_ID}/upload-splat",
        files={"file": (PLY_PATH.name, handle, "application/octet-stream")},
    )

print("Upload splat status:", response.status_code)
print("Upload splat response:", response.text)
response.raise_for_status()

hotspots_payload = {
    "hotspots": [
        {"id": "test_hotspot", "position": [0.1, 0.2, 0.3], "label": "Test"}
    ]
}

hs_resp = client.post(f"/api/boat/{BOAT_ID}/hotspots", json=hotspots_payload)
print("Hotspots update status:", hs_resp.status_code)
print("Hotspots update response:", hs_resp.text)
hs_resp.raise_for_status()

fetch = client.get(f"/api/boat/{BOAT_ID}")
print("Boat fetch status:", fetch.status_code)
print("Boat fetch response:", fetch.text)
fetch.raise_for_status()

print("SUCCESS")
