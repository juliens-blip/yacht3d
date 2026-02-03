# T-039: Splat E2E Test Steps

## Preconditions
- A boat record exists (use brochure upload to get `boat_id`).
- A splat asset exists: `.splat`, `.ply`, or `.ksplat`.

## Steps
1. Upload brochure (if needed):
   - `POST /api/upload-brochure`
   - Capture `boat_id`.
2. Upload splat:
   - `POST /api/boat/{boat_id}/upload-splat` with file.
3. Create hotspots:
   - `POST /api/boat/{boat_id}/hotspots` with a list.
4. Fetch boat:
   - `GET /api/boat/{boat_id}` → verify `splat_url` + `hotspots`.
5. Frontend:
   - Toggle to **Splat Scene** and confirm hotspot markers render.

## Notes
- `.ply` is accepted; Drei `<Splat>` requires `.splat`, so use Advanced renderer for `.ply`.
