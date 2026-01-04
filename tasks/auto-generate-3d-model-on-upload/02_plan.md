# Plan d Implementation: auto-generate-3d-model-on-upload

## Informations
Date: 2026-01-03
Base sur: 01_analysis.md
Approche: Generer le modele 3D pendant /api/upload-brochure, puis mettre a jour la doc.

## Objectif final
Apres upload, le backend genere un GLB et stocke model_url pour que le frontend affiche le modele sans action manuelle.

## Gap analysis
| Etat actuel | Etat cible | Action requise |
| --- | --- | --- |
| upload enregistre model_url = None | upload genere model_url | Appeler generate_3d_model et update record |
| doc ne mentionne pas auto-generation | doc clarifie le comportement | Mettre a jour docs |

## Architecture proposee
```
POST /api/upload-brochure
  -> parse_brochure
  -> generate_3d_model
  -> save record avec model_url
  -> return UploadResponse
```

## Checklist technique

### Phase 1: Backend
- [ ] 1.1 Mettre a jour `backend/main.py`
  - Apres parse_brochure: appeler generate_3d_model()
  - Construire model_url et persister dans le record
  - Retourner UploadResponse inchange (boat_id + boat_params)
  - Validation: model_url non-null dans /api/boat

### Phase 2: Documentation
- [ ] 2.1 Mettre a jour `docs/openapi.yaml`
  - Ajouter une note que l'upload genere un model_url
- [ ] 2.2 Mettre a jour `docs/api.md`
  - Mentionner auto-generation 3D dans la section upload

### Phase 3: Validation
- [ ] 3.1 Tester upload avec un PDF
  - GET /api/boat/{boat_id} renvoie model_url non-null

## Commandes
```bash
cd backend
python -m uvicorn main:app --reload
```

## Risques identifies
| Risque | Impact | Mitigation |
| --- | --- | --- |
| base_model.glb manquant | modele vide | Ajouter un vrai GLB dans backend/assets |

## Points de validation
- /api/upload-brochure renvoie 200 et cree model_url
- /api/boat/{boat_id} renvoie model_url non-null
- docs mises a jour

## Estimation
- Complexite: faible
- Fichiers modifies: 2-3
- Fichiers crees: 0-1 (log)

## Pret pour implementation
- [x] Analyse complete (01_analysis.md)
- [x] Plan valide par l utilisateur
