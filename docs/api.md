# Yacht Brochure API

## Overview
This API accepts a yacht brochure PDF, parses specs and GA plans, stores records,
and can generate a placeholder 3D model for the frontend.

## Authentication
No authentication is required for the MVP. Add a bearer token or API key when exposing publicly.

## Base URL
`http://localhost:8000`

## Run (local)
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

## Endpoints

### GET /health
Simple healthcheck.

Example request:
```bash
curl http://localhost:8000/health
```

Example response:
```json
{
  "status": "ok"
}
```

### POST /api/upload-brochure
Upload a PDF, parse it, and store a boat record. A baseline 3D model is generated
during upload; fetch it via GET /api/boat/{boat_id}.

Example request:
```bash
curl -X POST \
  -F "file=@/path/to/brochure.pdf" \
  http://localhost:8000/api/upload-brochure
```

Example response:
```json
{
  "boat_id": "boat_ab12cd34",
  "boat_params": {
    "model_name": "DOM133",
    "loa_m": 40.5,
    "beam_m": 8.2,
    "draft_m": 2.1,
    "decks": 3,
    "has_aft_pool": true,
    "has_bow_jacuzzi": true,
    "has_side_balcony": false,
    "style": "modern_explorer"
  }
}

### POST /api/generate-3d-model
Generate a 3D model from a stored boat record or direct params.

Example request (by boat_id):
```bash
curl -X POST \
  -H "Content-Type: application/json" \
  -d '{"boat_id":"boat_ab12cd34"}' \
  http://localhost:8000/api/generate-3d-model
```

Example request (by boat_params):
```bash
curl -X POST \
  -H "Content-Type: application/json" \
  -d '{"boat_params":{"model_name":"DOM133","loa_m":40.5,"beam_m":8.2,"draft_m":2.1,"decks":3,"has_aft_pool":true,"has_bow_jacuzzi":true,"has_side_balcony":false,"style":"modern_explorer"}}' \
  http://localhost:8000/api/generate-3d-model
```

Example response:
```json
{
  "boat_id": "boat_ab12cd34",
  "model_url": "/models/boat_ab12cd34.glb"
}
```
```

### GET /api/boat/{boat_id}
Fetch stored boat data, model URL, and plan images.

Example request:
```bash
curl http://localhost:8000/api/boat/boat_123
```

Example response:
```json
{
  "boat_params": {
    "model_name": "DOM133",
    "loa_m": 40.5,
    "beam_m": 8.2,
    "draft_m": 2.1,
    "decks": 3,
    "has_aft_pool": true,
    "has_bow_jacuzzi": true,
    "has_side_balcony": false,
    "style": "modern_explorer"
  },
  "model_url": "/models/boat_ab12cd34.glb",
  "plans": {
    "main_deck": "/plans/boat_ab12cd34_main_deck.png",
    "upper_deck": "/plans/boat_ab12cd34_upper_deck.png"
  }
}
```

## Static files
- `/models` serves files from `backend/storage/models`.
- `/plans` serves files from `backend/storage/plans`.

## Error codes
- 400 Bad Request: invalid file type.
  - Fix: send a PDF file.
- 500 Internal Server Error: unexpected error.
  - Fix: check server logs.

## SDK usage examples

### Python (requests)
```python
import requests

with open("brochure.pdf", "rb") as handle:
    response = requests.post(
        "http://localhost:8000/api/upload-brochure",
        files={"file": handle},
    )
response.raise_for_status()
boat = response.json()

model_response = requests.post(
    "http://localhost:8000/api/generate-3d-model",
    json={"boat_id": boat["boat_id"]},
)
model_response.raise_for_status()
print(model_response.json())

boat_response = requests.get(
    f"http://localhost:8000/api/boat/{boat['boat_id']}",
)
boat_response.raise_for_status()
print(boat_response.json())
```

### JavaScript (fetch)
```javascript
const form = new FormData();
form.append("file", fileInput.files[0]);

const uploadRes = await fetch("http://localhost:8000/api/upload-brochure", {
  method: "POST",
  body: form,
});
const boat = await uploadRes.json();

const generateRes = await fetch("http://localhost:8000/api/generate-3d-model", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ boat_id: boat.boat_id }),
});
const generated = await generateRes.json();
console.log(generated);

const boatRes = await fetch(`http://localhost:8000/api/boat/${boat.boat_id}`);
const boatData = await boatRes.json();
console.log(boatData);
```
