# OpenAPI Update Notes

The FastAPI app exposes new endpoints for splats and hotspots. If you need an updated `docs/openapi.yaml`, regenerate via:

```bash
curl http://localhost:8000/openapi.json > docs/openapi.json
```

Then convert to YAML if desired. The authoritative schema is from FastAPI.
