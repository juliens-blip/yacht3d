# T-034: Splat E2E Test Plan

## Overview
End-to-end test plan for splat upload and hotspots workflow.

## Test Coverage Summary

| Layer | Tests | Status |
|-------|-------|--------|
| Backend API (pytest) | 7 tests | PASS |
| Backend E2E (pytest) | 2 tests | PASS |
| Frontend E2E | Manual steps below | NOT AUTOMATED |

---

## 0. Quick Start: Run All Splat E2E Tests

```bash
# From project root
cd backend

# Activate venv (Windows)
.venv-win/Scripts/activate

# Run all tests (9 total: 7 API + 2 E2E)
python -m pytest tests/ -v

# Run only E2E tests
python -m pytest tests/test_e2e_splat.py -v
```

**Expected output:**
```
tests/test_e2e_splat.py::test_e2e_splat_upload_ply PASSED
tests/test_e2e_splat.py::test_e2e_splat_with_hotspots PASSED
```

---

## 1. Backend API Tests (Existing)

Location: `backend/tests/test_splat_api.py`

| Test | Description | Status |
|------|-------------|--------|
| `test_get_splat_empty` | GET /api/boat/{id}/splat returns null when no splat | PASS |
| `test_upload_splat_success` | POST .splat file saves to disk | PASS |
| `test_upload_splat_invalid_extension` | POST .txt file returns 400 | PASS |
| `test_upload_splat_invalid_ply_header` | POST bad PLY returns 400 | PASS |
| `test_upload_splat_invalid_boat_id` | Path traversal blocked | PASS |
| `test_hotspots_update_and_get` | POST + GET hotspots round-trip | PASS |
| `test_hotspots_validation_out_of_bounds` | Position >1000 rejected | PASS |

Run: `cd backend && .venv-win/Scripts/python -m pytest tests/ -v`

---

## 2. Frontend E2E Test Steps (Manual)

### Prerequisites
- Backend running: `cd backend && uvicorn main:app --reload`
- Frontend running: `cd frontend && npm run dev`
- Sample .splat file (see Required Assets below)

### Test Case E2E-01: Full Splat Upload Flow

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Navigate to http://localhost:5173 | App loads |
| 2 | Upload a PDF brochure | Boat created, model displayed |
| 3 | Click "Splat Scene" upload input | File picker opens |
| 4 | Select sample.splat file | File name shown |
| 5 | Click "Upload Splat" | Loading indicator, then success |
| 6 | Toggle to "Splat View" | Splat viewer loads (or fallback message if empty) |

### Test Case E2E-02: Hotspot Creation Flow

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | With boat loaded, ensure "Model View" active | 3D model visible |
| 2 | Click "Add Hotspot at View Target" | Hotspot marker appears |
| 3 | Enter label "Master Suite" | Label shown in list |
| 4 | Click hotspot in 3D view | Label tooltip visible |
| 5 | Switch to "Splat View" | Hotspots persist |
| 6 | Refresh page | Hotspots reloaded from API |

### Test Case E2E-03: Error Handling

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Try uploading .txt file | Error: "Only .splat, .ksplat, or .ply" |
| 2 | Try uploading before PDF upload | "Upload a brochure first" message |
| 3 | Try invalid PLY file | Error: "Invalid PLY header" |

---

## 3. Required Assets

### Available Test Assets (in repo)

| File | Size | Location | Notes |
|------|------|----------|-------|
| `test_small.ply` | ~1.7KB | `backend/tests/test_assets/` | 100 points, valid PLY |
| `test_medium.ply` | ~15KB | `backend/tests/test_assets/` | 1000 points, valid PLY |

### Generate Test PLY On-Demand

```bash
cd backend/tests
python generate_test_splat.py
# Outputs: test_assets/test_small.ply, test_assets/test_medium.ply
```

### Programmatic Generation (in tests)

```python
from generate_test_splat import generate_minimal_ply

# Returns bytes, no file I/O
ply_data = generate_minimal_ply(num_points=50)
```

### For Real Splat Files (Optional)

**SuperSplat Editor:**
1. Visit https://playcanvas.com/supersplat/editor
2. Load any demo scene
3. Export as .splat

**Nerfstudio (if CUDA available):**
```bash
pip install nerfstudio
ns-process-data images --data ./photos
ns-train gaussian-splatting --data ./outputs
ns-export gaussian-splat --load-config outputs/config.yml --output-dir ./splat
```

---

## 4. Blockers (Resolved)

| Blocker | Status | Resolution |
|---------|--------|------------|
| ~~No PLY asset in repo~~ | RESOLVED | `generate_test_splat.py` + test_assets/ |
| No Playwright/Cypress setup | OPEN | Manual testing documented; Phase 2 automation |
| COOP/COEP headers in some browsers | OPEN | Drei fallback works without SharedArrayBuffer |

---

## 5. Automation Recommendations (Phase 2)

1. **Add Playwright**: `npm init playwright@latest` in frontend
2. **Mock splat fixture**: Small valid .splat in `frontend/public/fixtures/`
3. **CI integration**: GitHub Actions with pytest + Playwright

---

## 6. Quick Smoke Test Commands

```bash
# Backend health
curl http://localhost:8000/health

# Upload splat (with existing boat_id)
curl -X POST "http://localhost:8000/api/boat/boat_870bb19f/upload-splat" \
  -F "file=@sample.splat"

# Get splat URL
curl "http://localhost:8000/api/boat/boat_870bb19f/splat"

# Update hotspots
curl -X POST "http://localhost:8000/api/boat/boat_870bb19f/hotspots" \
  -H "Content-Type: application/json" \
  -d '{"hotspots":[{"id":"h1","position":[1,2,3],"label":"Helm"}]}'

# Get hotspots
curl "http://localhost:8000/api/boat/boat_870bb19f/hotspots"
```

---

## Test Plan Status: COMPLETE

- Backend API tests: 7/7 passing
- Backend E2E tests: 2/2 passing (PLY upload + hotspots workflow)
- Frontend E2E: Manual steps documented
- Required assets: PLY generator + test files in repo
- Blockers: PLY blocker resolved; frontend automation deferred to Phase 2

---

## T-039 Addendum: Splat E2E Steps (Now That PLY Exists)

### Step-by-Step Backend E2E (Automated)

1. **Generate PLY in memory:**
   ```python
   from generate_test_splat import generate_minimal_ply
   ply_data = generate_minimal_ply(num_points=100)
   ```

2. **Upload PLY to boat:**
   ```python
   files = {"file": ("yacht.ply", ply_data, "application/octet-stream")}
   response = client.post(f"/api/boat/{boat_id}/upload-splat", files=files)
   assert response.status_code == 200
   ```

3. **Verify storage:**
   ```python
   from storage import SPLATS_DIR
   stored = Path(SPLATS_DIR) / f"{boat_id}.ply"
   assert stored.exists()
   ```

4. **Add hotspots:**
   ```python
   hotspots = {"hotspots": [{"id": "bow", "position": [0,0.5,1], "label": "Bow"}]}
   response = client.post(f"/api/boat/{boat_id}/hotspots", json=hotspots)
   assert response.status_code == 200
   ```

5. **Retrieve and verify:**
   ```python
   splat = client.get(f"/api/boat/{boat_id}/splat").json()
   assert splat["splat_url"].endswith(".ply")

   hotspots = client.get(f"/api/boat/{boat_id}/hotspots").json()
   assert len(hotspots["hotspots"]) == 1
   ```

### Step-by-Step Frontend E2E (Manual)

1. Start backend: `cd backend && uvicorn main:app --reload`
2. Start frontend: `cd frontend && npm run dev`
3. Open http://localhost:5173
4. Upload any PDF brochure → boat created
5. Use file picker in "Splat Scene" section, select `backend/tests/test_assets/test_medium.ply`
6. Click "Upload Splat" → should succeed
7. Toggle to "Splat View" → point cloud should render (100-1000 colored points)
8. In Model View, click "Add Hotspot" → marker appears
9. Refresh page → hotspots persist
