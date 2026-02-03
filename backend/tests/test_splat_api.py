from pathlib import Path

import storage


def test_get_splat_empty(client):
    boat_id = "boat_test01"
    from conftest import create_boat_record

    create_boat_record(boat_id)
    response = client.get(f"/api/boat/{boat_id}/splat")
    assert response.status_code == 200
    assert response.json()["splat_url"] is None


def test_upload_splat_success(client):
    boat_id = "boat_test02"
    from conftest import create_boat_record

    create_boat_record(boat_id)
    payload = {"file": ("scene.splat", b"splatdata", "application/octet-stream")}
    response = client.post(f"/api/boat/{boat_id}/upload-splat", files=payload)
    assert response.status_code == 200
    splat_url = response.json()["splat_url"]
    assert splat_url.endswith(".splat")
    stored = Path(storage.SPLATS_DIR) / f"{boat_id}.splat"
    assert stored.exists()


def test_upload_splat_invalid_extension(client):
    boat_id = "boat_test03"
    from conftest import create_boat_record

    create_boat_record(boat_id)
    payload = {"file": ("scene.txt", b"invalid", "text/plain")}
    response = client.post(f"/api/boat/{boat_id}/upload-splat", files=payload)
    assert response.status_code == 400


def test_upload_splat_invalid_ply_header(client):
    boat_id = "boat_test04"
    from conftest import create_boat_record

    create_boat_record(boat_id)
    payload = {"file": ("scene.ply", b"notply", "application/octet-stream")}
    response = client.post(f"/api/boat/{boat_id}/upload-splat", files=payload)
    assert response.status_code == 400


def test_upload_splat_invalid_boat_id(client):
    payload = {"file": ("scene.splat", b"splatdata", "application/octet-stream")}
    response = client.post("/api/boat/boat!bad/upload-splat", files=payload)
    assert response.status_code == 400


def test_hotspots_update_and_get(client):
    boat_id = "boat_test05"
    from conftest import create_boat_record

    create_boat_record(boat_id)
    payload = {
        "hotspots": [
            {"id": "master_suite", "position": [1.0, 1.5, -0.8], "label": "Master Suite"}
        ]
    }
    response = client.post(f"/api/boat/{boat_id}/hotspots", json=payload)
    assert response.status_code == 200
    assert response.json()["hotspots"][0]["id"] == "master_suite"

    fetch = client.get(f"/api/boat/{boat_id}/hotspots")
    assert fetch.status_code == 200
    assert len(fetch.json()["hotspots"]) == 1


def test_hotspots_validation_out_of_bounds(client):
    boat_id = "boat_test06"
    from conftest import create_boat_record

    create_boat_record(boat_id)
    payload = {
        "hotspots": [
            {"id": "bad", "position": [10000.0, 0.0, 0.0], "label": "Bad"}
        ]
    }
    response = client.post(f"/api/boat/{boat_id}/hotspots", json=payload)
    assert response.status_code == 422
