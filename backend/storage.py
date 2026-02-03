import json
from pathlib import Path
from typing import Any, Dict


BASE_DIR = Path(__file__).resolve().parent
STORAGE_DIR = BASE_DIR / "storage"
UPLOADS_DIR = STORAGE_DIR / "uploads"
PLANS_DIR = STORAGE_DIR / "plans"
MODELS_DIR = STORAGE_DIR / "models"
SPLATS_DIR = STORAGE_DIR / "splats"
BOATS_DIR = STORAGE_DIR / "boats"
IMAGES_DIR = STORAGE_DIR / "images"


def ensure_storage_dirs() -> None:
    UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
    PLANS_DIR.mkdir(parents=True, exist_ok=True)
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    SPLATS_DIR.mkdir(parents=True, exist_ok=True)
    BOATS_DIR.mkdir(parents=True, exist_ok=True)
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)


def boat_record_path(boat_id: str) -> Path:
    return BOATS_DIR / f"{boat_id}.json"


def save_boat_record(boat_id: str, data: Dict[str, Any]) -> None:
    path = boat_record_path(boat_id)
    with path.open("w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2, sort_keys=True)


def load_boat_record(boat_id: str) -> Dict[str, Any]:
    path = boat_record_path(boat_id)
    if not path.exists():
        raise FileNotFoundError(f"Boat record not found: {boat_id}")
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def update_boat_record(boat_id: str, updates: Dict[str, Any]) -> Dict[str, Any]:
    record = load_boat_record(boat_id)
    record.update(updates)
    save_boat_record(boat_id, record)
    return record
