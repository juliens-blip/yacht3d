# Analyse: backend-full-api

## Contexte
Date: 2026-01-03
Demande initiale: Passer a la prochaine etape apres le squelette FastAPI minimal.
Objectif: Reintroduire le parsing PDF, la generation de modele 3D, et les endpoints complets pour un flux MVP.

## Etat actuel de la codebase

### Fichiers concernes
| Fichier | Type | Role | Lignes |
| --- | --- | --- | --- |
| backend/main.py | API | Endpoints minimaux + CORS + statiques | L1-L86 |
| backend/schemas.py | Modele | Schemas Pydantic pour les reponses compltes | L1-L38 |
| backend/storage.py | Service | Gestion stockage JSON + dossiers | L1-L36 |
| backend/services/brochure_parser.py | Service | Extraction PDF + GA | L1-L115 |
| backend/services/model_generator.py | Service | Generation modele 3D (placeholder) | L1-L24 |
| backend/requirements.txt | Config | Dependances minimales | L1-L3 |
| docs/openapi.yaml | Doc | Spec minimale (health, upload, mock) | L1-L88 |
| docs/api.md | Doc | Guide minimal (health, upload, mock) | L1-L108 |

### Architecture actuelle
```
FastAPI (backend/main.py)
  |- CORS (localhost:5173)
  |- GET /health
  |- POST /api/upload-brochure (stocke PDF, pas de parsing)
  |- GET /api/boat/{boat_id} (mock)
  |- StaticFiles: /models, /plans (backend/models, backend/plans)

Services existants mais non utilises:
  |- brochure_parser.py (pdfplumber + pypdf + pdf2image)
  |- model_generator.py (copie un GLB de base)
  |- storage.py (records JSON par boat_id)
```

### Code snippets cles

#### backend/main.py (endpoints minimaux)
```python
@app.get("/health")
def health_check() -> dict:
    return {"status": "ok"}

@app.post("/api/upload-brochure")
async def upload_brochure(file: UploadFile = File(...)) -> dict:
    ...
    return {"boat_id": boat_id}
```

#### backend/services/brochure_parser.py (parser existant non branche)
```python
def parse_brochure(pdf_path: Path, boat_id: str, plans_dir: Path) -> Tuple[Dict, Dict[str, str]]:
    full_text, page_texts = extract_text(pdf_path)
    boat_params = extract_specs(full_text)
    plans = extract_ga_images(pdf_path, boat_id, plans_dir, page_texts)
    return boat_params, plans
```

## Documentation externe

Context7 est configure dans `.mcp.json`, mais aucun outil MCP n'est expose dans cette session
(`list_mcp_resources` et `list_mcp_resource_templates` sont vides). Pour cette analyse,
je m'appuie sur les modules existants du repo et la connaissance standard des libs.

Librairies utilisees / prevues:
- fastapi, uvicorn, python-multipart
- pdfplumber, pypdf, pdf2image, pillow (necessaires pour parsing)

## Dependances

### Internes
- backend/main.py devrait appeler brochure_parser.parse_brochure
- backend/main.py devrait appeler model_generator.generate_3d_model
- backend/main.py devrait utiliser storage.py pour persister boat_id

### Externes
- pdfplumber + pypdf + pdf2image + pillow non presentes dans requirements.txt actuel

## Points d attention
- Les services "brochure_parser" et "model_generator" existent mais ne sont pas utilises.
- La doc OpenAPI est en mode minimal; elle devra etre remise a jour.
- Le stockage actuel des uploads est dans backend/uploads, alors que storage.py vise backend/storage.

## Opportunites identifiees
- Reutiliser brochure_parser.py et storage.py au lieu de re-ecrire la logique.
- Restauration progressive: activer parsing et generation 3D sans casser le flux minimal.

## Resume executif
- Le backend tourne en mode minimal et sert des mocks.
- Les services complets existent deja mais ne sont pas branches.
- Prochaine etape: reconnecter parsing + stockage + generation 3D et mettre a jour la doc.
