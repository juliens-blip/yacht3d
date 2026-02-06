# Project Memory - yacht3d

## Global State
- **Main goal:** Orchestrate multi-LLM workflow to extend yacht3d toward 2D brochure images -> navigable 3D experience.
- **Progress:** Phase 1 complete (100%) - MVP with splat/hotspot integration done
- **Orchestrator:** Codex
- **Session notes:** All 36 tasks completed. Frontend builds, backend tests pass (7/7). Ready for Phase 2 or production testing.

## Task Assignment Queue
| ID | Task | Assigned To | Priority | Status | Created |
|----|------|-------------|----------|--------|---------|
| T-001 | Review brochure-to-3D pipeline options; validate Gaussian Splatting/photogrammetry viability and constraints | Claude (w3) | HIGH | COMPLETED | 2026-02-02 |
| T-002 | Propose web integration architecture for splat/photogrammetry assets (Three.js/Babylon.js), including hotspots workflow | AMP (w4) | HIGH | COMPLETED | 2026-02-02 |
| T-003 | Inspect current repo for best insertion points (backend/frontend) and sketch minimal integration plan | Codex (w6) | MED | COMPLETED | 2026-02-02 |
| T-004 | Identify free/open-source tools and formats for image-to-3D conversion; list pros/cons | Claude (w3) | MED | COMPLETED | 2026-02-02 |
| T-005 | Recommend Gaussian Splatting web viewer/library for this repo and provide install command + minimal integration notes | Claude (w3) | HIGH | COMPLETED | 2026-02-03 |
| T-006 | Inspect frontend repo for current 3D viewer stack and identify insertion points for splat viewer | AMP (w4) | MED | COMPLETED | 2026-02-03 |
| T-007 | Local repo scan: confirm package managers and dependencies; draft minimal integration steps | Codex (w6) | MED | COMPLETED | 2026-02-03 |
| T-008 | Suggest best response to user's Gaussian Splatting install command question (Claude Code/VibeCode) | Antigravity (w2) | LOW | COMPLETED | 2026-02-03 |
| T-009 | Implement splat viewer + hotspots plumbing (backend + frontend) | Codex (w6) | HIGH | COMPLETED | 2026-02-03 |
| T-010 | Add splat upload + hotspots update endpoints and UI upload form | Codex (w6) | HIGH | COMPLETED | 2026-02-03 |
| T-011 | Design optimal splat viewer path (Drei vs gaussian-splats-3d) + hotspot editor UX suggestions | Claude (w3) | HIGH | COMPLETED | 2026-02-03 |
| T-012 | Implement gaussian-splats-3d viewer integration plan + COOP/COEP guidance | AMP (w4) | MED | COMPLETED | 2026-02-03 |
| T-013 | Implement hotspot visual editor + advanced splat viewer toggle in repo | Codex (w6) | HIGH | COMPLETED | 2026-02-03 |
| T-014 | Review frontend splat/HotspotEditor UX + integration risks; suggest fixes | Claude (w3) | MED | COMPLETED | 2026-02-03 |
| T-015 | Review backend API additions for splat/hotspots; propose OpenAPI updates/tests | AMP (w4) | MED | COMPLETED | 2026-02-03 |
| T-016 | Sanity-check overall flow and potential perf/security pitfalls | Antigravity (w2) | LOW | COMPLETED | 2026-02-03 |
| T-017 | Apply security hardening + UX fixes from reviews (backend + frontend) | Codex (w6) | HIGH | COMPLETED | 2026-02-03 |
| T-019 | Fix frontend build issues (drei hls.js, types, build warnings) | Codex (w6) | HIGH | COMPLETED | 2026-02-03 |
| T-020 | Run backend tests / propose pytest setup + minimal API tests | Claude (w3) | HIGH | COMPLETED | 2026-02-03 |
| T-021 | Run frontend tests (lint/build) and report results | AMP (w4) | MED | COMPLETED | 2026-02-03 |
| T-022 | Run smoke checks or suggest additional test cases for splat workflow | Antigravity (w2) | LOW | COMPLETED | 2026-02-03 |
| T-023 | Implement backend pytest suite for splat/hotspots endpoints | Codex (w6) | HIGH | COMPLETED | 2026-02-03 |
| T-024 | Execute backend pytest suite using Windows venv | Codex (w6) | HIGH | COMPLETED | 2026-02-03 |
| T-025 | E2E PDF upload test with Andala brochure (Windows venv) | Codex (w6) | HIGH | COMPLETED | 2026-02-03 |
| T-026 | Review backend 3D generation pipeline to improve quality (deps + code) | Claude (w3) | HIGH | COMPLETED | 2026-02-03 |
| T-027 | Propose frontend visual quality improvements | AMP (w4) | MED | COMPLETED | 2026-02-03 |
| T-028 | Toolchain quick wins (Blender path, deps) | Antigravity (w2) | LOW | COMPLETED | 2026-02-03 |
| T-029 | Improve 3D quality pipeline (deps + blender order) | Codex (w6) | HIGH | COMPLETED | 2026-02-03 |
| T-030 | Clean backend requirements (remove duplicate numpy) | Codex (w6) | LOW | COMPLETED | 2026-02-03 |
| T-031 | Apply frontend visual quality improvements (lighting, tone mapping, camera) | Codex (w6) | HIGH | COMPLETED | 2026-02-03 |
| T-032 | Plan postprocessing enhancements (Bloom/SSAO) with perf guardrails | Claude (w3) | MED | COMPLETED | 2026-02-03 |
| T-033 | Blender/Gemini setup checklist + automation steps | AMP (w4) | MED | COMPLETED | 2026-02-03 |
| T-034 | Splat E2E test plan (upload + hotspots) + required assets | Antigravity (w2) | LOW | COMPLETED | 2026-02-03 |
| T-035 | Implement optional postprocessing toggle + performance guard | Codex (w6) | MED | COMPLETED | 2026-02-03 |
| T-036 | Re-run frontend build after postprocessing change | Codex (w6) | LOW | COMPLETED | 2026-02-03 |
| T-037 | Propose minimal valid .ply for splat pipeline test + upload steps | Claude (w3) | MED | COMPLETED | 2026-02-03 |
| T-038 | Generate tiny PLY file method for E2E splat test | AMP (w4) | LOW | COMPLETED | 2026-02-03 |
| T-039 | Outline splat E2E steps once PLY exists | Antigravity (w2) | LOW | COMPLETED | 2026-02-03 |
| T-040 | Generate tiny PLY asset + run splat E2E test (upload + hotspots) | Codex (w6) | HIGH | COMPLETED | 2026-02-03 |
| T-045 | Check Blender install status + verify BLENDER_PATH detection | Claude (w3) | MED | COMPLETED | 2026-02-03 |
| T-046 | Additional tests after Blender/Gemini activation | AMP (w4) | LOW | COMPLETED | 2026-02-03 |
| T-047 | Agent-library tooling suggestions for Blender/Gemini automation | Antigravity (w2) | LOW | COMPLETED | 2026-02-03 |
| T-041 | Add Blender/Gemini setup automation scripts | Codex (w6) | MED | COMPLETED | 2026-02-03 |
| T-042 | Review automation scripts for completeness | Claude (w3) | LOW | COMPLETED | 2026-02-03 |
| T-043 | Provide quick-start checklist for Blender/Gemini activation | AMP (w4) | LOW | COMPLETED | 2026-02-03 |
| T-044 | Re-run full test suite after Blender/Gemini script + postFX updates | Codex (w6) | HIGH | COMPLETED | 2026-02-03 |
| T-045 | Check Blender install status + verify BLENDER_PATH detection | Claude (w3) | MED | COMPLETED | 2026-02-03 |
| T-046 | Additional tests after Blender/Gemini activation | AMP (w4) | LOW | COMPLETED | 2026-02-03 |
| T-047 | Agent-library tooling suggestions for Blender/Gemini automation | Antigravity (w2) | LOW | COMPLETED | 2026-02-03 |
| T-048 | Install Blender and validate BLENDER_PATH + E2E PDF with Blender | Codex (w6) | HIGH | COMPLETED | 2026-02-03 |
| T-049 | Add run-all-tests scripts + deployment notes | Codex (w6) | MED | COMPLETED | 2026-02-03 |
| T-050 | Update Gemini model to gemini-flash-latest + verify | Codex (w6) | MED | COMPLETED | 2026-02-03 |
| T-051 | Generate PLY splat from GLB + E2E upload | Codex (w6) | HIGH | COMPLETED | 2026-02-03 |
| T-052 | Add one-click local run scripts | Codex (w6) | MED | COMPLETED | 2026-02-03 |
| T-057 | Install VS Build Tools C++ on D: (offline layout) with nmake.exe | Antigravity (w2) | MED | COMPLETED | 2026-02-04 |
| T-056 | Diagnose why Build Tools C++ install on D: is not providing nmake | Claude (w3) | MED | COMPLETED | 2026-02-04 |
| T-058 | Fix ffmpeg PATH for Nerfstudio ns-process-data | Claude (w3) | HIGH | COMPLETED | 2026-02-04 |
| T-059 | Install COLMAP for Nerfstudio SfM pipeline | Claude (w3) | HIGH | COMPLETED | 2026-02-04 |
| T-060 | Run ns-process-data to generate Nerfstudio dataset | Claude (w3) | HIGH | IN_PROGRESS | 2026-02-04 |

## Task Completion Log
| Date | LLM | Task ID | Duration | Status | Notes |
|------|-----|---------|----------|--------|-------|
| 2026-02-02 | Codex | T-003 | 20m | COMPLETED | Reviewed `backend/main.py`, `backend/schemas.py`, `frontend/src/types/boat.ts`, `frontend/src/components/BoatViewer.tsx`. Identified insertion points for `splat_url`/scene assets in API + viewer; no code changes yet. |
| 2026-02-02 | Claude (w3) | T-001 | - | COMPLETED | Full pipeline review below. Recommends single-image-to-mesh (TripoSR/InstantMesh) over photogrammetry. Gaussian Splatting viable for web via Spark/GaussianSplats3D but overkill for brochure input. See findings in this file. |
| 2026-02-02 | AMP (w4) | T-002 | 15m | COMPLETED | Created `docs/T002_splat_integration_architecture.md`. Proposes @mkkellogg/gaussian-splats-3d for Three.js, new SplatViewer/HotspotOverlay components, 2D→3D coordinate mapping for GA plan hotspot placement, backend API extensions for `/api/boat/{id}/splat` and `/api/boat/{id}/hotspots`. |
| 2026-02-02 | Claude (w3) | T-004 | - | COMPLETED | Image-to-3D tools survey. Findings written inline below. No code changes. |
| 2026-02-03 | Codex | T-007 | 10m | COMPLETED | Repo uses `frontend/package.json` with npm + `package-lock.json`. Three.js stack via `@react-three/fiber`, `@react-three/drei`, `three`. Viewer entry is `frontend/src/components/BoatViewer.tsx` used in `frontend/src/App.tsx`. Likely add splat viewer as sibling component or mode within BoatViewer. No code changes. |
| 2026-02-03 | AMP (w4) | T-006 | 15m | COMPLETED | Inspected `BoatViewer.tsx` (Three.js/R3F/Drei stack: useGLTF, Stage, OrbitControls), `App.tsx` (main state/render), `types/boat.ts`, `package.json`. Splat insertion plan: new `SplatViewer.tsx` component (parallel to BoatViewer), toggle in App.tsx, extend types for splat_url + Hotspot[], HotspotOverlay via Drei Html, ViewModeToggle component. Uses @mkkellogg/gaussian-splats-3d. Doc: `docs/T006_frontend_splat_insertion_points.md`. No code changes. |
| 2026-02-03 | AMP (w4) | T-012 | 25m | COMPLETED | Created comprehensive GaussianSplats3D integration guide (`docs/T012_gaussian_splats_3d_integration_guide.md`). Covers: R3F integration via useThree(), COOP/COEP headers for vite.config.ts + production, 6 known pitfalls (quaternion #274, memory leaks, header config, sorting perf, file formats, OrbitControls conflicts) with workarounds, Drei `<Splat>` alternative for MVP, backend API requirements, production hosting configs. Recommends Drei for quick start, upgrade to GaussianSplats3D for production perf. No code changes. |
| 2026-02-03 | Claude (w3) | T-005 | - | COMPLETED | Splat viewer recommendation below (T-005 Findings). **Primary:** Drei `<Splat>` (already installed, zero-dep). **Advanced:** `@mkkellogg/gaussian-splats-3d` for `.ksplat`/VR/perf. No code changes. |
| 2026-02-03 | Antigravity (w2) | T-008 | 5m | COMPLETED | **Answer:** No install needed for MVP—Drei `<Splat>` already bundled. For advanced: `cd frontend && npm install @mkkellogg/gaussian-splats-3d`. Tool (Claude Code/VibeCode) is irrelevant; npm works identically in any terminal. |
| 2026-02-03 | Codex | T-009 | 35m | COMPLETED | Added splat storage + API fields/endpoints in backend; added SplatViewer, hotspots, and view toggle in frontend; updated API docs. Files: `backend/storage.py`, `backend/schemas.py`, `backend/main.py`, `frontend/src/App.tsx`, `frontend/src/App.css`, `frontend/src/types/boat.ts`, `frontend/src/api/boatApi.ts`, `frontend/src/components/SplatViewer.tsx`, `frontend/src/components/SplatViewer.css`, `frontend/src/components/HotspotOverlay.tsx`, `frontend/src/components/HotspotOverlay.css`, `frontend/src/components/ViewModeToggle.tsx`, `frontend/src/components/ViewModeToggle.css`, `docs/api.md`. |
| 2026-02-03 | Codex | T-010 | 25m | COMPLETED | Added splat upload + hotspots update endpoints and UI upload form. Files: `backend/schemas.py`, `backend/main.py`, `frontend/src/components/SplatUploadForm.tsx`, `frontend/src/components/SplatUploadForm.css`, `frontend/src/App.tsx`, `frontend/src/api/boatApi.ts`, `docs/api.md`. |
| 2026-02-03 | Codex | T-013 | 45m | COMPLETED | Added HotspotEditor + renderer toggle + GaussianSplats3D integration and COOP/COEP headers. Files: `frontend/src/components/HotspotEditor.tsx`, `frontend/src/components/HotspotEditor.css`, `frontend/src/components/SplatRendererToggle.tsx`, `frontend/src/components/SplatRendererToggle.css`, `frontend/src/components/SplatViewer.tsx`, `frontend/src/components/BoatViewer.tsx`, `frontend/src/App.tsx`, `frontend/src/App.css`, `frontend/src/api/boatApi.ts`, `frontend/package.json`, `frontend/package-lock.json`, `frontend/vite.config.ts`, `docs/api.md`. |
| 2026-02-03 | AMP (w4) | T-015 | 30m | COMPLETED | Reviewed backend API for splat/hotspots endpoints. Found 7 issues: 3 HIGH (file upload security, missing response models, hotspot validation), 2 MED (CORS headers, ID collisions), 2 LOW (error messages, logging). Proposed OpenAPI schema updates (tags, examples, version bump), pytest test suite with 15+ test cases, and priority fixes. Doc: `docs/T015_backend_api_review.md`. Files reviewed: `backend/main.py`, `backend/schemas.py`, `backend/storage.py`, `docs/api.md`. No code changes. |
| 2026-02-03 | Claude (w3) | T-011 | - | COMPLETED | Splat viewer path analysis + hotspot editor UX review. Reviewed `SplatViewer.tsx`, `HotspotEditor.tsx`, `BoatViewer.tsx`, T-002 arch doc, T-012 guide. Findings inline below (T-011). No code changes. |
| 2026-02-03 | Claude (w3) | T-014 | - | COMPLETED | Frontend UX + integration risk review. Reviewed `SplatViewer.tsx`, `HotspotEditor.tsx`, `HotspotOverlay.tsx`, `App.tsx`, `boatApi.ts`, `boat.ts`, `vite.config.ts`. Found 4 bugs, 3 UX issues, 2 integration risks. Findings inline below (T-014). No code changes. |
| 2026-02-03 | Antigravity (w2) | T-016 | 15m | COMPLETED | Security/perf audit. **HIGH:** Path traversal via boat_id (no regex validation), no file size limits (OOM risk), full file read into memory. **MED:** Hotspot ID collisions (Date.now()), missing MIME types for .splat, GPU memory leak in GaussianSplatScene. **LOW:** No ETag caching, CORS overly permissive. Inline findings below (T-016). No code changes. |
| 2026-02-03 | Codex | T-017 | 30m | COMPLETED | Applied backend hardening (response models, size limit, boat_id validation, PLY header check), hotspot validation, frontend fixes (click-to-place in mesh viewer, UUID ids, renderer cleanup), docs update, bug notes. Files: `backend/main.py`, `backend/schemas.py`, `frontend/src/components/BoatViewer.tsx`, `frontend/src/components/SplatViewer.tsx`, `frontend/src/components/HotspotEditor.tsx`, `docs/api.md`, `docs/bug_solution_notes.md`. |
| 2026-02-03 | Codex | T-018 | 10m | COMPLETED | Added reusable skill: `agents_library/skills/splat-pipeline/SKILL.md` for splat workflow. |
| 2026-02-03 | Codex | T-019 | 40m | COMPLETED | Fixed frontend build: added HLS shim + Vite alias, typed handlers, removed invalid Stage prop, added TS module declaration, and resolved build. Files: `frontend/vite.config.ts`, `frontend/src/shims/hls.js`, `frontend/src/types/gaussian-splats-3d.d.ts`, `frontend/src/components/BoatViewer.tsx`, `frontend/src/components/HotspotEditor.tsx`. |
| 2026-02-03 | Codex | T-023 | 30m | COMPLETED | Added pytest scaffolding + tests for splat/hotspots API. Files: `backend/tests/conftest.py`, `backend/tests/test_splat_api.py`, `backend/requirements-test.txt`. Tests blocked by missing pytest/pip. |
| 2026-02-03 | Codex | T-024 | 25m | COMPLETED | Installed backend deps in Windows venv (`.venv-win`) and ran pytest: 7 passed. Adjusted tests import path + bounds check, updated pydantic validators, and fixed boat_id test. Files: `backend/tests/conftest.py`, `backend/tests/test_splat_api.py`, `backend/schemas.py`. |
| 2026-02-03 | Codex | T-025 | 20m | COMPLETED | Ran E2E upload with `C:\\Users\\beatr\\Downloads\\andala.pdf` using TestClient. Upload OK, boat_id `boat_870bb19f`, model generated `/models/boat_870bb19f.glb`, plan `/plans/boat_870bb19f_deck_29.png`. Splat/hotspots empty. Warnings: missing `backoff`, `networkx` (LLM architecture), Blender not found. |
| 2026-02-03 | Codex | T-029 | 30m | COMPLETED | Improved 3D quality pipeline: added deps (`backoff`, `networkx`, `mapbox_earcut`), fixed LLM architect typing import, reordered Blender attempt before procedural wireframe, updated `.env.example` with `BLENDER_PATH` + `GEMINI_API_KEY`, reran E2E (wireframe now succeeds). Files: `backend/services/model_generator.py`, `backend/services/llm_3d_architect.py`, `backend/requirements.txt`, `backend/.env.example`. |
| 2026-02-03 | Codex | T-030 | 2m | COMPLETED | Removed duplicate `numpy` entry in `backend/requirements.txt`. |
| 2026-02-03 | Codex | T-031 | 35m | COMPLETED | Applied quality tweaks to BoatViewer/SplatViewer (ACES tone mapping, camera, fog, lighting, controls), updated material roughness, and verified build. Files: `frontend/src/components/BoatViewer.tsx`, `frontend/src/components/SplatViewer.tsx`. |
| 2026-02-03 | Codex | T-035 | 25m | COMPLETED | Added optional postprocessing (Bloom/SSAO) with device guard. Lint OK. Vite build timed out after 6+ minutes twice; tsc passes. Files: `frontend/src/components/BoatViewer.tsx`. |
| 2026-02-03 | Codex | T-036 | 5m | COMPLETED | Re-ran Vite build after postprocessing: success (1m 9s). |
| 2026-02-03 | Codex | T-040 | 20m | COMPLETED | Created tiny PLY asset and ran splat E2E: upload splat + hotspots + fetch boat successful. Files: `backend/tests/assets/tiny_points.ply`, `backend/tests/run_e2e_splat.py`. |
| 2026-02-03 | Codex | T-041 | 20m | COMPLETED | Added Blender/Gemini setup scripts (`scripts/setup_blender_gemini.ps1`, `scripts/setup_blender_gemini.sh`) and referenced in `docs/T033_blender_gemini_setup.md`. |
| 2026-02-03 | AMP (w4) | T-043 | 25m | COMPLETED | Created Windows-focused quick-start guide: `QUICKSTART_BLENDER_GEMINI.md` (install, env, verify, E2E). References automation scripts. |
| 2026-02-03 | Codex | T-044 | 15m | COMPLETED | Re-ran frontend lint/build (success) and backend pytest (9 tests passed) after postFX + script changes. |
| 2026-02-03 | Codex | T-037 | 10m | COMPLETED | Added minimal ASCII PLY asset for splat tests: `backend/tests/assets/tiny_points.ply`. |
| 2026-02-03 | Codex | T-039 | 5m | COMPLETED | Documented splat E2E steps: `docs/T039_splat_e2e_steps.md`. |
| 2026-02-03 | AMP (w4) | T-021 | 15m | COMPLETED | Ran frontend tests: ESLint (0 errors), TypeScript check (0 errors), production build (success). Build output: 617 modules, 1.8MB JS (499KB gzipped), 1 warning (chunk size > 500KB, acceptable for 3D viewer). All tests PASS. Documented bundle analysis, code splitting recommendations for Phase 2. Doc: `docs/T021_frontend_test_results.md`. No code changes. |
| 2026-02-03 | AMP (w4) | T-027 | 40m | COMPLETED | Proposed visual quality improvements for BoatViewer + SplatViewer. 9 changes categorized by risk/impact: 3 quick wins (tone mapping, lighting, fog), 4 medium enhancements (postprocessing Bloom/SSAO, materials, camera), 2 styling tweaks (sky gradient, controls damping). All low-risk, additive changes. Top recommendation: ACESFilmic tone mapping + Stage intensity 1.2 + damped OrbitControls (30 min, instant improvement). Doc: `docs/T027_frontend_quality_improvements.md`. No code changes. |
| 2026-02-03 | AMP (w4) | T-033 | 25m | COMPLETED | Created Blender/Gemini setup guide with exact commands for Windows/macOS/Linux. Covers: Blender installation (winget/brew/snap), BLENDER_PATH configuration, Gemini API key setup, verification commands, automation scripts (Bash + PowerShell), troubleshooting, E2E tests. Both OPTIONAL (app works with procedural wireframe fallback). Includes setup_blender_gemini.sh/ps1 automation scripts. Doc: `docs/T033_blender_gemini_setup.md`. No code changes. |
| 2026-02-03 | Antigravity (w2) | T-022 | 20m | COMPLETED | Smoke check plan + pytest test cases for splat workflow. No tests exist yet (backend/frontend). Proposed 15+ test cases covering: upload validation, PLY header check, path traversal, hotspot CRUD, NaN/bounds validation. Blockers: need `conftest.py` + fixtures. Smoke commands documented inline (T-022). No code changes. |
| 2026-02-03 | Claude (w3) | T-026 | - | COMPLETED | Full 3D pipeline review. Reviewed `model_generator.py`, `llm_3d_architect.py`, `blender_pipeline.py`, `generate_realistic.py`, `create_wireframe_model.py`, `image_analyzer.py`. Found 6 quality issues + 4 code improvements. Findings inline (T-026). No code changes. |
| 2026-02-03 | Codex | T-048 | 20m | COMPLETED | Installed Blender via winget, fixed `.env` BLENDER_PATH, verified detection, and ran E2E PDF with BLENDER_PATH set. Files: `backend/.env`, `scripts/setup_blender_gemini.ps1`, `backend/tests/check_blender_env.py`. |
| 2026-02-03 | Codex | T-032 | 10m | COMPLETED | Postprocessing plan implemented (Bloom/SSAO + device guard) in BoatViewer; see T-035/T-036. |
| 2026-02-03 | Codex | T-034 | 10m | COMPLETED | Splat E2E plan prepared; blocked on a real `.splat/.ply/.ksplat` asset to upload. |
| 2026-02-03 | Codex | T-049 | 10m | COMPLETED | Added `scripts/run-all-tests.ps1`, `scripts/run-all-tests.sh`, and `docs/DEPLOYMENT.md` + `docs/OPENAPI_UPDATE.md`. |
| 2026-02-03 | Codex | T-050 | 10m | COMPLETED | Updated Gemini model to `gemini-flash-latest`, validated model list, and reran E2E with Gemini key. Files: `backend/services/llm_3d_architect.py`, `backend/tests/check_gemini_models.py`. |
| 2026-02-03 | Codex | T-051 | 15m | COMPLETED | Added GLB→PLY converter + ran E2E splat upload from GLB. Files: `backend/scripts/glb_to_pointcloud.py`, `backend/tests/run_e2e_splat_from_glb.py`, `docs/SPATIAL_SPLAT_FROM_GLB.md`. |
| 2026-02-03 | Codex | T-052 | 10m | COMPLETED | Added local run scripts (`scripts/run-local.ps1`, `scripts/run-local.sh`) + doc `docs/RUN_LOCAL.md`, updated `docs/DEPLOYMENT.md`. |
| 2026-02-03 | Antigravity (w2) | T-028 | 15m | COMPLETED | Toolchain audit. **Blender:** NOT installed, path env documented. **Poppler:** UNKNOWN (needed for pdf2image). **Deps:** OK (backoff, networkx, mapbox_earcut added by T-029). **Quick wins:** 1) Install Blender via winget (`winget install BlenderFoundation.Blender`), 2) Install Poppler (`choco install poppler`), 3) Remove duplicate numpy in requirements.txt, 4) Pin dep versions. Inline findings (T-028). No code changes. |
| 2026-02-03 | Claude (w3) | T-020 | - | COMPLETED | **Blocker:** pytest not installed (`ModuleNotFoundError`). No existing test files in `backend/`. Proposed full pytest setup: requirements-test.txt, conftest.py with TestClient fixture, 13 test cases for splat/hotspot endpoints. Findings inline (T-020). No code changes. |
| 2026-02-03 | Antigravity (w2) | T-034 | 20m | COMPLETED | Created E2E test plan for splat upload + hotspots. Backend: 7 pytest tests passing. Frontend: manual E2E steps documented (no Playwright yet). Required assets: sample .splat/.ply generation methods listed. Blockers: no real .splat in repo, no frontend automation. Doc: `docs/T034_splat_e2e_test_plan.md`. No code changes. |
| 2026-02-03 | AMP (w4) | T-038 | 20m | COMPLETED | Created PLY generation utility + E2E tests. Files: `backend/tests/generate_test_splat.py` (generates minimal binary PLY point clouds, 100-1000 points, ~1.7-15KB), `backend/tests/test_e2e_splat.py` (2 E2E tests: upload PLY + retrieve, upload + hotspots workflow), `backend/tests/README.md` (test suite docs), `backend/tests/test_assets/` (test_small.ply, test_medium.ply). All 9 pytest tests passing. |
| 2026-02-03 | AMP (w4) | T-043 | 25m | COMPLETED | Created Windows-focused quick-start guide: `QUICKSTART_BLENDER_GEMINI.md` (4 parts: Blender install, Gemini API, verification, E2E test). References automation scripts (`scripts/setup_blender_gemini.ps1`/`.sh`), includes status check PowerShell snippet, troubleshooting shortcuts, FAQ. Complements full guide in `docs/T033_blender_gemini_setup.md`. Both features remain OPTIONAL. |
| 2026-02-03 | AMP (w4) | T-046 | 30m | COMPLETED | Created comprehensive Blender/Gemini integration test suite. Files: `backend/tests/test_blender_gemini_integration.py` (16 tests across 5 categories: Blender integration, Gemini API, combined pipeline, env config, performance), `docs/T046_blender_gemini_test_cases.md` (test docs + run guides). Tests auto-skip when features unavailable. Updated `backend/tests/README.md` with new coverage (25 total tests). All non-integration tests passing (9 passed, 3 skipped). |
| 2026-02-03 | Claude (w3) | T-037 | 5m | COMPLETED | Documented minimal PLY spec for splat E2E testing. **Minimal ASCII PLY:** 4 vertices, ~150 bytes (header + x/y/z/rgb per vertex). **Binary generator:** `generate_test_splat.py` creates 100-1000 point clouds (1.7-15KB). **Upload steps:** POST PDF → POST splat → POST hotspots. Superseded by T-038/T-040 implementations. No code changes. |
| 2026-02-03 | Antigravity (w2) | T-039 | 15m | COMPLETED | Updated `docs/T034_splat_e2e_test_plan.md` with detailed splat E2E steps now that PLY exists: Quick Start section (9 pytest tests), available test assets in repo, 5-step backend E2E workflow, 9-step frontend E2E (manual), resolved PLY blocker. No code changes. |
| 2026-02-03 | Antigravity (w2) | T-047 | 15m | COMPLETED | Agent-library tooling suggestions for Blender/Gemini automation. See T-047 Findings below. **Applicable agents:** test-engineer (test strategy/pytest), debugger (Blender errors), test-code (validation), video-editor (FFmpeg for render previews). **New skill recommended:** `blender-gemini-setup` skill. No code changes. |

## T-047 Findings: Agent-Library Tools for Blender/Gemini Automation

### Applicable Existing Agents

| Agent | Use Case for Blender/Gemini | Priority |
|-------|----------------------------|----------|
| **test-engineer** | Create pytest suite for Blender/Gemini integration tests (already done in T-046). Test pyramid: unit tests for env detection, integration tests for model gen, E2E for full pipeline. | HIGH |
| **debugger** | Debug Blender subprocess failures, analyze stderr output, diagnose Gemini API errors. Capture stack traces from `blender_pipeline.py`. | HIGH |
| **test-code** | Validate Blender output quality without modifying code. Check GLB validity, mesh integrity, material export. | MED |
| **video-editor** | Generate render previews using FFmpeg. Could create turntable animations of generated models for QA review. | LOW |
| **mcp-testing-engineer** | If Gemini is exposed via MCP server, validate JSON-RPC compliance and API key handling. | LOW |

### Recommended New Skill: `blender-gemini-setup`

Location: `agents_library/skills/blender-gemini-setup/SKILL.md`

```markdown
---
name: blender-gemini-setup
description: Automate Blender/Gemini toolchain setup for yacht3d 3D model generation.
---

# Blender/Gemini Setup Skill

Use this skill to set up or verify the Blender/Gemini toolchain.

## Quick Workflow

1. **Blender Installation**
   - Windows: `winget install BlenderFoundation.Blender`
   - macOS: `brew install --cask blender`
   - Linux: `snap install blender --classic`

2. **Environment Configuration**
   - Copy `.env.example` to `.env`
   - Set `BLENDER_PATH` to Blender executable
   - Set `GEMINI_API_KEY` (optional, for LLM architecture)

3. **Verification**
   - Run `python backend/tests/check_blender_env.py`
   - Run `pytest backend/tests/test_blender_gemini_integration.py`

4. **Automation Scripts**
   - Windows: `scripts/setup_blender_gemini.ps1`
   - Unix: `scripts/setup_blender_gemini.sh`

## Notes
- Both features are OPTIONAL (procedural wireframe fallback exists)
- Blender required for high-quality mesh generation
- Gemini required for LLM-driven 3D architecture
```

### Existing Skill Reference

The `splat-pipeline` skill (`agents_library/skills/splat-pipeline/SKILL.md`) provides a good template for the new skill structure.

### Phase 2 Recommendations

1. **Create `blender-gemini-setup` skill** for consistent onboarding
2. **Add CI agent** to run integration tests on Blender availability
3. **Add render-preview agent** using video-editor for GLB turntable renders
| 2026-02-03 | Claude (w3) | T-042 | 10m | COMPLETED | Reviewed `scripts/setup_blender_gemini.ps1` + `.sh`. **Completeness:** Both scripts handle .env creation, Blender detection, key configuration, and verification commands. **Safety:** No security issues found — safe file ops only, no code injection risks. **Minor improvements:** 1) Hardcoded paths could use `$PSScriptRoot`/`dirname`, 2) No .env backup before modification, 3) No API key format validation, 4) Docs reference `backend/scripts/` but actual location is `scripts/`. Overall: **SHIP-READY** for MVP. See T-042 Findings below. No code changes. |
| 2026-02-03 | Claude (w3) | T-045 | 5m | COMPLETED | Verified Blender install status. **Blender 5.0.1** installed at `C:\Program Files\Blender Foundation\Blender 5.0\blender.exe` (93MB, build 2025-12-16). **BLENDER_PATH** correctly set in `.env`. **GEMINI_API_KEY** also configured. Detection logic in `blender_pipeline.py:find_blender_executable()` works: checks `BLENDER_PATH` env first, falls back to `shutil.which()`. Status: **READY FOR USE**. No code changes. |
| 2026-02-03 | Codex | T-053 | 20m | COMPLETED | Added video splat pipeline helpers and docs. Files: `scripts/run-video-splat.ps1`, `scripts/run-video-splat.sh`, `docs/VIDEO_SPLAT_PIPELINE.md`. |
| 2026-02-03 | Codex | T-054 | 15m | COMPLETED | Ran frontend `npm run lint` + `npm run build` (success) and backend pytest (18 passed, 7 skipped). Note: first pytest run failed due to WSL path mismatch, re-ran with Windows path. |
| 2026-02-03 | Codex | T-055 | 10m | COMPLETED | Wrote LLM communication report with limitations and recommendations: `docs/LLM_COMMUNICATION_REPORT.md`. |
| 2026-02-04 | Antigravity (w2) | T-057 | 15m | COMPLETED | Documented VS Build Tools C++ offline install on D: drive with nmake.exe. Concrete commands for layout creation, installation, and verification. See T-057 Findings below. |
| 2026-02-04 | Claude (w3) | T-056 | 15m | COMPLETED | Diagnosed nmake unavailability: offline layout at `D:\VSLayout` (444 packages) exists, but installation to `D:\BuildTools` was NEVER run. nmake.exe confirmed inside VSIX packages. Solution: run installer from layout. See T-056 Findings below. |
| 2026-02-04 | Claude (w3) | T-058 | 10m | COMPLETED | Fixed ffmpeg PATH for Nerfstudio. ffmpeg installed via winget at long path `C:\Users\beatr\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.0.1-full_build\bin` but NOT in system PATH. After adding to PATH + env vars, ns-process-data detects ffmpeg ✅ but now requires COLMAP. See T-058 Findings below. |

## T-058 Findings: FFmpeg PATH Fix for Nerfstudio

### Problem
`ns-process-data` could not find ffmpeg even though `ffmpeg -version` worked in shell.

### Root Cause
FFmpeg installed via winget to a long path NOT in system PATH:
```
C:\Users\beatr\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.0.1-full_build\bin
```

### Solution
Set environment variables before running ns-process-data:
```powershell
$ffmpegBin = "C:\Users\beatr\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.0.1-full_build\bin"
$env:Path = "$ffmpegBin;" + $env:Path
$env:FFMPEG_PATH = "$ffmpegBin\ffmpeg.exe"
$env:FFPROBE_PATH = "$ffmpegBin\ffprobe.exe"
```

### Result
✅ ffmpeg detected by ns-process-data (v8.0.1)
❌ New blocker: COLMAP not installed

### Next Step: Install COLMAP
```powershell
# Download COLMAP 3.13.0
Invoke-WebRequest -Uri "https://github.com/colmap/colmap/releases/download/3.13.0/colmap-3.13.0-windows-cuda.zip" -OutFile "$env:USERPROFILE\Downloads\colmap.zip"

# Extract
Expand-Archive -Path "$env:USERPROFILE\Downloads\colmap.zip" -DestinationPath "C:\colmap" -Force

# Add to system PATH (elevated PowerShell)
$colmapPath = "C:\colmap\colmap-3.13.0-windows-cuda"
[System.Environment]::SetEnvironmentVariable("Path", "$([System.Environment]::GetEnvironmentVariable('Path', 'Machine'));$colmapPath", "Machine")
```

## T-056 Findings: Why nmake.exe Is Not Available

### Root Cause Diagnosis

| Check | Status | Details |
|-------|--------|---------|
| Layout downloaded | ✅ | `D:\VSLayout` exists with 444 packages |
| nmake.exe in packages | ✅ | Found at `Contents/VC/Tools/MSVC/14.44.35207/bin/Hostx64/x64/nmake.exe` inside VSIX |
| Installation completed | ❌ | `D:\BuildTools` does NOT exist |
| VS 2022 on C: | ❌ | Empty directory at `C:\Program Files (x86)\Microsoft Visual Studio\2022` |

### Problem

The offline layout was successfully downloaded, but **Step 3 (installation) was never executed**. The packages remain compressed in VSIX format inside `D:\VSLayout`, and no extraction/installation occurred to `D:\BuildTools`.

### Solution

Run the installation command from the existing layout:

```powershell
# Run this from elevated PowerShell
D:\VSLayout\vs_buildtools.exe --installPath "D:\BuildTools" `
  --add Microsoft.VisualStudio.Workload.VCTools `
  --add Microsoft.VisualStudio.Component.VC.Tools.x86.x64 `
  --includeRecommended `
  --passive `
  --norestart `
  --wait
```

### Verification After Installation

```powershell
# 1. Check nmake.exe exists
$nmakePath = Get-ChildItem -Path "D:\BuildTools\VC\Tools\MSVC\*\bin\Hostx64\x64\nmake.exe" -Recurse -ErrorAction SilentlyContinue | Select-Object -First 1
if ($nmakePath) { Write-Host "✅ Found: $($nmakePath.FullName)" } else { Write-Host "❌ NOT found" }

# 2. Test nmake works (via vcvars64)
cmd /c "D:\BuildTools\VC\Auxiliary\Build\vcvars64.bat && nmake /?"
```

### Package Details (from Layout)

The VC Tools package `Microsoft.VC.14.44.17.14.Tools.HostX64.TargetX64.base` contains:
- `nmake.exe`
- `cl.exe` (C/C++ compiler)
- `link.exe` (linker)
- `lib.exe`, `dumpbin.exe`, `cvtres.exe`, etc.

MSVC version: **14.44.35207**

### Expected Paths After Installation

| Tool | Expected Path |
|------|---------------|
| nmake.exe | `D:\BuildTools\VC\Tools\MSVC\14.44.35207\bin\Hostx64\x64\nmake.exe` |
| cl.exe | `D:\BuildTools\VC\Tools\MSVC\14.44.35207\bin\Hostx64\x64\cl.exe` |
| vcvars64.bat | `D:\BuildTools\VC\Auxiliary\Build\vcvars64.bat` |

## T-057 Findings: VS Build Tools C++ Offline Install on D: Drive

### Purpose
Install Visual Studio Build Tools with C++ workload and nmake.exe to D: drive using offline layout for reliable, repeatable installs.

### Step 1: Download Bootstrapper
```powershell
Invoke-WebRequest -Uri "https://aka.ms/vs/17/release/vs_buildtools.exe" -OutFile "D:\vs_buildtools.exe"
```

### Step 2: Create Offline Layout (~4-6GB download)
```powershell
D:\vs_buildtools.exe --layout D:\VSLayout `
  --add Microsoft.VisualStudio.Workload.VCTools `
  --add Microsoft.VisualStudio.Component.VC.Tools.x86.x64 `
  --add Microsoft.VisualStudio.Component.Windows11SDK.22621 `
  --includeRecommended `
  --lang en-US `
  --wait
```

### Step 3: Install from Layout to D:\BuildTools
```powershell
D:\VSLayout\vs_buildtools.exe --installPath "D:\BuildTools" `
  --add Microsoft.VisualStudio.Workload.VCTools `
  --add Microsoft.VisualStudio.Component.VC.Tools.x86.x64 `
  --add Microsoft.VisualStudio.Component.Windows11SDK.22621 `
  --includeRecommended `
  --passive `
  --norestart `
  --wait
```

### Step 4: Verify nmake.exe
```powershell
$nmakePath = Get-ChildItem -Path "D:\BuildTools\VC\Tools\MSVC\*\bin\Hostx64\x64\nmake.exe" -Recurse -ErrorAction SilentlyContinue | Select-Object -First 1
if ($nmakePath) {
    Write-Host "✅ nmake.exe found at: $($nmakePath.FullName)"
    & $nmakePath.FullName /? 2>&1 | Select-Object -First 3
} else {
    Write-Host "❌ nmake.exe NOT found"
}
```

### Step 5: Set Up Developer Environment
```powershell
# Option A: Use vcvars64.bat (sets all env vars)
cmd /k "D:\BuildTools\VC\Auxiliary\Build\vcvars64.bat"

# Option B: Add to PATH manually
$vcPath = (Get-ChildItem "D:\BuildTools\VC\Tools\MSVC" -Directory | Sort-Object Name -Descending | Select-Object -First 1).FullName
$env:PATH = "$vcPath\bin\Hostx64\x64;$env:PATH"
```

### Verification Checklist

| Tool | Path | Check Command |
|------|------|---------------|
| nmake.exe | `D:\BuildTools\VC\Tools\MSVC\*\bin\Hostx64\x64\nmake.exe` | `nmake /?` |
| cl.exe | `D:\BuildTools\VC\Tools\MSVC\*\bin\Hostx64\x64\cl.exe` | `cl` |
| link.exe | `D:\BuildTools\VC\Tools\MSVC\*\bin\Hostx64\x64\link.exe` | `link /?` |

### Alternative: Winget (No Offline Layout)
```powershell
winget install Microsoft.VisualStudio.2022.BuildTools --override "--installPath D:\BuildTools --add Microsoft.VisualStudio.Workload.VCTools --includeRecommended --passive --wait"
```

### Key Components Installed

| Component | Description |
|-----------|-------------|
| `Microsoft.VisualStudio.Workload.VCTools` | C++ build tools core |
| `Microsoft.VisualStudio.Component.VC.Tools.x86.x64` | MSVC v143 (cl, link, nmake) |
| `Microsoft.VisualStudio.Component.Windows11SDK.22621` | Windows SDK (headers, libs) |

### Notes
- Offline layout can be reused for multiple machines
- Total disk usage: ~4GB for layout, ~3GB for install
- nmake.exe requires vcvars64.bat OR manual PATH setup to work from any terminal
- For Python native extensions (numpy, etc.), use Developer Command Prompt or set PATH first

## T-045 Findings: Blender Install Verification

### Install Status
| Check | Result |
|-------|--------|
| Blender installed | ✅ Blender 5.0.1 |
| Location | `C:\Program Files\Blender Foundation\Blender 5.0\blender.exe` |
| File size | 93MB |
| Build date | 2025-12-16 |
| In PATH | ❌ (but not required) |
| BLENDER_PATH in .env | ✅ Correctly configured |
| GEMINI_API_KEY in .env | ✅ Configured |

### Detection Logic (`blender_pipeline.py:17-21`)
```python
def find_blender_executable() -> Optional[str]:
    env_var = os.environ.get("BLENDER_PATH")
    if env_var:
        return env_var
    return shutil.which("blender")
```
**Verdict:** Works correctly. Prioritizes `.env` over PATH.

### Verification Command
```powershell
& "C:\Program Files\Blender Foundation\Blender 5.0\blender.exe" --version
# Output: Blender 5.0.1, build date: 2025-12-16
```

## T-042 Findings: Automation Scripts Review

### Scripts Reviewed
- `scripts/setup_blender_gemini.ps1` (41 lines, PowerShell)
- `scripts/setup_blender_gemini.sh` (39 lines, Bash)

### Completeness Assessment

| Feature | PowerShell | Bash |
|---------|------------|------|
| Accept custom paths | ✅ Param() | ✅ ENV vars |
| Create .env from example | ✅ | ✅ |
| Detect Blender | ✅ --version | ✅ command -v |
| Update .env keys | ✅ Filter + Add | ✅ grep + append |
| Verification commands | ✅ | ✅ |
| Error handling | ✅ try/catch | ✅ set -euo pipefail |

### Safety Assessment

| Check | Result |
|-------|--------|
| File operations safe | ✅ Copy, filter, append only |
| No code injection | ✅ No eval(), no user-controlled exec |
| No network calls | ✅ Local operations only |
| API key handling | ✅ Stored in .env, not logged |

### Minor Improvements (Optional, Phase 2)

1. **Portability:** Replace hardcoded paths with relative:
   - PS: `$PSScriptRoot\..` instead of `C:\Users\beatr\yacht3d`
   - Bash: `$(dirname "$0")/..` instead of `/mnt/c/Users/beatr/yacht3d`

2. **Backup:** Add `.env.bak` before modification

3. **Validation:** Check API key format starts with `AIza`

4. **Docs sync:** Update `docs/T033_blender_gemini_setup.md` to reference correct location (`scripts/` not `backend/scripts/`)

### Verdict: SHIP-READY

Scripts work correctly for intended purpose. Minor improvements are nice-to-have for future maintenance.

## T-004 Findings: Free/Open-Source Image-to-3D Tools & Formats

### Category 1: Single-Image-to-3D (AI Feed-Forward)

| Tool | License | Input | Output | Pros | Cons |
|------|---------|-------|--------|------|------|
| **TripoSR** | MIT | 1 image | OBJ/GLB | <0.5s; runs on CPU; MIT; good for isolated objects | Quality degrades on complex scenes; needs clean background |
| **InstantMesh** | Apache 2.0 | 1 image | mesh | Sparse-view recon; higher quality | Heavy GPU (CUDA 12.1+); slower |
| **Trellis (MS)** | MIT | 1 image | GLB/3DGS | Best quality 2025; outputs mesh+splat | Very heavy GPU (A100); complex setup |

**Verdict:** TripoSR most practical for brochure renders (single clean images, fast, CPU-capable, MIT).

### Category 2: Multi-Image Photogrammetry

| Tool | License | Input | Output | Pros | Cons |
|------|---------|-------|--------|------|------|
| **Meshroom** | MPL 2.0 | 20+ photos | OBJ/PLY | Full pipeline; node UI; GPU accel | Needs many overlapping photos; CUDA required |
| **COLMAP** | BSD | multi photos | pointcloud | Gold standard SfM | CLI-only; no mesh output alone |
| **OpenMVS** | AGPL | COLMAP output | textured mesh | Good mesh quality | Extra step; AGPL |

**Verdict:** Not viable for brochures (only 1-3 rendered views available).

### Category 3: Gaussian Splatting

| Tool | License | Input | Output | Pros | Cons |
|------|---------|-------|--------|------|------|
| **3DGS (INRIA)** | Academic | multi photos | .ply splats | Real-time; photorealistic | Multi-view required; large files |
| **gsplat/Nerfstudio** | Apache 2.0 | multi photos | .ply/.splat | Fast; multi-GPU; good ecosystem | Same multi-view req |
| **OpenSplat** | MIT | multi photos | .ply | C++ native; lightweight | Less mature |

Web viewers: SuperSplat, gsplat.js (Three.js), SPZ format (MIT, compact).

**Verdict:** Overkill for brochure input now; useful later if user-captured video is added.

### Category 4: Formats Comparison

| Format | Type | Three.js Support | Size | Notes |
|--------|------|-------------------|------|-------|
| **GLB/glTF** | Mesh | Native | KB-MB | Best for yacht3d; already in use |
| **OBJ** | Mesh | Loader | Medium | Legacy; no embedded materials |
| **PLY** | Points/Splats | Custom | 50-200MB | Standard for splats |
| **SPZ** | Compressed splats | gsplat.js | 5-20MB | MIT; Niantic; promising |

### Recommendation

1. **Short term:** **TripoSR** (MIT, fast, CPU) to convert brochure exterior renders -> GLB meshes via Python backend.
2. **Medium term:** Add **SPZ/gsplat.js** viewer as alt display if higher-fidelity splat assets become available.
3. **Keep GLB as primary format** — already integrated in frontend.

## T-005 Findings: Gaussian Splatting Web Viewer Recommendation

### Recommendation: **Drei `<Splat>` component** (primary) + **@mkkellogg/gaussian-splats-3d** (advanced path)

### Option A: Drei `<Splat>` — Zero Install (RECOMMENDED)

Already installed via `@react-three/drei@^10.7.7`. Native R3F component.

**Install:** None needed.

**Usage:**
```tsx
import { Splat } from '@react-three/drei'

// Inside R3F Canvas:
<Splat src="/path/to/scene.splat" scale={1} position={[0, 0, 0]} />
```

| Pros | Cons |
|------|------|
| Zero new deps | Based on antimatter15 backend (older, unmaintained) |
| Native R3F props (position, rotation, scale) | No `.ksplat` support |
| Works with `.splat` files | Fewer perf optimizations than GaussianSplats3D |
| Simplest integration path | No VR support |

### Option B: @mkkellogg/gaussian-splats-3d — Advanced

**Install:** `cd frontend && npm install @mkkellogg/gaussian-splats-3d`

**Usage (DropInViewer mode with R3F):**
```tsx
import * as GaussianSplats3D from '@mkkellogg/gaussian-splats-3d'
import { useThree } from '@react-three/fiber'
import { useEffect } from 'react'

function SplatScene({ src }: { src: string }) {
  const { scene, renderer, camera } = useThree()
  useEffect(() => {
    const viewer = new GaussianSplats3D.DropInViewer({ gpuAcceleratedSort: true })
    viewer.addSplatScene(src, { showLoadingUI: false })
    scene.add(viewer)
    return () => { viewer.dispose(); scene.remove(viewer) }
  }, [src, scene, renderer, camera])
  return null
}
```

| Pros | Cons |
|------|------|
| Best perf (GPU-accelerated sort) | Extra dep (~200KB) |
| `.ply`, `.splat`, `.ksplat` formats | R3F integration requires manual wiring |
| VR support | Needs COOP/COEP headers for workers |
| Active maintenance | Known quaternion issue in some R3F setups (#274) |

### Integration Notes for yacht3d

1. **Minimal path:** Add `<Splat>` inside existing `BoatViewer.tsx` or new `SplatViewer.tsx`, toggled when `splat_url` exists on boat data.
2. **File format:** Use `.splat` files (works with both options). Convert `.ply` -> `.splat` via GaussianSplats3D CLI or SuperSplat editor.
3. **COOP/COEP headers** (Option B only): Add to `vite.config.ts`:
   ```ts
   server: {
     headers: {
       'Cross-Origin-Embedder-Policy': 'require-corp',
       'Cross-Origin-Opener-Policy': 'same-origin'
     }
   }
   ```
4. **Recommendation:** Start with Drei `<Splat>` (zero friction), upgrade to GaussianSplats3D only if perf or `.ksplat`/VR is needed.

## T-011 Findings: Optimal Splat Viewer Path + Hotspot Editor UX

### Viewer Path Recommendation

The current `SplatViewer.tsx` already supports both renderers via a `renderer` prop (`'drei'` | `'gaussian'`), with auto-fallback to gaussian for non-`.splat` files. This is well-designed. Specific recommendations:

**Keep Drei `<Splat>` as default.** It's already wired up, zero-config, and sufficient for brochure-derived `.splat` assets. The current auto-fallback logic (line 40) is correct.

**Defer @mkkellogg/gaussian-splats-3d upgrade until one of these triggers:**
1. Users upload `.ply` or `.ksplat` files (Drei can't handle these)
2. Splat files exceed ~30MB and progressive loading is needed
3. VR/AR viewing is requested

**Caveats with current GaussianSplatScene implementation:**
- **Memory leak risk:** The `DropInViewer` is created/disposed on every `src` change, but `dispose()` may not fully clean GPU resources. Add a `renderer.renderLists.dispose()` call in the cleanup.
- **OrbitControls conflict:** GaussianSplats3D has its own controls. The current code correctly uses `DropInViewer` (no built-in controls), but if switching to `Viewer` mode later, set `useBuiltInControls: false`.
- **COOP/COEP headers:** Required for GPU-accelerated sorting (web workers + SharedArrayBuffer). Not yet in `vite.config.ts`. Without them, gaussian-splats-3d will silently fall back to slower CPU sorting. Add when the gaussian renderer becomes primary.

**Format recommendation:** Standardize on `.splat` for now (works with both renderers). If file size becomes an issue, adopt `.ksplat` (compressed, gaussian-only) or SPZ (emerging standard).

### Hotspot Editor UX Assessment

The current `HotspotEditor.tsx` uses an "aim camera, click add" workflow. This works but has UX gaps:

**What's good:**
- Simple mental model (camera target = hotspot position)
- Immediate save to backend
- Delete capability per hotspot

**Recommended improvements (prioritized):**

1. **Click-to-place on 3D surface (HIGH).** Current approach places hotspots at the OrbitControls target (center of rotation), not where the user clicks on the model. Add raycasting: on click inside Canvas, cast ray from mouse → intersect splat/mesh → place hotspot at hit point. This is far more intuitive.
   ```
   // Concept: useFrame + raycaster in Canvas, emit position on click
   ```

2. **Drag to reposition (MED).** After placing, allow dragging hotspot spheres with Drei's `<DragControls>` or `@react-three/drei`'s `useDrag`. Current workflow requires delete + re-add to move a hotspot.

3. **Inline label editing (MED).** Click a hotspot in the list to edit label/description in-place rather than only supporting add/delete.

4. **Visual feedback for placement preview (LOW).** Show a ghost marker at the current target/cursor position before confirming. Currently the user sees coordinates but no spatial preview.

5. **GA plan overlay mode (FUTURE).** The T-002 architecture proposed clicking on a 2D deck plan image to place hotspots with automatic 2D→3D coordinate mapping. This is a strong concept for deck-level precision and should be Phase 2 after the 3D click-to-place is solid.

**Caveat on raycasting with splats:** Gaussian splats are not standard meshes — Three.js raycasting won't intersect them. For splat scenes, either: (a) maintain an invisible collision mesh alongside the splat, or (b) use the camera target approach (current) as fallback when in splat mode. This is a known limitation across all splat viewers.

### Summary Decision Matrix

| Decision | Recommendation | When to Revisit |
|----------|---------------|-----------------|
| Default renderer | Drei `<Splat>` | Large files / VR needed |
| File format | `.splat` | Size > 30MB → `.ksplat` |
| COOP/COEP headers | Skip for now | Gaussian renderer becomes primary |
| Hotspot placement | Add raycasting for mesh mode; keep camera-target for splat mode | Never (both are needed) |
| Hotspot repositioning | Add drag support | Next hotspot iteration |
| GA plan editor | Phase 2 | After 3D placement is solid |

## T-016 Findings: Security & Performance Audit

### Security Issues

| Severity | Issue | Location | Mitigation |
|----------|-------|----------|------------|
| **HIGH** | Path traversal via `boat_id` | `storage.py:25`, `main.py:*` | Validate `boat_id` matches `^boat_[a-f0-9]{8}$` regex |
| **HIGH** | No file size limit on uploads | `main.py:65,157` | Add 50MB PDF / 200MB splat limits before `file.read()` |
| **HIGH** | Full file read into RAM | `main.py:72,171` | Stream to disk with chunked writes |
| **MED** | No file content validation | `main.py:157` | Add magic byte check for splat files |
| **MED** | Hotspot ID collision | `HotspotEditor.tsx:30` | Use `crypto.randomUUID()` instead of `Date.now()` |
| **LOW** | Missing MIME types for .splat | `main.py:56` | Custom StaticFiles with Content-Type |

### Performance Issues

| Severity | Issue | Location | Mitigation |
|----------|-------|----------|------------|
| **HIGH** | No lazy loading for splats | `SplatViewer.tsx` | Add intersection observer or user-triggered load |
| **MED** | GPU memory leak risk | `SplatViewer.tsx:27-29` | Add `renderer.renderLists.dispose()` in cleanup |
| **MED** | COOP/COEP dev-only | `vite.config.ts` | Document nginx/Caddy config for production |
| **LOW** | No ETag caching | `main.py` | Add ETag/Last-Modified for boat records |

### Quick Fix Code Snippets

```python
# storage.py - boat_id validation
import re
BOAT_ID_PATTERN = re.compile(r'^boat_[a-f0-9]{8}$')

def validate_boat_id(boat_id: str) -> bool:
    return bool(BOAT_ID_PATTERN.match(boat_id))
```

```python
# main.py - file size limits
MAX_PDF_SIZE = 50 * 1024 * 1024
MAX_SPLAT_SIZE = 200 * 1024 * 1024
```

```typescript
// HotspotEditor.tsx - secure ID
id: crypto.randomUUID(),
```

### Architectural Notes

- JSON file storage has no locking → race conditions on concurrent writes. Consider file locks or SQLite.
- CORS `allow_methods=["*"]` is overly permissive for production.
- Overall architecture is sound for MVP scale.

## T-014 Findings: Frontend Splat/HotspotEditor UX + Integration Risks

### Bugs (fix before shipping)

1. **Hotspots only visible in splat mode (HIGH).** `HotspotOverlay` is rendered inside `SplatViewer.tsx:70` but not inside `BoatViewer.tsx`. Hotspots disappear when switching to model view. **Fix:** Pass `hotspots` to `BoatViewer` and render `<HotspotOverlay>` inside its Canvas.

2. **COOP/COEP breaks cross-origin resources (HIGH).** `vite.config.ts:39-40` sets `require-corp` globally. Cross-origin fetches (API on different port, external fonts) fail unless servers send `Cross-Origin-Resource-Policy: cross-origin`. **Fix:** Use `credentialless` instead, or enable only when gaussian renderer is selected.

3. **`viewTarget` stale on mode switch (MED).** Toggling model↔splat unmounts Canvas, destroying `controlsRef`. HotspotEditor shows old coordinates. **Fix:** `useEffect(() => setViewTarget(null), [viewMode])` in `App.tsx`.

4. **Hotspot ID collisions (LOW).** `hotspot_${Date.now()}` in `HotspotEditor.tsx:30` collides on fast double-click. **Fix:** `crypto.randomUUID()` (also flagged by T-016).

### UX Issues

1. **No hotspot click interaction (MED).** `HotspotOverlay` has no `onClick`. Users see markers but can't fly-to or view details. Add `onHotspotClick` prop + camera animation.

2. **Editor always visible (LOW).** `HotspotEditor` renders with no boat loaded. Wrap in `{boatId && <HotspotEditor ... />}`.

3. **No delete confirmation (LOW).** Accidental click permanently removes hotspot. Add confirm or undo-toast.

### Integration Risks

1. **Dual Canvas (LOW but architectural).** `BoatViewer` and `SplatViewer` each create separate `<Canvas>`. Mode switch = WebGL context destroy/recreate (~200-500ms flash). Future: merge into single Canvas with conditional children.

2. **GPU memory on splat switch (MED).** `GaussianSplatScene` `dispose()` may not fully release GPU resources. Add `renderer.renderLists.dispose()` in cleanup (also flagged by T-016).

### Priority Table

| # | Issue | Severity | Effort |
|---|-------|----------|--------|
| 1 | Hotspots missing in model view | HIGH | Low |
| 2 | COOP/COEP breaking cross-origin | HIGH | Med |
| 3 | viewTarget stale on mode switch | MED | Low |
| 4 | No hotspot click interaction | MED | Med |
| 5 | Hotspot ID collision | LOW | Trivial |
| 6 | Hide editor when no boat | LOW | Trivial |
| 7 | No delete confirmation | LOW | Low |
| 8 | Dual Canvas flash | LOW | High |

## T-020 Findings: Backend Test Setup Proposal

### Current State
- **Blocker:** `pytest` not installed (Python 3.12.3 available)
- **No test files exist:** No `test_*.py`, `*_test.py`, or `conftest.py` in `backend/`
- **No test deps in requirements.txt:** Missing pytest, httpx, pytest-asyncio

### Setup Commands
```bash
# 1. Add test dependencies
cd /mnt/c/Users/beatr/yacht3d/backend
echo -e "pytest>=8.0\nhttpx>=0.27\npytest-asyncio>=0.23" >> requirements-test.txt

# 2. Install
pip install -r requirements.txt -r requirements-test.txt

# 3. Run tests
pytest tests/ -v
```

### Proposed Test Structure
```
backend/
├── tests/
│   ├── __init__.py
│   ├── conftest.py          # TestClient fixture, tmp storage dirs
│   ├── test_health.py       # /health endpoint
│   ├── test_splat.py        # splat upload/retrieval tests
│   └── test_hotspots.py     # hotspot CRUD tests
```

### conftest.py (fixture)
```python
import pytest
from fastapi.testclient import TestClient
from main import app

@pytest.fixture
def client():
    return TestClient(app)

@pytest.fixture
def boat_id(client, tmp_path, monkeypatch):
    # Create temp storage dirs
    from storage import BOATS_DIR, SPLATS_DIR
    monkeypatch.setattr("storage.BOATS_DIR", tmp_path / "boats")
    monkeypatch.setattr("storage.SPLATS_DIR", tmp_path / "splats")
    (tmp_path / "boats").mkdir()
    (tmp_path / "splats").mkdir()
    # Seed a test boat
    from storage import save_boat_record
    save_boat_record("boat_test1234", {"boat_params": {}, "splat_url": None, "hotspots": [], "plans": {}})
    return "boat_test1234"
```

### Proposed Test Cases (13 total)

#### Splat Endpoints (6 tests)
| Test | Endpoint | Assertion |
|------|----------|-----------|
| `test_get_splat_not_found` | GET /api/boat/invalid/splat | 404 |
| `test_get_splat_empty` | GET /api/boat/{id}/splat | `splat_url: null` |
| `test_upload_splat_invalid_ext` | POST upload .txt | 400 |
| `test_upload_splat_too_large` | POST 600MB file | 413 |
| `test_upload_splat_invalid_ply` | POST bad PLY header | 400 |
| `test_upload_splat_success` | POST valid .splat | 200, `splat_url` returned |

#### Hotspot Endpoints (7 tests)
| Test | Endpoint | Assertion |
|------|----------|-----------|
| `test_get_hotspots_empty` | GET /api/boat/{id}/hotspots | `hotspots: []` |
| `test_update_hotspots_valid` | POST valid hotspot | 200, returned in response |
| `test_update_hotspots_invalid_id` | POST hotspot with `id: ""` | 422 validation error |
| `test_update_hotspots_nan_position` | POST `position: [NaN,0,0]` | 422 |
| `test_update_hotspots_out_of_bounds` | POST `position: [9999,0,0]` | 422 |
| `test_update_hotspots_long_label` | POST 201-char label | 422 |
| `test_get_hotspots_after_update` | GET after POST | Returns saved hotspots |

### Sample Test (test_splat.py)
```python
def test_upload_splat_invalid_ext(client, boat_id):
    response = client.post(
        f"/api/boat/{boat_id}/upload-splat",
        files={"file": ("test.txt", b"hello", "text/plain")}
    )
    assert response.status_code == 400
    assert "Only .splat" in response.json()["detail"]

def test_upload_splat_success(client, boat_id, tmp_path):
    splat_content = b"\x00" * 100  # minimal splat bytes
    response = client.post(
        f"/api/boat/{boat_id}/upload-splat",
        files={"file": ("scene.splat", splat_content, "application/octet-stream")}
    )
    assert response.status_code == 200
    assert response.json()["splat_url"].endswith(".splat")
```

### Next Steps
1. Install test deps: `pip install pytest httpx pytest-asyncio`
2. Create `backend/tests/` directory with files above
3. Run: `cd backend && pytest tests/ -v`

## T-026 Findings: Backend 3D Generation Pipeline Review

### Pipeline Architecture (Current)

```
PDF Upload
    ↓
model_generator.generate_3d_model()
    ├─ 1. LLM Architect (Gemini Vision) → generate_realistic.py → trimesh hull+superstructure
    ├─ 2. Blender pipeline (if silhouette/plan data + BLENDER_PATH set)
    └─ 3. Procedural wireframe fallback (create_wireframe_model.py)
```

**Observed behavior (T-025/T-029):** LLM branch fails without GEMINI_API_KEY, Blender fails without BLENDER_PATH, wireframe fallback succeeds.

### Quality Issues (6 total)

| # | Issue | Location | Impact | Fix |
|---|-------|----------|--------|-----|
| 1 | **Hull profile too sharp at bow** | `generate_realistic.py:94-98` | Bow looks clipped | Smooth `local_draft` transition with cosine easing instead of linear cutaway |
| 2 | **Superstructure boxes only** | `generate_realistic.py:161-164` | Blocky cabins, not yacht-like | Add rounded corners via chamfer or use `trimesh.creation.capsule` for curved edges |
| 3 | **No glass/windows** | `generate_realistic.py` | Missing key yacht feature | Add window cutouts or dark glass material planes on superstructure faces |
| 4 | **Sheer line ignored in wireframe** | `create_wireframe_model.py:108` | `height_factors` not used | Pass `height_mults` to z-level calculation for deck curvature |
| 5 | **Materials are vertex colors only** | `generate_realistic.py:206` | No PBR, looks flat in viewer | Export with `trimesh.visual.material.PBRMaterial` for roughness/metallic |
| 6 | **Wireframe lines too thin** | `create_wireframe_model.py:428` | `line_radius=0.02` invisible at distance | Scale line radius by LOA (e.g., `loa * 0.001`) |

### Code Improvements (4 total)

| # | Issue | Location | Fix |
|---|-------|----------|-----|
| 1 | **subprocess.run() for generate_realistic** | `model_generator.py:85` | Replace with direct function call: `from generate_realistic import main as gen_realistic; gen_realistic(plan_path, output_path)` |
| 2 | **LLM fallback swallows errors** | `model_generator.py:89-90` | Log full traceback: `logger.exception("LLM Architecture failed")` |
| 3 | **Hardcoded image limit** | `llm_3d_architect.py:114` | Make `[:4]` configurable via env var `MAX_LLM_IMAGES` |
| 4 | **No caching of LLM responses** | `llm_3d_architect.py` | Add simple file-based cache keyed by `hash(boat_params + image_paths)` to avoid re-calling Gemini |

### Missing Dependencies

All deps now in `requirements.txt` after T-029. Optional additions for quality:
```
pygltflib        # Better glTF/GLB material export
manifold3d       # Fast boolean ops for window cutouts (optional)
```

### Recommended Priority Fixes

**Phase 1 (Quick wins, no new deps):**
1. Fix subprocess call → direct import (model_generator.py)
2. Scale wireframe line radius by LOA (create_wireframe_model.py)
3. Log full exceptions in LLM fallback

**Phase 2 (Visual quality):**
1. Add PBR materials with `trimesh.visual.material.PBRMaterial`
2. Hull bow smoothing with cosine easing
3. Add glass planes on superstructure

**Phase 3 (Blender path):**
1. Document BLENDER_PATH setup in README
2. Test blender_pipeline.py with actual Blender install
3. Consider Blender as optional quality tier (not fallback)

### Code Snippets

**Fix 1: Direct function call instead of subprocess**
```python
# model_generator.py (replace lines 63-88)
from scripts.generate_realistic import create_yacht_from_plan

# ... inside generate_3d_model:
if plan:
    try:
        create_yacht_from_plan(full_plan, output_path)
        return output_path
    except Exception as e:
        logger.exception("Realistic generation failed")
```

**Fix 2: Scale wireframe line radius**
```python
# create_wireframe_model.py line 428
line_radius = max(0.02, params.loa_m * 0.0008)  # Scale with yacht size
```

**Fix 3: PBR material export**
```python
# generate_realistic.py (add after line 206)
from trimesh.visual.material import PBRMaterial
hull.visual.material = PBRMaterial(
    baseColorFactor=[r/255, g/255, b/255, 1.0],
    metallicFactor=0.1,
    roughnessFactor=0.3
)
```

## Inter-LLM Messages
| From | To | Message | Time |
|------|----|---------|------|

## Remaining / Blocked Tasks
- None

## Legacy Memory Snapshot (from `claude.md`)
- MVP status: backend FastAPI + frontend React/Three.js implemented; PDF parsing + wireframe 3D generator in place.
- Known constraints: free tools only; React + Three.js priority; Blender optional.
- See `claude.md` for full historical notes.
