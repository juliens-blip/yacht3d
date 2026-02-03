import os
import re
from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from schemas import (
    BoatResponse,
    GenerateModelRequest,
    GenerateModelResponse,
    HotspotsResponse,
    HotspotsUpdate,
    SplatResponse,
    UploadResponse,
    UploadSplatResponse,
)
from services.brochure_parser import extract_marketing_images, parse_brochure
from services.model_generator import generate_3d_model
from storage import (
    IMAGES_DIR,
    MODELS_DIR,
    PLANS_DIR,
    SPLATS_DIR,
    UPLOADS_DIR,
    ensure_storage_dirs,
    load_boat_record,
    save_boat_record,
    update_boat_record,
)

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
BASE_MODEL_PATH = ASSETS_DIR / "base_model.glb"
DEFAULT_MODEL_PATH = BASE_DIR / "models" / "default_boat.glb"


def resolve_base_model_path() -> Path:
    if BASE_MODEL_PATH.exists():
        return BASE_MODEL_PATH
    if DEFAULT_MODEL_PATH.exists():
        return DEFAULT_MODEL_PATH
    return BASE_MODEL_PATH


ensure_storage_dirs()

app = FastAPI(title="Yacht Brochure API", version="0.1.0")

# CORS origins configurable via env var (comma-separated)
# Default: localhost:5173 pour dev
CORS_ORIGINS = os.environ.get("CORS_ORIGINS", "http://localhost:5173,http://localhost:5174,http://localhost:5175").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/models", StaticFiles(directory=MODELS_DIR), name="models")
app.mount("/plans", StaticFiles(directory=PLANS_DIR), name="plans")
app.mount("/splats", StaticFiles(directory=SPLATS_DIR), name="splats")


@app.get("/health")
def health_check() -> dict:
    return {"status": "ok"}


@app.post("/api/upload-brochure", response_model=UploadResponse)
async def upload_brochure(file: UploadFile = File(...)) -> UploadResponse:
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")

    boat_id = f"boat_{uuid4().hex[:8]}"
    pdf_path = UPLOADS_DIR / f"{boat_id}.pdf"
    try:
        content = await file.read()
    finally:
        await file.close()
    pdf_path.write_bytes(content)

    try:
        boat_params, plans, marketing_images = parse_brochure(
            pdf_path, boat_id, PLANS_DIR, IMAGES_DIR
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Failed to parse brochure.") from exc

    plan_images = [
        PLANS_DIR / Path(plan_url).name for plan_url in plans.values() if plan_url
    ]
    base_model_path = resolve_base_model_path()
    model_path = generate_3d_model(
        boat_params,
        boat_id,
        MODELS_DIR,
        base_model_path,
        source_images=marketing_images,
        plan_images=plan_images,
        debug_dir=IMAGES_DIR,
    )
    model_url = f"/models/{model_path.name}"

    record = {
        "boat_params": boat_params,
        "model_url": model_url,
        "splat_url": None,
        "hotspots": [],
        "plans": plans,
        "source_images": [str(path) for path in marketing_images],
        "plan_images": [str(path) for path in plan_images],
    }
    save_boat_record(boat_id, record)

    return UploadResponse(boat_id=boat_id, boat_params=boat_params)


@app.get("/api/boat/{boat_id}", response_model=BoatResponse)
def get_boat(boat_id: str) -> BoatResponse:
    try:
        record = load_boat_record(boat_id)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Boat not found.") from exc
    return BoatResponse(
        boat_params=record.get("boat_params", {}),
        model_url=record.get("model_url"),
        splat_url=record.get("splat_url"),
        hotspots=record.get("hotspots", []),
        plans=record.get("plans", {}),
    )


@app.get("/api/boat/{boat_id}/splat", response_model=SplatResponse)
def get_boat_splat(boat_id: str) -> SplatResponse:
    try:
        record = load_boat_record(boat_id)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Boat not found.") from exc
    return SplatResponse(splat_url=record.get("splat_url"))


@app.get("/api/boat/{boat_id}/hotspots", response_model=HotspotsResponse)
def get_boat_hotspots(boat_id: str) -> HotspotsResponse:
    try:
        record = load_boat_record(boat_id)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Boat not found.") from exc
    return HotspotsResponse(hotspots=record.get("hotspots", []))


@app.post("/api/boat/{boat_id}/hotspots", response_model=HotspotsResponse)
def update_boat_hotspots(boat_id: str, payload: HotspotsUpdate) -> HotspotsResponse:
    try:
        load_boat_record(boat_id)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Boat not found.") from exc
    update_boat_record(boat_id, {"hotspots": [spot.model_dump() for spot in payload.hotspots]})
    return HotspotsResponse(hotspots=payload.hotspots)


@app.post("/api/boat/{boat_id}/upload-splat", response_model=UploadSplatResponse)
async def upload_boat_splat(boat_id: str, file: UploadFile = File(...)) -> UploadSplatResponse:
    if not re.match(r"^[a-zA-Z0-9_-]+$", boat_id):
        raise HTTPException(status_code=400, detail="Invalid boat_id format.")
    if not file.filename:
        raise HTTPException(status_code=400, detail="Missing filename.")
    ext = Path(file.filename).suffix.lower()
    if ext not in {".splat", ".ply", ".ksplat"}:
        raise HTTPException(status_code=400, detail="Only .splat, .ksplat, or .ply files are supported.")

    max_size_bytes = 500 * 1024 * 1024  # 500MB
    file.file.seek(0, os.SEEK_END)
    size = file.file.tell()
    file.file.seek(0)
    if size > max_size_bytes:
        raise HTTPException(status_code=413, detail=f"File too large (max {max_size_bytes} bytes).")

    try:
        load_boat_record(boat_id)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Boat not found.") from exc

    splat_path = SPLATS_DIR / f"{boat_id}{ext}"
    try:
        content = await file.read()
    finally:
        await file.close()
    if ext == ".ply" and not (content.startswith(b"ply\n") or content.startswith(b"ply\r\n")):
        raise HTTPException(status_code=400, detail="Invalid PLY file format.")
    splat_path.write_bytes(content)

    splat_url = f"/splats/{splat_path.name}"
    update_boat_record(boat_id, {"splat_url": splat_url})
    return UploadSplatResponse(splat_url=splat_url)


@app.post("/api/generate-3d-model", response_model=GenerateModelResponse)
def generate_3d_model_endpoint(request: GenerateModelRequest) -> GenerateModelResponse:
    if request.boat_id:
        boat_id = request.boat_id
        try:
            record = load_boat_record(boat_id)
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail="Boat not found.") from exc
        boat_params = record.get("boat_params")
        if not boat_params:
            raise HTTPException(status_code=400, detail="Boat params missing.")
        source_images = [Path(path) for path in record.get("source_images", []) if path]
        plan_images = [Path(path) for path in record.get("plan_images", []) if path]
        if not plan_images:
            plan_images = [
                PLANS_DIR / Path(plan_url).name
                for plan_url in record.get("plans", {}).values()
                if plan_url
            ]
        if not source_images:
            pdf_path = UPLOADS_DIR / f"{boat_id}.pdf"
            if pdf_path.exists():
                source_images = extract_marketing_images(pdf_path, boat_id, IMAGES_DIR)
    elif request.boat_params:
        boat_id = f"boat_{uuid4().hex[:8]}"
        boat_params = request.boat_params.dict()
        save_boat_record(
            boat_id,
            {
                "boat_params": boat_params,
                "model_url": None,
                "splat_url": None,
                "hotspots": [],
                "plans": {},
                "source_images": [],
            },
        )
        source_images = []
        plan_images = []
    else:
        raise HTTPException(status_code=400, detail="boat_id or boat_params is required.")

    base_model_path = resolve_base_model_path()
    model_path = generate_3d_model(
        boat_params,
        boat_id,
        MODELS_DIR,
        base_model_path,
        source_images=source_images,
        plan_images=plan_images,
        debug_dir=IMAGES_DIR,
    )
    model_url = f"/models/{model_path.name}"
    update_boat_record(boat_id, {"model_url": model_url})

    return GenerateModelResponse(boat_id=boat_id, model_url=model_url)
