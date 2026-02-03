# T-015: Backend API Review - Splat/Hotspots Endpoints

## Executive Summary

**Review Status:** 7 issues identified (3 HIGH, 2 MED, 2 LOW)  
**OpenAPI:** Needs updates for 4 new endpoints  
**Tests:** None exist - recommend pytest suite  
**Security:** File upload validation needs hardening

---

## Issues Found

### 🔴 HIGH: File Upload Security Vulnerabilities

**Location:** [main.py L156-178](file:///mnt/c/Users/beatr/yacht3d/backend/main.py#L156-L178)

**Issue #1: Missing File Size Validation**
```python
# CURRENT: No size limit
content = await file.read()
```

**Risk:** DoS attack via large file uploads (splat files can be 500MB+).

**Fix:**
```python
MAX_SPLAT_SIZE = 500 * 1024 * 1024  # 500MB

@app.post("/api/boat/{boat_id}/upload-splat")
async def upload_boat_splat(boat_id: str, file: UploadFile = File(...)) -> dict:
    if not file.filename:
        raise HTTPException(status_code=400, detail="Missing filename.")
    
    # VALIDATE SIZE BEFORE READING
    file.file.seek(0, 2)  # Seek to end
    size = file.file.tell()
    file.file.seek(0)  # Reset to start
    
    if size > MAX_SPLAT_SIZE:
        raise HTTPException(
            status_code=413, 
            detail=f"File too large: {size} bytes (max {MAX_SPLAT_SIZE})"
        )
    
    ext = Path(file.filename).suffix.lower()
    if ext not in {".splat", ".ply", ".ksplat"}:
        raise HTTPException(status_code=400, detail="Only .splat, .ksplat, or .ply files are supported.")
    
    # ... rest of code
```

**Issue #2: Path Traversal Risk**
```python
# CURRENT: Direct use of filename
splat_path = SPLATS_DIR / f"{boat_id}{ext}"
```

**Risk:** Malicious filenames like `../../etc/passwd.splat` could write outside splats dir.

**Fix:**
```python
import re

# Sanitize boat_id (should be alphanumeric + underscore only)
if not re.match(r'^[a-zA-Z0-9_-]+$', boat_id):
    raise HTTPException(status_code=400, detail="Invalid boat_id format.")

# Use only boat_id + validated extension (ignore user filename)
splat_path = SPLATS_DIR / f"{boat_id}{ext}"
```

**Issue #3: No Content-Type Validation**

Currently accepts any file with `.splat` extension regardless of actual content.

**Fix:** Add magic number validation for PLY files (starts with `ply\n`):
```python
# After reading content
if ext == ".ply":
    if not content[:4] == b'ply\n':
        raise HTTPException(status_code=400, detail="Invalid PLY file format.")
```

---

### 🔴 HIGH: Missing Response Models for New Endpoints

**Location:** [main.py L128-178](file:///mnt/c/Users/beatr/yacht3d/backend/main.py#L128-L178)

**Problem:** New endpoints return untyped `dict`, bypassing Pydantic validation.

**Current:**
```python
@app.get("/api/boat/{boat_id}/splat")
def get_boat_splat(boat_id: str) -> dict:  # ❌ Untyped
    ...
    return {"splat_url": record.get("splat_url")}
```

**Fix:** Add response models to [schemas.py](file:///mnt/c/Users/beatr/yacht3d/backend/schemas.py):

```python
# ADD TO schemas.py

class SplatResponse(BaseModel):
    splat_url: Optional[str] = None

class HotspotsResponse(BaseModel):
    hotspots: List[Hotspot] = Field(default_factory=list)

class UploadSplatResponse(BaseModel):
    splat_url: str
```

**Then update endpoints:**
```python
from schemas import SplatResponse, HotspotsResponse, UploadSplatResponse

@app.get("/api/boat/{boat_id}/splat", response_model=SplatResponse)
def get_boat_splat(boat_id: str) -> SplatResponse:
    ...
    return SplatResponse(splat_url=record.get("splat_url"))

@app.get("/api/boat/{boat_id}/hotspots", response_model=HotspotsResponse)
def get_boat_hotspots(boat_id: str) -> HotspotsResponse:
    ...
    return HotspotsResponse(hotspots=record.get("hotspots", []))

@app.post("/api/boat/{boat_id}/hotspots", response_model=HotspotsResponse)
def update_boat_hotspots(boat_id: str, payload: HotspotsUpdate) -> HotspotsResponse:
    ...
    return HotspotsResponse(hotspots=payload.hotspots)

@app.post("/api/boat/{boat_id}/upload-splat", response_model=UploadSplatResponse)
async def upload_boat_splat(boat_id: str, file: UploadFile = File(...)) -> UploadSplatResponse:
    ...
    return UploadSplatResponse(splat_url=splat_url)
```

**Benefit:** Auto-generates OpenAPI schema, enforces response contract, enables frontend type generation.

---

### 🔴 HIGH: Hotspot Position Validation Too Permissive

**Location:** [schemas.py L39-44](file:///mnt/c/Users/beatr/yacht3d/backend/schemas.py#L39-L44)

**Issue:** Positions allow any float values, including NaN/Inf.

**Current:**
```python
class Hotspot(BaseModel):
    id: str
    position: conlist(float, min_items=3, max_items=3)  # x, y, z
    label: str
```

**Problem:** No bounds checking. User could submit:
```json
{"id": "test", "position": [999999, -999999, NaN], "label": "Invalid"}
```

**Fix:** Add reasonable bounds and validators:
```python
from pydantic import Field, validator
from typing import List

class Hotspot(BaseModel):
    id: str = Field(..., min_length=1, max_length=100, pattern=r'^[a-zA-Z0-9_-]+$')
    position: List[float] = Field(..., min_items=3, max_items=3)
    label: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=1000)
    plan_ref: Optional[PlanRef] = None
    
    @validator('position')
    def validate_position(cls, v):
        for coord in v:
            if not (-1000.0 <= coord <= 1000.0):
                raise ValueError(f"Position coordinate {coord} out of bounds [-1000, 1000]")
            if not isinstance(coord, (int, float)) or coord != coord:  # NaN check
                raise ValueError(f"Invalid position coordinate: {coord}")
        return v
    
    @validator('label', 'description')
    def strip_whitespace(cls, v):
        return v.strip() if v else v
```

---

### 🟡 MEDIUM: CORS Headers Not Set for Splat Files

**Location:** [main.py L54-56](file:///mnt/c/Users/beatr/yacht3d/backend/main.py#L54-L56)

**Issue:** Splat files served via StaticFiles don't inherit CORS middleware headers.

**Current:**
```python
app.mount("/splats", StaticFiles(directory=SPLATS_DIR), name="splats")
```

**Problem:** Browser may block splat file fetch from frontend due to CORS.

**Fix Option A:** Custom route with headers:
```python
from fastapi.responses import FileResponse

@app.get("/splats/{filename}")
async def serve_splat(filename: str):
    # Sanitize filename
    if not re.match(r'^[a-zA-Z0-9_-]+\.(splat|ply|ksplat)$', filename):
        raise HTTPException(status_code=400, detail="Invalid filename.")
    
    splat_path = SPLATS_DIR / filename
    if not splat_path.exists():
        raise HTTPException(status_code=404, detail="Splat file not found.")
    
    return FileResponse(
        splat_path,
        media_type="application/octet-stream",
        headers={
            "Access-Control-Allow-Origin": "*",  # Or specific origin
            "Cross-Origin-Embedder-Policy": "require-corp",  # For SharedArrayBuffer
            "Cross-Origin-Resource-Policy": "cross-origin",
        }
    )
```

**Fix Option B:** Use StaticFiles with custom middleware (more complex).

**Recommendation:** Use Option A for splat files (requires COOP/COEP anyway per T-012).

---

### 🟡 MEDIUM: Hotspot ID Collision Not Prevented

**Location:** [main.py L146-153](file:///mnt/c/Users/beatr/yacht3d/backend/main.py#L146-L153)

**Issue:** POST endpoint replaces entire hotspot list but doesn't check for duplicate IDs within payload.

**Scenario:**
```json
{
  "hotspots": [
    {"id": "master_suite", "position": [0,0,0], "label": "A"},
    {"id": "master_suite", "position": [1,1,1], "label": "B"}  // Duplicate ID!
  ]
}
```

**Current behavior:** Both saved, causing frontend confusion.

**Fix:** Add validator to `HotspotsUpdate`:
```python
class HotspotsUpdate(BaseModel):
    hotspots: List[Hotspot] = Field(default_factory=list)
    
    @validator('hotspots')
    def check_unique_ids(cls, v):
        ids = [h.id for h in v]
        if len(ids) != len(set(ids)):
            duplicates = [id for id in ids if ids.count(id) > 1]
            raise ValueError(f"Duplicate hotspot IDs found: {set(duplicates)}")
        return v
```

---

### 🟢 LOW: Inconsistent Error Messages

**Examples:**
- L67: `"Only PDF files are supported."`
- L162: `"Only .splat, .ksplat, or .ply files are supported."`

**Recommendation:** Standardize format:
```python
# Use consistent structure
raise HTTPException(
    status_code=400,
    detail={
        "error": "invalid_file_type",
        "message": "Only .splat, .ksplat, or .ply files are supported.",
        "allowed_extensions": [".splat", ".ply", ".ksplat"]
    }
)
```

---

### 🟢 LOW: No Logging for Splat Upload Events

**Issue:** Splat uploads are silent—no audit trail for debugging or monitoring.

**Fix:** Add logging:
```python
import logging

logger = logging.getLogger(__name__)

@app.post("/api/boat/{boat_id}/upload-splat", response_model=UploadSplatResponse)
async def upload_boat_splat(boat_id: str, file: UploadFile = File(...)) -> UploadSplatResponse:
    logger.info(f"Splat upload started: boat_id={boat_id}, filename={file.filename}")
    
    # ... validation ...
    
    splat_path.write_bytes(content)
    logger.info(f"Splat saved: {splat_path} ({len(content)} bytes)")
    
    update_boat_record(boat_id, {"splat_url": splat_url})
    logger.info(f"Boat record updated: boat_id={boat_id}, splat_url={splat_url}")
    
    return UploadSplatResponse(splat_url=splat_url)
```

---

## OpenAPI Schema Updates

### Current State
FastAPI auto-generates OpenAPI schema from endpoint decorators. Missing:
1. Response models for new endpoints → incomplete schema
2. Request body examples → poor developer experience
3. Error response documentation → undocumented 4xx/5xx codes

### Recommended Updates

**Add to [main.py](file:///mnt/c/Users/beatr/yacht3d/backend/main.py) at top level:**

```python
app = FastAPI(
    title="Yacht Brochure API",
    version="0.2.0",  # Bump for splat/hotspots features
    description="""
    API for yacht brochure parsing, 3D model generation, and Gaussian Splatting scene management.
    
    **Features:**
    - PDF brochure upload and parsing
    - 3D GLB model generation
    - Gaussian Splat (.splat/.ply/.ksplat) scene upload
    - Interactive hotspot management for 3D navigation
    """,
    contact={
        "name": "Yacht3D Team",
        "url": "https://github.com/juliens-blip/yacht3d",
    },
    openapi_tags=[
        {"name": "health", "description": "Health check endpoints"},
        {"name": "upload", "description": "Brochure and asset uploads"},
        {"name": "boats", "description": "Boat data retrieval"},
        {"name": "splats", "description": "Gaussian Splatting scene management"},
        {"name": "hotspots", "description": "3D navigation hotspot management"},
        {"name": "generation", "description": "3D model generation"},
    ]
)
```

**Add tags to endpoints:**
```python
@app.get("/health", tags=["health"])
def health_check() -> dict:
    ...

@app.post("/api/upload-brochure", response_model=UploadResponse, tags=["upload"])
async def upload_brochure(file: UploadFile = File(...)) -> UploadResponse:
    ...

@app.get("/api/boat/{boat_id}", response_model=BoatResponse, tags=["boats"])
def get_boat(boat_id: str) -> BoatResponse:
    ...

@app.get("/api/boat/{boat_id}/splat", response_model=SplatResponse, tags=["splats"])
def get_boat_splat(boat_id: str) -> SplatResponse:
    ...

@app.get("/api/boat/{boat_id}/hotspots", response_model=HotspotsResponse, tags=["hotspots"])
def get_boat_hotspots(boat_id: str) -> HotspotsResponse:
    ...

@app.post("/api/boat/{boat_id}/hotspots", response_model=HotspotsResponse, tags=["hotspots"])
def update_boat_hotspots(boat_id: str, payload: HotspotsUpdate) -> HotspotsResponse:
    ...

@app.post("/api/boat/{boat_id}/upload-splat", response_model=UploadSplatResponse, tags=["splats"])
async def upload_boat_splat(boat_id: str, file: UploadFile = File(...)) -> UploadSplatResponse:
    ...
```

**Add example responses:**
```python
@app.get(
    "/api/boat/{boat_id}/hotspots",
    response_model=HotspotsResponse,
    tags=["hotspots"],
    responses={
        200: {
            "description": "Hotspots retrieved successfully",
            "content": {
                "application/json": {
                    "example": {
                        "hotspots": [
                            {
                                "id": "master_suite",
                                "position": [1.2, 1.5, -0.8],
                                "label": "Master Suite",
                                "description": "Owner cabin with ensuite",
                                "plan_ref": {"deck": "main_deck", "x": 0.62, "y": 0.41}
                            }
                        ]
                    }
                }
            }
        },
        404: {"description": "Boat not found"}
    }
)
def get_boat_hotspots(boat_id: str) -> HotspotsResponse:
    ...
```

**Export OpenAPI JSON:**
```bash
# Add to backend README
uvicorn main:app --reload &
curl http://localhost:8000/openapi.json > docs/openapi.json
```

---

## Recommended Test Suite

### Test File Structure
```
backend/
  tests/
    __init__.py
    conftest.py              # Pytest fixtures
    test_health.py
    test_upload.py
    test_boats.py
    test_splats.py           # NEW
    test_hotspots.py         # NEW
    test_integration.py      # End-to-end
```

### Test Coverage Requirements

**Splat Endpoints (`test_splats.py`):**
```python
import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_upload_splat_success(tmp_boat_id, sample_splat_file):
    """Upload valid .splat file"""
    response = client.post(
        f"/api/boat/{tmp_boat_id}/upload-splat",
        files={"file": ("test.splat", sample_splat_file, "application/octet-stream")}
    )
    assert response.status_code == 200
    assert response.json()["splat_url"] == f"/splats/{tmp_boat_id}.splat"

def test_upload_splat_invalid_extension(tmp_boat_id):
    """Reject .txt file"""
    response = client.post(
        f"/api/boat/{tmp_boat_id}/upload-splat",
        files={"file": ("test.txt", b"fake data", "text/plain")}
    )
    assert response.status_code == 400
    assert "Only .splat" in response.json()["detail"]

def test_upload_splat_boat_not_found():
    """Return 404 for nonexistent boat_id"""
    response = client.post(
        "/api/boat/invalid_id/upload-splat",
        files={"file": ("test.splat", b"data", "application/octet-stream")}
    )
    assert response.status_code == 404

def test_upload_splat_too_large(tmp_boat_id):
    """Reject file over 500MB"""
    large_file = b"x" * (501 * 1024 * 1024)
    response = client.post(
        f"/api/boat/{tmp_boat_id}/upload-splat",
        files={"file": ("huge.splat", large_file, "application/octet-stream")}
    )
    assert response.status_code == 413

def test_get_splat_url(tmp_boat_id_with_splat):
    """Fetch splat URL"""
    response = client.get(f"/api/boat/{tmp_boat_id_with_splat}/splat")
    assert response.status_code == 200
    assert "splat_url" in response.json()

def test_get_splat_url_none(tmp_boat_id):
    """Return null splat_url if not uploaded"""
    response = client.get(f"/api/boat/{tmp_boat_id}/splat")
    assert response.status_code == 200
    assert response.json()["splat_url"] is None
```

**Hotspot Endpoints (`test_hotspots.py`):**
```python
def test_update_hotspots_success(tmp_boat_id):
    """Replace hotspots list"""
    payload = {
        "hotspots": [
            {"id": "hs1", "position": [1.0, 2.0, 3.0], "label": "Test Hotspot"}
        ]
    }
    response = client.post(f"/api/boat/{tmp_boat_id}/hotspots", json=payload)
    assert response.status_code == 200
    assert len(response.json()["hotspots"]) == 1

def test_update_hotspots_duplicate_ids(tmp_boat_id):
    """Reject duplicate hotspot IDs"""
    payload = {
        "hotspots": [
            {"id": "dup", "position": [0, 0, 0], "label": "A"},
            {"id": "dup", "position": [1, 1, 1], "label": "B"},
        ]
    }
    response = client.post(f"/api/boat/{tmp_boat_id}/hotspots", json=payload)
    assert response.status_code == 422  # Validation error
    assert "Duplicate" in response.json()["detail"][0]["msg"]

def test_update_hotspots_invalid_position(tmp_boat_id):
    """Reject out-of-bounds position"""
    payload = {
        "hotspots": [
            {"id": "test", "position": [9999, 0, 0], "label": "Invalid"}
        ]
    }
    response = client.post(f"/api/boat/{tmp_boat_id}/hotspots", json=payload)
    assert response.status_code == 422

def test_get_hotspots_empty(tmp_boat_id):
    """Return empty list if no hotspots"""
    response = client.get(f"/api/boat/{tmp_boat_id}/hotspots")
    assert response.status_code == 200
    assert response.json()["hotspots"] == []

def test_get_hotspots_after_update(tmp_boat_id):
    """Verify GET returns POST data"""
    payload = {"hotspots": [{"id": "test", "position": [1, 2, 3], "label": "Test"}]}
    client.post(f"/api/boat/{tmp_boat_id}/hotspots", json=payload)
    
    response = client.get(f"/api/boat/{tmp_boat_id}/hotspots")
    assert response.status_code == 200
    assert response.json()["hotspots"][0]["id"] == "test"
```

**Fixtures (`conftest.py`):**
```python
import pytest
from pathlib import Path

@pytest.fixture
def tmp_boat_id(client):
    """Create temporary boat record"""
    response = client.post(
        "/api/generate-3d-model",
        json={
            "boat_params": {
                "model_name": "Test",
                "loa_m": 40.0,
                "beam_m": 8.0,
                "draft_m": 2.0,
                "decks": 2,
                "has_aft_pool": False,
                "has_bow_jacuzzi": False,
                "has_side_balcony": False,
                "style": "modern_explorer"
            }
        }
    )
    boat_id = response.json()["boat_id"]
    yield boat_id
    # Cleanup: delete boat record

@pytest.fixture
def sample_splat_file():
    """Generate minimal valid .splat file"""
    # Splat header: magic number + placeholder data
    return b"SPLAT\x00\x00\x00" + b"\x00" * 100
```

### Test Execution

**Install pytest:**
```bash
cd backend
pip install pytest pytest-cov httpx
```

**Run tests:**
```bash
# All tests
pytest

# With coverage
pytest --cov=. --cov-report=html

# Specific file
pytest tests/test_splats.py -v

# Run only splat/hotspot tests
pytest tests/test_splats.py tests/test_hotspots.py -v
```

**CI Integration (GitHub Actions):**
```yaml
# .github/workflows/backend-tests.yml
name: Backend Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - run: pip install -r backend/requirements.txt
      - run: pip install pytest pytest-cov
      - run: cd backend && pytest --cov=. --cov-report=xml
      - uses: codecov/codecov-action@v3
```

---

## Priority Fixes (Immediate Action)

1. **Add response models** to all endpoints (HIGH) — Enables proper OpenAPI schema
2. **Add file size validation** to splat upload (HIGH) — Prevents DoS
3. **Add hotspot position bounds** (HIGH) — Prevents invalid data
4. **Add CORS headers** to splat file serving (MED) — Fixes browser blocking
5. **Add duplicate ID check** to hotspot update (MED) — Prevents confusion

---

## Files to Modify

| File | Changes | Priority |
|------|---------|----------|
| [backend/schemas.py](file:///mnt/c/Users/beatr/yacht3d/backend/schemas.py) | Add 3 response models + validators | HIGH |
| [backend/main.py](file:///mnt/c/Users/beatr/yacht3d/backend/main.py) | Add size validation, response models, CORS headers, logging | HIGH |
| [docs/api.md](file:///mnt/c/Users/beatr/yacht3d/docs/api.md) | Update examples with new validations | MED |
| `backend/tests/` (new) | Create pytest suite | MED |
| `backend/requirements.txt` | Add `pytest`, `pytest-cov`, `httpx` | LOW |

---

## Estimated Effort

- **Critical fixes (HIGH):** 2-3 hours
- **OpenAPI updates:** 1 hour
- **Test suite scaffold:** 3-4 hours
- **Full test coverage:** 6-8 hours
- **Total:** 12-16 hours

---

## References

- **FastAPI Testing:** https://fastapi.tiangolo.com/tutorial/testing/
- **Pydantic Validators:** https://docs.pydantic.dev/latest/usage/validators/
- **OWASP File Upload:** https://owasp.org/www-community/vulnerabilities/Unrestricted_File_Upload
- **OpenAPI Spec:** https://swagger.io/specification/
