"""E2E test for splat upload workflow using generated PLY files."""
from pathlib import Path
from generate_test_splat import generate_minimal_ply


def test_e2e_splat_upload_ply(client):
    """End-to-end test: upload PLY file, verify storage, retrieve splat URL."""
    boat_id = "boat_e2e_ply"
    from conftest import create_boat_record
    
    create_boat_record(boat_id)
    
    # Generate minimal PLY in memory
    ply_data = generate_minimal_ply(num_points=50)
    
    # Upload PLY file
    files = {"file": ("test_yacht.ply", ply_data, "application/octet-stream")}
    response = client.post(f"/api/boat/{boat_id}/upload-splat", files=files)
    
    assert response.status_code == 200
    data = response.json()
    assert data["splat_url"] is not None
    assert data["splat_url"].endswith(".ply")
    
    # Verify file was stored
    from storage import SPLATS_DIR
    stored_file = Path(SPLATS_DIR) / f"{boat_id}.ply"
    assert stored_file.exists()
    assert stored_file.stat().st_size > 0
    
    # Verify header is intact
    with open(stored_file, 'rb') as f:
        header = f.read(100).decode('ascii', errors='ignore')
        assert header.startswith('ply\n')
        assert 'format binary_little_endian' in header
    
    # Retrieve splat info
    get_response = client.get(f"/api/boat/{boat_id}/splat")
    assert get_response.status_code == 200
    assert get_response.json()["splat_url"] == data["splat_url"]


def test_e2e_splat_with_hotspots(client):
    """E2E test: upload splat + add hotspots + retrieve both."""
    boat_id = "boat_e2e_full"
    from conftest import create_boat_record
    
    create_boat_record(boat_id)
    
    # 1. Upload splat
    ply_data = generate_minimal_ply(num_points=100)
    files = {"file": ("yacht_scene.ply", ply_data, "application/octet-stream")}
    splat_response = client.post(f"/api/boat/{boat_id}/upload-splat", files=files)
    assert splat_response.status_code == 200
    
    # 2. Add hotspots
    hotspots_payload = {
        "hotspots": [
            {"id": "bow", "position": [0.0, 0.5, 1.0], "label": "Bow Deck"},
            {"id": "stern", "position": [0.0, 0.5, -1.0], "label": "Stern Deck"},
        ]
    }
    hotspot_response = client.post(f"/api/boat/{boat_id}/hotspots", json=hotspots_payload)
    assert hotspot_response.status_code == 200
    assert len(hotspot_response.json()["hotspots"]) == 2
    
    # 3. Retrieve splat info
    get_response = client.get(f"/api/boat/{boat_id}/splat")
    assert get_response.status_code == 200
    data = get_response.json()
    assert data["splat_url"].endswith(".ply")
    
    # 4. Retrieve hotspots separately (splat endpoint doesn't include them)
    hotspots_get = client.get(f"/api/boat/{boat_id}/hotspots")
    assert hotspots_get.status_code == 200
    assert len(hotspots_get.json()["hotspots"]) == 2
