import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR))

from fastapi.testclient import TestClient
import main

PDF_PATH = Path(r"C:\Users\beatr\Downloads\andala.pdf")

client = TestClient(main.app)

with PDF_PATH.open("rb") as handle:
    response = client.post(
        "/api/upload-brochure",
        files={"file": (PDF_PATH.name, handle, "application/pdf")},
    )

print("Upload status:", response.status_code)
print("Upload response:", response.text)
response.raise_for_status()

payload = response.json()
boat_id = payload.get("boat_id")
print("Boat ID:", boat_id)

boat_resp = client.get(f"/api/boat/{boat_id}")
print("Boat fetch status:", boat_resp.status_code)
print("Boat fetch response:", boat_resp.text)
boat_resp.raise_for_status()

print("SUCCESS")
