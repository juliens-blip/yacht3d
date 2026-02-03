---
name: splat-pipeline
description: End-to-end workflow for Gaussian Splat assets in yacht3d (upload, storage, API wiring, frontend viewer, hotspot authoring, and COOP/COEP headers).
---

# Splat Pipeline (yacht3d)

Use this skill when adding or maintaining Gaussian Splat support in this repo.

## Quick Workflow

1. **Backend storage + routes**
- Ensure `backend/storage.py` defines `SPLATS_DIR` and `ensure_storage_dirs()` creates it.
- Serve `/splats` in `backend/main.py` via `StaticFiles`.
- Add `splat_url` and `hotspots` to `BoatResponse` in `backend/schemas.py`.
- Add routes:
  - `POST /api/boat/{boat_id}/upload-splat`
  - `GET /api/boat/{boat_id}/splat`
  - `GET /api/boat/{boat_id}/hotspots`
  - `POST /api/boat/{boat_id}/hotspots`

2. **Frontend viewer**
- Add `SplatViewer` alongside `BoatViewer` with a mode toggle.
- Prefer Drei `<Splat>` for `.splat` files; use GaussianSplats3D for `.ksplat`/`.ply`.
- Add COOP/COEP headers in `frontend/vite.config.ts` for advanced renderer.

3. **Hotspot authoring**
- Add `HotspotEditor` in the sidebar.
- Store hotspots via `POST /api/boat/{boat_id}/hotspots`.
- Render hotspots with Drei `<Html>` overlays.

## Notes
- Drei `<Splat>` only supports `.splat` files.
- GaussianSplats3D supports `.splat`, `.ksplat`, `.ply`.
- Always update `docs/api.md` after changing endpoints.
