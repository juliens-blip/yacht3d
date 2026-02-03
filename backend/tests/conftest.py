import json
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR))

import storage
import main


@pytest.fixture(autouse=True)
def temp_storage(tmp_path, monkeypatch):
    storage_dir = tmp_path / "storage"
    uploads = storage_dir / "uploads"
    plans = storage_dir / "plans"
    models = storage_dir / "models"
    splats = storage_dir / "splats"
    boats = storage_dir / "boats"
    images = storage_dir / "images"

    monkeypatch.setattr(storage, "STORAGE_DIR", storage_dir, raising=False)
    monkeypatch.setattr(storage, "UPLOADS_DIR", uploads, raising=False)
    monkeypatch.setattr(storage, "PLANS_DIR", plans, raising=False)
    monkeypatch.setattr(storage, "MODELS_DIR", models, raising=False)
    monkeypatch.setattr(storage, "SPLATS_DIR", splats, raising=False)
    monkeypatch.setattr(storage, "BOATS_DIR", boats, raising=False)
    monkeypatch.setattr(storage, "IMAGES_DIR", images, raising=False)

    monkeypatch.setattr(main, "UPLOADS_DIR", uploads, raising=False)
    monkeypatch.setattr(main, "PLANS_DIR", plans, raising=False)
    monkeypatch.setattr(main, "MODELS_DIR", models, raising=False)
    monkeypatch.setattr(main, "SPLATS_DIR", splats, raising=False)
    monkeypatch.setattr(main, "IMAGES_DIR", images, raising=False)

    storage.ensure_storage_dirs()
    yield


@pytest.fixture()
def client():
    return TestClient(main.app)


def create_boat_record(boat_id: str, splat_url: str | None = None):
    record = {
        "boat_params": {
            "model_name": "Test",
            "loa_m": 40.0,
            "beam_m": 8.0,
            "draft_m": 2.0,
            "decks": 3,
            "has_aft_pool": False,
            "has_bow_jacuzzi": False,
            "has_side_balcony": False,
            "style": "modern_explorer",
        },
        "model_url": None,
        "splat_url": splat_url,
        "hotspots": [],
        "plans": {},
        "source_images": [],
        "plan_images": [],
    }
    storage.save_boat_record(boat_id, record)
    return record
