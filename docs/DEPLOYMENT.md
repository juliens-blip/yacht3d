# Deployment Notes

## Backend

- Run FastAPI with Uvicorn:
  ```bash
  cd backend
  uvicorn main:app --host 0.0.0.0 --port 8000
  ```
- Static files served from:
  - `/models` → `backend/storage/models`
  - `/plans` → `backend/storage/plans`
  - `/splats` → `backend/storage/splats`

## Frontend

- Build frontend:
  ```bash
  cd frontend
  npm run build
  ```
- Serve `frontend/dist` via any static host.
- For Gaussian splat advanced renderer, ensure COOP/COEP headers:
  - `Cross-Origin-Opener-Policy: same-origin`
  - `Cross-Origin-Embedder-Policy: require-corp`

## Environment

- `backend/.env` (optional):
  - `BLENDER_PATH` → path to Blender executable
  - `GEMINI_API_KEY` → Gemini key for LLM geometry

## Test Commands

- Windows:
  ```powershell
  .\scripts\run-all-tests.ps1 -ProjectRoot C:\Users\beatr\yacht3d
  ```
- Bash:
  ```bash
  ./scripts/run-all-tests.sh /mnt/c/Users/beatr/yacht3d
  ```

## Run Local (One Click)

- Windows:
  ```powershell
  .\scripts\run-local.ps1 -ProjectRoot C:\Users\beatr\yacht3d
  ```
- Bash:
  ```bash
  ./scripts/run-local.sh /mnt/c/Users/beatr/yacht3d
  ```
