# Plan d'Implementation: Integration Frontend-Backend

## Informations
**Date:** 2026-01-03
**Base sur:** 01_analysis.md
**Approche:** Fixes incrementaux, P0 d'abord, validation a chaque etape

## Objectif Final

Integration complete permettant:
1. Upload PDF avec retour de boat_params utilises immediatement
2. URLs configurables via variables d'environnement
3. CORS configurable pour production
4. Gestion d'erreurs robuste pour le viewer 3D

## Gap Analysis

| Etat Actuel | Etat Cible | Priorite | Action Requise |
|-------------|------------|----------|----------------|
| `UploadResponse { boat_id }` (frontend) | `UploadResponse { boat_id, boat_params }` | P0 | Aligner type frontend avec backend |
| `http://localhost:8000` hardcode x3 | `import.meta.env.VITE_API_BASE` | P0 | Creer config centralisee + .env |
| CORS: `["http://localhost:5173"]` fixe | CORS via `os.environ.get()` | P1 | Env var CORS_ORIGINS |
| Suspense sans error boundary | ErrorBoundary autour Canvas | P1 | Composant ErrorBoundary |

## Fichiers Impactes

| Fichier | Modification |
|---------|--------------|
| `frontend/src/types/boat.ts` | Ajouter `boat_params` a `UploadResponse` |
| `frontend/src/api/boatApi.ts` | Remplacer hardcode par config |
| `frontend/src/components/BoatViewer.tsx` | Remplacer hardcode, ajouter ErrorBoundary |
| `frontend/src/components/DeckPlans.tsx` | Remplacer hardcode par config |
| `frontend/src/config/api.ts` | NOUVEAU - Config centralisee |
| `frontend/.env` | NOUVEAU - Variable VITE_API_BASE |
| `frontend/.env.example` | NOUVEAU - Template pour devs |
| `backend/main.py` | CORS via env var |

## Checklist Technique (Step-by-Step)

### Phase 1: Fix P0-1 - UploadResponse Type Divergence

- [ ] **1.1** - Modifier `frontend/src/types/boat.ts`

  **Avant:**
  ```typescript
  export interface UploadResponse {
    boat_id: string;
  }
  ```

  **Apres:**
  ```typescript
  export interface UploadResponse {
    boat_id: string;
    boat_params: BoatParams;
  }
  ```

**Validation P0-1:** Compiler frontend `npm run build` sans erreur TypeScript

### Phase 2: Fix P0-2 - Centraliser URLs API

- [ ] **2.1** - Creer `frontend/src/config/api.ts`
  ```typescript
  export const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000';

  export function getAssetUrl(path: string): string {
    if (!path) return '';
    if (path.startsWith('http://') || path.startsWith('https://')) {
      return path;
    }
    return `${API_BASE}${path}`;
  }
  ```

- [ ] **2.2** - Creer `frontend/.env`
  ```env
  VITE_API_BASE=http://localhost:8000
  ```

- [ ] **2.3** - Creer `frontend/.env.example`

- [ ] **2.4** - Modifier `frontend/src/api/boatApi.ts` - import depuis config

- [ ] **2.5** - Modifier `frontend/src/components/BoatViewer.tsx` - utiliser getAssetUrl

- [ ] **2.6** - Modifier `frontend/src/components/DeckPlans.tsx` - utiliser getAssetUrl

**Validation P0-2:** grep `localhost:8000` ne trouve plus rien dans src/

### Phase 3: Fix P1-3 - CORS Configurable (Backend)

- [ ] **3.1** - Modifier `backend/main.py`
  ```python
  import os
  CORS_ORIGINS = os.environ.get("CORS_ORIGINS", "http://localhost:5173").split(",")
  ```

- [ ] **3.2** - Creer `backend/.env.example`

**Validation P1-3:** Test avec env var CORS_ORIGINS

### Phase 4: Fix P1-4 - ErrorBoundary pour BoatViewer

- [ ] **4.1** - Creer `frontend/src/components/ErrorBoundary.tsx`

- [ ] **4.2** - Wrapper Canvas dans BoatViewer avec ErrorBoundary

- [ ] **4.3** - Ajouter styles .viewer-error

**Validation P1-4:** Test avec URL modele invalide

## Ordre d'Execution

```
1. P0-1: UploadResponse type (5 min)
2. P0-2: Config centralisee (15 min)
3. P1-3: CORS backend (5 min)
4. P1-4: ErrorBoundary (10 min)
```

## Points de Validation Finaux

- [ ] `npm run build` frontend sans erreur
- [ ] Aucun `localhost:8000` hardcode dans `frontend/src/`
- [ ] Backend accepte CORS_ORIGINS env var
- [ ] BoatViewer affiche fallback si modele 404
- [ ] Integration complete: upload -> specs -> 3D -> plans

## Estimation

- **Complexite:** Faible
- **Fichiers modifies:** 6
- **Fichiers crees:** 4

## Pret pour Implementation

- [x] Analyse complete (01_analysis.md)
- [ ] Plan valide par l'utilisateur
- [x] Patterns existants identifies
- [x] Ordre d'execution clair
