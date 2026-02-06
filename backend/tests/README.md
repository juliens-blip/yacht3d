# Backend Test Suite

## Test Files

- **`test_splat_api.py`**: Unit tests for splat/hotspot API endpoints (7 tests)
- **`test_e2e_splat.py`**: E2E tests for splat upload workflow with PLY files (2 tests)
- **`test_blender_gemini_integration.py`**: Integration tests for Blender + Gemini features (16 tests)
- **`generate_test_splat.py`**: Utility to generate minimal PLY point cloud files for testing

## Running Tests

```bash
# All tests
pytest tests/ -v

# Specific test file
pytest tests/test_e2e_splat.py -v

# With coverage
pytest tests/ --cov=. --cov-report=html
```

## Generating Test PLY Files

The `generate_test_splat.py` script creates valid binary PLY point cloud files for testing:

```python
from tests.generate_test_splat import generate_minimal_ply, save_test_ply

# Generate in-memory PLY data
ply_bytes = generate_minimal_ply(num_points=100)

# Save to file
save_test_ply("output/test.ply", num_points=500)
```

### CLI Usage

```bash
cd backend/tests
python3 generate_test_splat.py
```

This generates:
- `test_assets/test_small.ply` (~1.7KB, 100 points)
- `test_assets/test_medium.ply` (~15KB, 1000 points)

## Test Assets

Pre-generated PLY files are stored in `tests/test_assets/` and used by E2E tests.

## Test Coverage

Current coverage: **25 tests**

### Core Features (9 tests)
- ✅ Splat upload (valid/invalid extensions)
- ✅ PLY header validation
- ✅ Hotspot CRUD operations
- ✅ Hotspot position validation (NaN, bounds)
- ✅ boat_id format validation
- ✅ E2E workflow (upload PLY + add hotspots)

### Blender/Gemini Integration (16 tests)
- ✅ Blender executable detection & version check
- ✅ Blender GLB generation & error handling
- ✅ Gemini API initialization & key validation
- ✅ Gemini yacht design generation
- ✅ Combined pipeline (Blender + Gemini)
- ✅ Fallback behavior when features unavailable
- ✅ Environment configuration (BLENDER_PATH, GEMINI_API_KEY)
- ✅ Performance & timeout handling

**Note:** Blender/Gemini tests auto-skip when features not configured.
