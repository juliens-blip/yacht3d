# Plan d Implementation: backend-full-api

## Informations
Date: 2026-01-03
Base sur: 01_analysis.md
Approche: Rebrancher les services existants (parser + storage + generator) dans FastAPI, puis remettre la doc a jour.

## Objectif final
API backend complete pour le flux MVP:
- Upload PDF -> parsing -> boat_params + plans
- Generation modele 3D -> model_url
- Recuperation des donnees par boat_id
- Statiques /models et /plans

## Gap analysis
| Etat actuel | Etat cible | Action requise |
| --- | --- | --- |
| Upload stocke seulement le PDF | Upload parse + cree record JSON | Rebrancher parse_brochure + storage |
| /api/boat renvoie mock | /api/boat renvoie record | Lire record JSON via storage |
| Pas de /api/generate-3d-model | Endpoint requis | Ajouter endpoint + model_generator |
| requirements.txt minimal | deps PDF manquantes | Ajouter pdfplumber, pypdf, pdf2image, pillow |
| Doc OpenAPI minimale | Doc complete | Mettre a jour docs et Postman |

## Architecture proposee
```
FastAPI (backend/main.py)
  |- POST /api/upload-brochure
     -> storage uploads + parse_brochure + record JSON
  |- POST /api/generate-3d-model
     -> model_generator + record update
  |- GET /api/boat/{boat_id}
     -> read record JSON
  |- StaticFiles: /models, /plans (backend/storage/...)
```

## Checklist technique

### Phase 1: Preparation
- [ ] 1.1 Mettre a jour `backend/requirements.txt`
  - Ajouter: pdfplumber, pypdf, pdf2image, pillow
  - Raison: parsing PDF + extraction images
- [ ] 1.2 Aligner les dossiers de stockage
  - Utiliser `backend/storage.py` (storage/uploads, storage/plans, storage/models, storage/boats)
  - Creer les dossiers si besoin via ensure_storage_dirs()

### Phase 2: Implementation core
- [ ] 2.1 Mettre a jour `backend/main.py`
  - Importer schemas, storage, brochure_parser, model_generator
  - Upload: parser PDF, construire boat_params, sauvegarder record JSON
  - /api/boat: renvoyer record JSON ou 404
  - /api/generate-3d-model: generer modele, enregistrer model_url
  - StaticFiles: monter sur storage/models et storage/plans
- [ ] 2.2 Reutiliser `backend/services/brochure_parser.py`
  - Garder regex + extraction GA
  - Ajouter gestion d erreurs simple si besoin
- [ ] 2.3 Reutiliser `backend/services/model_generator.py`
  - Garder copie GLB par defaut
  - Note: branche pour futur Blender

### Phase 3: Documentation
- [ ] 3.1 Mettre a jour `docs/openapi.yaml`
  - Reintroduire /api/generate-3d-model + schemas complets
  - Exemple de response complete
- [ ] 3.2 Mettre a jour `docs/api.md`
  - Exemple upload -> generate -> get
  - Mention dependances pdf2image + Poppler
- [ ] 3.3 Mettre a jour `docs/postman_collection.json`
  - Ajouter /api/generate-3d-model

### Phase 4: Validation manuelle
- [ ] 4.1 Lancer `python -m uvicorn main:app --reload`
- [ ] 4.2 Tester upload puis get boat avec un PDF
- [ ] 4.3 Verifier fichiers dans storage/ + URLs statiques

## Commandes
```bash
cd backend
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

## Risques identifies
| Risque | Impact | Mitigation |
| --- | --- | --- |
| Poppler manquant pour pdf2image | Extraction GA echoue | Verifier pdftoppm dans PATH |
| Dossier storage change | Liens statiques casses | Monter StaticFiles sur storage/ |

## Points de validation
- Endpoints complets repondent sans erreur
- model_url et plans pointent vers des fichiers servis
- docs alignes avec le code

## Estimation
- Complexite: moyenne
- Fichiers modifies: 4-6
- Fichiers crees: 0-1 (si assets additionnels)

## Pret pour implementation
- [x] Analyse complete (01_analysis.md)
- [x] Plan valide par l utilisateur
