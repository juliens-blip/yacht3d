# Analyse: auto-generate-3d-model-on-upload

## Contexte
Date: 2026-01-03
Demande initiale: Le modele 3D n'est pas genere automatiquement apres l'upload.
Objectif: Generer le modele 3D dans /api/upload-brochure pour que le front recoive un model_url valide via /api/boat/{boat_id}.

## Etat actuel de la codebase

### Fichiers concernes
| Fichier | Type | Role | Lignes |
| --- | --- | --- | --- |
| backend/main.py | API | Upload parse et persiste model_url = None | L1-L101 |
| backend/services/model_generator.py | Service | Genere un GLB placeholder | L1-L25 |
| backend/storage.py | Service | Persist JSON + storage dirs | L1-L36 |
| frontend/src/App.tsx | UI | Apres upload, fait GET /api/boat/{id} | L1-L64 |
| frontend/src/components/BoatViewer.tsx | UI | Affiche placeholder si model_url null | L1-L78 |

### Architecture actuelle
```
Upload PDF
  -> /api/upload-brochure
     -> parse_brochure()
     -> save record (model_url=None)
Frontend
  -> set boatId
  -> GET /api/boat/{boat_id}
  -> model_url null -> placeholder 3D
```

### Code snippets cles

#### backend/main.py (upload)
```python
record = {
    "boat_params": boat_params,
    "model_url": None,
    "plans": plans,
}
save_boat_record(boat_id, record)
return UploadResponse(boat_id=boat_id, boat_params=boat_params)
```

#### frontend/src/App.tsx (apres upload)
```tsx
useEffect(() => {
  if (!boatId) return;
  const data = await getBoat(boatId);
  setModelUrl(data.model_url);
}, [boatId]);
```

#### frontend/src/components/BoatViewer.tsx
```tsx
{fullUrl ? <Model url={fullUrl} /> : <PlaceholderBox />}
{!modelUrl && <div className="viewer-overlay">Upload...</div>}
```

## Documentation externe (Context7)
Context7 non disponible dans cette session (pas d'outils MCP exposes).

## Dependances

### Internes
- backend/main.py -> services/model_generator.generate_3d_model
- backend/main.py -> storage.save_boat_record/update_boat_record

### Externes
- fastapi: API
- pdfplumber/pypdf/pdf2image/pillow: parsing PDF

## Points d attention
- La generation 3D doit se faire avant la reponse upload pour que /api/boat retourne un model_url.
- base_model.glb peut manquer; model_generator ecrit un fichier vide si absent.
- L'endpoint /api/generate-3d-model doit rester compatible.

## Opportunites identifiees
- Mettre a jour la doc pour indiquer que l'upload genere le modele.
- Option: ajouter model_url au UploadResponse (pas requis par le frontend).

## Resume executif
- Upload enregistre un record sans model_url.
- Le frontend depend de /api/boat pour afficher le modele, donc reste en placeholder.
- Solution: generer le modele dans /api/upload-brochure et persister model_url.
