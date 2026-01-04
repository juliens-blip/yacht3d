# Analyse: Integration Frontend-Backend

## Contexte
**Date:** 2026-01-03
**Demande initiale:** Valider le flux complet MVP: upload PDF -> affichage 3D dans le navigateur
**Objectif:** Identifier les problemes d'integration et preparer les fixes

## Fichiers Concernes

| Categorie | Fichier | Role |
|-----------|---------|------|
| Frontend API | `frontend/src/api/boatApi.ts` | Client HTTP |
| Frontend Types | `frontend/src/types/boat.ts` | Interfaces TypeScript |
| Frontend App | `frontend/src/App.tsx` | Orchestration flux |
| Frontend Upload | `frontend/src/components/UploadForm.tsx` | Formulaire upload |
| Frontend Viewer | `frontend/src/components/BoatViewer.tsx` | Viewer Three.js |
| Frontend Specs | `frontend/src/components/SpecsPanel.tsx` | Affichage specs |
| Frontend Plans | `frontend/src/components/DeckPlans.tsx` | Affichage plans |
| Frontend Config | `frontend/vite.config.ts` | Config Vite |
| Backend API | `backend/main.py` | Endpoints FastAPI |
| Backend Schemas | `backend/schemas.py` | Schemas Pydantic |

## Configuration Actuelle

### Frontend (boatApi.ts)
```typescript
const API_BASE = 'http://localhost:8000';
```

### Backend (main.py)
```python
CORS: allow_origins=["http://localhost:5173"]
Static Routes:
  - /models -> backend/storage/models/
  - /plans -> backend/storage/plans/
```

### URLs Construites
- BoatViewer: `http://localhost:8000${modelUrl}`
- DeckPlans: `http://localhost:8000${currentPlanUrl}`

## Problemes Identifies

### P0 - CRITIQUE

#### 1. UploadResponse Type Divergence
- **Frontend** `types/boat.ts`: `UploadResponse { boat_id: string }`
- **Backend** `schemas.py`: `UploadResponse { boat_id, boat_params }`
- **Impact**: Frontend ignore boat_params dans la reponse

#### 2. URLs API Hardcodees
- 3 fichiers avec `http://localhost:8000` hardcode
- Pas de variable d'environnement
- Impossible de deployer sans rebuild

### P1 - IMPORTANT

#### 3. CORS Trop Restrictif
- Backend: `allow_origins=["http://localhost:5173"]`
- Pas configurable via env var
- Bloquant pour production

#### 4. Pas de ErrorBoundary 3D
- BoatViewer utilise Suspense sans fallback erreur
- Si modele 404/corrompu -> UI bloquee

### P2 - MVP OK

#### 5. DeckPlans Tab State Reset
- activeTab pas reset quand plans change

#### 6. Code Mort
- BoatViewerLoading exporte mais jamais utilise

## Synchronisation Types

| Field | Frontend (TS) | Backend (Pydantic) | Sync |
|-------|---------------|--------------------| -----|
| model_name | string | str | OK |
| loa_m | number | float | OK |
| beam_m | number | float | OK |
| draft_m | number | float | OK |
| decks | number | int | OK |
| has_aft_pool | boolean | bool | OK |
| has_bow_jacuzzi | boolean | bool | OK |
| has_side_balcony | boolean | bool | OK |
| style | string | str | OK |

## Flux Integration

```
1. UploadForm -> POST /api/upload-brochure
2. Backend parse PDF -> save boat_params + plans
3. Return boat_id (+ boat_params ignored by frontend)
4. App.useEffect -> GET /api/boat/{boat_id}
5. Backend load JSON -> return boat_params, model_url, plans
6. BoatViewer fetch GLB from /models/...
7. DeckPlans fetch images from /plans/...
```

## Score Readiness

| Domaine | Score | Notes |
|---------|-------|-------|
| Frontend Architecture | 8/10 | Modulaire |
| Backend API | 9/10 | RESTful correct |
| Type Safety | 7/10 | 1 divergence |
| Error Handling | 6/10 | Basic |
| Production Ready | 5/10 | Hardcodes |
| **GLOBAL** | **7/10** | MVP viable avec fixes P0 |

## Resume Executif

L'integration est **fonctionnelle pour un MVP** mais necessite:
1. Fix type UploadResponse (P0)
2. Centraliser URLs via env vars (P0)
3. Config CORS via env (P1)
4. ErrorBoundary BoatViewer (P1)

Le flux upload -> parse -> display fonctionne. Les problemes identifies sont des issues de configuration/types, pas d'architecture.
