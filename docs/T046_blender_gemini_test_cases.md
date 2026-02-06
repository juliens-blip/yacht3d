# T-046: Additional Test Cases for Blender & Gemini Integration

**Date:** 2026-02-03  
**Status:** Comprehensive test suite created  
**Purpose:** Ensure optional enhancement features (Blender + Gemini) work correctly when activated

---

## Test Coverage Summary

| Category | Tests | Coverage |
|----------|-------|----------|
| **Blender Integration** | 4 tests | Executable detection, version check, GLB generation, error handling |
| **Gemini API** | 5 tests | Initialization, package import, key validation, design generation, fallback |
| **Combined Pipeline** | 2 tests | Full pipeline with enhancements, fallback without |
| **Environment Config** | 3 tests | Env var handling, feature detection, status serialization |
| **Performance** | 2 tests | Timeout handling, retry logic verification |
| **TOTAL** | **16 tests** | Full integration coverage |

---

## Test File Structure

```
backend/tests/
├── test_blender_gemini_integration.py  (NEW - 16 tests)
├── test_splat_api.py                   (7 tests - splat/hotspots)
├── test_e2e_splat.py                   (2 tests - E2E workflow)
└── conftest.py                         (test fixtures)
```

---

## Test Categories

### 1. Blender Integration Tests

#### `test_blender_executable_detection`
- **Purpose:** Verify Blender detection via `BLENDER_PATH` or system `PATH`
- **Asserts:** Returns valid path or None (no crash)
- **Skip:** Never (always safe to run)

#### `test_blender_version_check`
- **Purpose:** Verify Blender responds to `--version` command
- **Asserts:** Exit code 0, stdout contains "Blender"
- **Skip:** If Blender not installed

#### `test_blender_generate_minimal_model`
- **Purpose:** Test full Blender pipeline generates valid GLB
- **Inputs:** Minimal boat params + silhouette curve
- **Asserts:** 
  - GLB file created
  - File size > 0
  - Valid glTF magic bytes (`glTF`)
- **Skip:** If Blender not installed

#### `test_blender_missing_raises_error`
- **Purpose:** Verify clear error when Blender unavailable
- **Asserts:** `RuntimeError` with "Blender executable not found"
- **Skip:** Never (tests error path)

---

### 2. Gemini API Integration Tests

#### `test_gemini_architect_initialization`
- **Purpose:** Verify `LLM3DArchitect` initializes based on env vars
- **Asserts:** 
  - No crash
  - Model initialized if key present
  - Graceful degradation if missing
- **Skip:** Never

#### `test_gemini_package_import`
- **Purpose:** Verify `google-generativeai` package importable
- **Asserts:** Import succeeds
- **Skip:** If package not installed

#### `test_gemini_api_key_validation`
- **Purpose:** Validate API key format
- **Asserts:**
  - Starts with `AIza`
  - Length > 30 characters
- **Skip:** If `GEMINI_API_KEY` not set

#### `test_gemini_design_yacht_basic`
- **Purpose:** Test yacht design generation via Gemini API
- **Inputs:** Boat params (no images)
- **Asserts:**
  - Returns dict
  - Contains expected keys: `hull_profile`, `superstructure`, `materials`
- **Skip:** If Gemini not configured
- **Note:** May incur API costs (~$0.01/call)

#### `test_gemini_fallback_when_missing`
- **Purpose:** Test graceful fallback when API key missing
- **Asserts:** Returns `None` or `{}` (no crash)
- **Skip:** Never

---

### 3. Combined Integration Tests

#### `test_full_pipeline_with_enhancements`
- **Purpose:** End-to-end test with both Blender + Gemini active
- **Workflow:**
  1. LLM Architect designs yacht (Gemini)
  2. Blender generates high-quality mesh
  3. GLB file produced
- **Asserts:** Valid GLB file created
- **Skip:** If either Blender or Gemini unavailable
- **Note:** Full integration test; may take 30-60s

#### `test_pipeline_fallback_without_enhancements`
- **Purpose:** Verify fallback to wireframe when enhancements disabled
- **Asserts:** Model still generated (procedural wireframe)
- **Skip:** Never
- **Note:** Tests core functionality without optional deps

---

### 4. Environment & Configuration Tests

#### `test_blender_path_env_var`
- **Purpose:** Verify `BLENDER_PATH` env var is respected
- **Asserts:** Custom path returned when set
- **Skip:** Never

#### `test_gemini_key_env_var`
- **Purpose:** Verify `GEMINI_API_KEY` is read correctly
- **Asserts:** Architect has key if env var set
- **Skip:** Never

#### `test_feature_detection`
- **Purpose:** Test availability detection for both features
- **Outputs:** 
  ```json
  {
    "blender": true/false,
    "gemini": true/false,
    "enhancements": true/false
  }
  ```
- **Asserts:** Status dict serializable to JSON
- **Skip:** Never

---

### 5. Performance & Timeout Tests

#### `test_blender_timeout_handling`
- **Purpose:** Verify Blender subprocess has reasonable timeout
- **Asserts:** 
  - `DEFAULT_TIMEOUT_SEC > 0`
  - Timeout ≤ 300s (5 minutes)
- **Skip:** If Blender not installed

#### `test_gemini_retry_logic`
- **Purpose:** Verify Gemini calls have backoff/retry logic
- **Method:** Inspect source for `@backoff` decorator
- **Skip:** If Gemini not configured

---

## Running the Tests

### All Tests (including Blender/Gemini if configured)

```bash
cd backend
pytest tests/test_blender_gemini_integration.py -v
```

### Skip Integration Tests (unit tests only)

```bash
pytest tests/test_blender_gemini_integration.py -v -m "not slow"
```

### Run Only When Features Are Active

```bash
# Only if Blender installed
pytest tests/test_blender_gemini_integration.py::TestBlenderIntegration -v

# Only if Gemini configured
pytest tests/test_blender_gemini_integration.py::TestGeminiIntegration -v

# Full pipeline (requires both)
pytest tests/test_blender_gemini_integration.py::TestBlenderGeminiCombined -v
```

### Check Feature Availability Before Running

```powershell
# Windows
cd backend
.\.venv-win\Scripts\python.exe -c "
from services.blender_pipeline import find_blender_executable
from services.llm_3d_architect import LLM3DArchitect, HAS_GENAI
import os

print('Blender:', '✅' if find_blender_executable() else '❌')
print('Gemini:', '✅' if (os.environ.get('GEMINI_API_KEY') and HAS_GENAI) else '❌')
print('\nSuggested test command:')
if find_blender_executable() and os.environ.get('GEMINI_API_KEY'):
    print('pytest tests/test_blender_gemini_integration.py -v')
else:
    print('pytest tests/test_blender_gemini_integration.py -v -k \"not (blender or gemini)\"')
"
```

---

## Expected Test Results

### Scenario 1: No Enhancements Configured

```
tests/test_blender_gemini_integration.py::TestBlenderIntegration::test_blender_executable_detection PASSED
tests/test_blender_gemini_integration.py::TestBlenderIntegration::test_blender_version_check SKIPPED (Blender not installed)
tests/test_blender_gemini_integration.py::TestBlenderIntegration::test_blender_generate_minimal_model SKIPPED
tests/test_blender_gemini_integration.py::TestGeminiIntegration::test_gemini_architect_initialization PASSED
...
13 passed, 3 skipped in 0.5s
```

### Scenario 2: Blender Only

```
tests/test_blender_gemini_integration.py::TestBlenderIntegration::test_blender_version_check PASSED
tests/test_blender_gemini_integration.py::TestBlenderIntegration::test_blender_generate_minimal_model PASSED
tests/test_blender_gemini_integration.py::TestGeminiIntegration::test_gemini_design_yacht_basic SKIPPED (no API key)
...
14 passed, 2 skipped in 12.3s
```

### Scenario 3: Both Configured

```
tests/test_blender_gemini_integration.py::TestBlenderIntegration::test_blender_generate_minimal_model PASSED
tests/test_blender_gemini_integration.py::TestGeminiIntegration::test_gemini_design_yacht_basic PASSED
tests/test_blender_gemini_integration.py::TestBlenderGeminiCombined::test_full_pipeline_with_enhancements PASSED
...
16 passed in 47.2s
```

---

## Test Maintenance

### Adding New Tests

1. **Blender tests:** Add to `TestBlenderIntegration` class
2. **Gemini tests:** Add to `TestGeminiIntegration` class
3. **Pipeline tests:** Add to `TestBlenderGeminiCombined` class

### Skip Conditions

Use `@pytest.mark.skipif()` for conditional tests:

```python
@pytest.mark.skipif(
    find_blender_executable() is None,
    reason="Blender not installed"
)
def test_new_blender_feature(self):
    ...
```

### Mocking External Services

For tests that don't require actual Blender/Gemini:

```python
from unittest.mock import patch, MagicMock

def test_fallback_logic(self):
    with patch('services.blender_pipeline.find_blender_executable', return_value=None):
        # Test fallback behavior
        ...
```

---

## CI/CD Integration

### GitHub Actions Example

```yaml
# .github/workflows/test.yml
- name: Run tests (core)
  run: pytest tests/ -v -k "not (blender or gemini)"

- name: Run Blender tests (if available)
  if: env.BLENDER_PATH != ''
  run: pytest tests/test_blender_gemini_integration.py::TestBlenderIntegration -v

- name: Run Gemini tests (if key present)
  if: env.GEMINI_API_KEY != ''
  run: pytest tests/test_blender_gemini_integration.py::TestGeminiIntegration -v
```

---

## Cost Considerations

### Gemini API Tests

- **Basic design test:** ~$0.01 per run (text + image processing)
- **Recommendation:** Mock Gemini calls in CI/CD
- **Real API tests:** Run manually or on release branches only

### Blender Tests

- **No cost:** Free software
- **Time cost:** ~10-30s per GLB generation test
- **Recommendation:** Include in all test runs if Blender installed

---

## Troubleshooting

### Test Failures

| Error | Cause | Fix |
|-------|-------|-----|
| `Blender executable not found` | BLENDER_PATH not set | Set env var or install Blender |
| `google.api_core.exceptions.InvalidArgument` | Invalid API key | Check GEMINI_API_KEY format |
| `ModuleNotFoundError: google.generativeai` | Package missing | `pip install google-generativeai` |
| `subprocess.TimeoutExpired` | Blender hanging | Increase `DEFAULT_TIMEOUT_SEC` |
| GLB validation fails | Corrupted output | Check Blender script logs |

### Debug Commands

```bash
# Test Blender directly
blender --version
blender --background --python-expr "import bpy; print(bpy.app.version)"

# Test Gemini API
python -c "
import google.generativeai as genai
import os
genai.configure(api_key=os.environ['GEMINI_API_KEY'])
model = genai.GenerativeModel('gemini-1.5-flash')
response = model.generate_content('Hello')
print(response.text)
"
```

---

## Future Enhancements

### Proposed Additional Tests

1. **Image Input Tests**
   - Test Gemini with actual brochure images
   - Verify silhouette extraction from photos
   - Test plan image analysis

2. **Quality Metrics**
   - Mesh vertex count validation
   - GLB file size checks
   - Geometric accuracy tests (LOA, Beam match params)

3. **Error Recovery**
   - Test Blender script crashes
   - Test Gemini API rate limits
   - Test partial failures (Blender OK, Gemini fails)

4. **Performance Benchmarks**
   - Generation time tracking
   - Memory usage monitoring
   - API call latency

---

## Summary

**Test file created:** `backend/tests/test_blender_gemini_integration.py`  
**Total tests:** 16  
**Coverage:** Blender pipeline, Gemini API, combined workflow, config, performance  
**Skip logic:** Tests auto-skip when features unavailable  
**Cost:** Minimal (Blender free, Gemini ~$0.01/test)  

**Recommendation:** Run full suite manually after Blender/Gemini activation to verify integration.

---

**See also:**
- [T033_blender_gemini_setup.md](file:///mnt/c/Users/beatr/yacht3d/docs/T033_blender_gemini_setup.md) - Setup guide
- [QUICKSTART_BLENDER_GEMINI.md](file:///mnt/c/Users/beatr/yacht3d/QUICKSTART_BLENDER_GEMINI.md) - Quick start
- [backend/tests/README.md](file:///mnt/c/Users/beatr/yacht3d/backend/tests/README.md) - Test suite docs
