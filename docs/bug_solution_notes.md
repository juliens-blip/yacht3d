# Bug / Risk Notes (Deferred)

## Overview
This file logs risks, bugs, or improvements found during autonomous runs. Items are grouped by area with suggested fixes.

## Backend
- **Large splat uploads (DoS risk)**
  - Mitigation: 500MB size limit applied; consider lowering or making env-configurable.
- **Hotspot validation**
  - Added bounds + NaN/Inf checks; adjust bounds if scenes exceed 1000 units.
- **E2E PDF warnings**
  - `backoff` and `networkx` missing caused LLM architecture + wireframe fallback warnings.
  - Blender not found, so pipeline falls back to base model.
  - After installing `mapbox_earcut`, wireframe generator succeeds; Blender still optional for higher fidelity.
  - LLM assist requires `GEMINI_API_KEY` (otherwise disabled).

## Frontend
- **GaussianSplats3D requires COOP/COEP**
  - Dev headers enabled in `frontend/vite.config.ts`. Ensure production server sets headers too.
- **Renderer support by format**
  - Drei `<Splat>` supports `.splat` only. The UI auto-switches to Gaussian renderer for `.ply/.ksplat`.

## Tooling
- **Node engine warning (camera-controls)**
  - Current Node v20 triggers warning (camera-controls expects Node >=22). This is a warning only, but consider upgrading Node for best compatibility.
- **Security audit**
  - `npm audit` reports high vulnerabilities. Run `npm audit fix` when desired.
- **OpenAPI file**
  - `docs/openapi.yaml` is not auto-regenerated. If you need it accurate, re-export from FastAPI docs or update manually.
- **Pytest unavailable**
  - `python3 -m pytest` fails because pytest is not installed and `pip` is unavailable in this environment. Added `backend/requirements-test.txt` plus `backend/tests/` so tests can run as soon as pytest is installed.
