# Memoire du projet

## Contexte general du projet
- Description generale : application web qui permet a un utilisateur d'uploader une brochure PDF de yacht (format standardise, meme chantier) puis de visualiser un modele 3D interactif dans le navigateur.
- Objectifs : MVP fonctionnel avec architecture propre et evolutive; analyser un PDF, extraire des parametres, generer ou selectionner un modele 3D simplifie, afficher le modele et des vues de plans.
- Public cible : utilisateurs internes/exploitants qui veulent une visualisation rapide a partir de brochures standardisees.
- Contraintes : outils gratuits uniquement; frontend three.js (idealement), backend Python (FastAPI ou Flask a choisir), Blender possible pour generation 3D; format de brochure unique au debut; code clair et commentable.
- Etat actuel : backend FastAPI branche sur parsing PDF + stockage + generation 3D (GET /health, POST /api/upload-brochure avec parsing, POST /api/generate-3d-model, GET /api/boat/{boat_id}, statiques /models et /plans servis depuis backend/storage).

## Contenu de la brochure
- Specifications techniques standardisees : longueur, largeur, tirant d'eau, nombre de ponts, etc.
- Rendus 3D exterieurs.
- Plans General Arrangement (GA) en fin de document : Lower deck / Main deck / Upper deck / Sun deck.

## Fonctionnalites MVP
- Analyser le PDF (texte + images).
- Extraire un ensemble de parametres structures decrivant le bateau.
- Generer ou selectionner/configurer un modele 3D parametrique simplifie.
- Afficher le modele 3D dans une page web (rotation, zoom, changement de vues).
- Afficher une vue plan 3D basee sur les GA (extrusion simplifiee possible).

## Flux attendu
- Upload du PDF.
- Parsing texte + extraction images GA.
- Extraction des parametres + construction d'un boat_params.
- Generation/selection du modele 3D (GLB/GLTF).
- Affichage du modele et des plans dans le navigateur.

## Task List
- [ ] **Realistic 3D Rework ("Cloud Phase")**
  - [x] Analysis & Method Selection (Python Spline Engine)
  - [ ] **Ultra Sync Implementation**
      - [ ] Gemini Vision V2 (Curve Extraction)
      - [ ] Engine V2 (Subdivision Lofting)
      - [ ] Frontend V2 (PBR & HDRI)
  - [ ] Frontend Maquette Shader & Layer Control

## JSON boat_params (exemple)
{
  "model_name": "DOM133",
  "loa_m": 40.5,
  "beam_m": 8.2,
  "draft_m": 2.1,
  "decks": 3,
  "has_aft_pool": true,
  "has_bow_jacuzzi": true,
  "has_side_balcony": true,
  "style": "modern_explorer"
}

## Endpoints API demandes (cibles)
- POST /api/upload-brochure
  - Input : PDF multipart/form-data.
  - Actions : sauvegarder PDF; parse_brochure(pdf_path) pour texte + GA; extraction specs via regex; construction boat_params; retour boat_id + boat_params.
- POST /api/generate-3d-model
  - Input : boat_id ou boat_params.
  - Actions : generate_3d_model(boat_params) via selection d'un modele GLTF/GLB de base ou lancement Blender headless; stocker le modele; retour URL.
- GET /api/boat/{boat_id}
  - Retour : boat_params, model_url, plans (main_deck, upper_deck, etc.).
- Serveur statique : /models/... et /plans/...

## Choix techniques imposes
- Frontend : React + three.js (prioritaire).
- Backend : Python (FastAPI ou Flask a choisir et justifier).
- Generation 3D : Blender en Python si necessaire; sinon modele GLTF de base.
- Stockage : fichiers locaux au debut; DB optionnelle (SQLite).

## Notes pour evolution
- Prevoir des points d'extension : extraction IA, generation 3D parametrique avancee, ajout d'autres formats de brochures.

## Taches verifiees
- Codex A - Squelette FastAPI minimal (endpoints health/upload/boat mock + statiques models/plans dans `backend/main.py`).
- Frontend React + Three.js (Vite React + TS, components UI + viewer 3D, API client dans `frontend/src`, deps dans `frontend/package.json`).
- Note tests manuels: upload PDF et plans de ponts restent a valider (mentionnes dans `tasks/frontend-react-threejs/03_implementation_log.md`).
- Backend full API (parser + storage + generate 3D branches sur FastAPI, docs mises a jour dans `docs/`).
- Validation backend: flow upload/generate/get OK via TestClient et test live (uvicorn port 8001), fichiers storage crees; Poppler (pdftoppm) present (voir `tasks/backend-full-api/03_implementation_log.md`).
- Auto-generation 3D apres upload: /api/upload-brochure cree model_url et /api/boat/{boat_id} le renvoie sans action manuelle.

## Taches terminees recemment

### Backend Full API (2026-01-03) ✅
**Implementation:**
- Parser integre dans `/api/upload-brochure` (ligne 70)
- Stockage JSON via `storage.py`
- Generation 3D via `model_generator.py`
- Documentation mise a jour (`docs/`)

**Validation (Claude Code - Opus):**
- ✅ Serveur uvicorn demarre OK
- ✅ Upload PDF → parsing extrait DOM133, beam 8.7m, draft 2.15m
- ✅ Get boat retourne donnees stockees + plans
- ✅ Generate 3D model → GLB cree
- ✅ URLs statiques `/plans/` et `/models/` → HTTP 200

**Note:** `loa_m` retourne 0.0 (regex a ameliorer pour format PDF)
**Log:** `tasks/backend-full-api/03_implementation_log.md`

### Integration Frontend-Backend (2026-01-03) ✅
**Objectif:** Corriger les problemes d'integration et preparer pour prod
**Workflow:** APEX (`/analyze` → `/plan` → `/implement`)

**Modifications:**
- ✅ Type `UploadResponse` aligne frontend/backend
- ✅ URLs API centralisees via `frontend/src/config/api.ts`
- ✅ Variables env: `VITE_API_BASE` (frontend), `CORS_ORIGINS` (backend)
- ✅ `ErrorBoundary` ajoute au viewer 3D
- ✅ Build frontend OK (`npm run build`)

**Fichiers crees:**
- `frontend/src/config/api.ts`
- `frontend/src/components/ErrorBoundary.tsx`
- `frontend/.env` + `.env.example`
- `backend/.env.example`

**Log:** `tasks/frontend-backend-integration/03_implementation_log.md`

### Tests d'Integration (2026-01-03) ✅
**Resultat:** 8/8 tests passes

| Test | Resultat | Temps |
|------|----------|-------|
| Health endpoint | ✅ 200 | 3ms |
| Upload PDF | ✅ 200 + boat_params | 2.8s |
| Get boat data | ✅ 200 + plans | 3ms |
| Generate 3D model | ✅ 200 + model_url | 5ms |
| CORS headers | ✅ allow-origin OK | - |
| Static files | ✅ GLB + PNG | <50ms |
| Frontend page | ✅ 200 | - |
| Error handling | ✅ 404 correct | - |

**Rapport complet:** `tasks/frontend-backend-integration/04_test_report.md`

### Fix Regex LOA (2026-01-03) ✅
**Probleme:** `loa_m` retournait 0.0
**Cause:** Format PDF = `LOA: 134' 3" (40.92m)` - valeur entre parentheses
**Solution:** Nouveau pattern regex pour extraire valeur entre parentheses
**Resultat:** `loa_m: 40.92m` (corrige)
**Log:** `tasks/fix-loa-regex/01_fix_log.md`

### Modele GLB Reel (2026-01-03) ✅
**Objectif:** Remplacer le placeholder 152 bytes par un vrai modele 3D de yacht
**Solution:** Script Python avec trimesh pour generation procedurale
**Resultat:** 16,552 bytes (coque + pont + superstructure)
**Fichiers:**
- `backend/scripts/create_boat_model.py`
- `backend/assets/base_model.glb`
**Log:** `tasks/glb-model/01_implementation_log.md`

### Realistic 3D Model v2 (2026-01-03)
**Objectif:** Ameliorer le rendu 3D en combinant silhouette laterale + plan GA top-view.
**Modifications:**
- Extraction plan GA -> width_profile (`backend/services/plan_analyzer.py`)
- Silhouette plus robuste (GrabCut) (`backend/services/image_analyzer.py`)
- Blender: coque par loft + superstructures gradins + vitrages (`backend/scripts/blender_generate.py`)
- Passage plan_images et width_profile dans la pipeline (`backend/main.py`, `backend/services/model_generator.py`, `backend/services/blender_pipeline.py`)
**Statut:** Remplace par Wireframe 3D Generator.
**Log:** `tasks/realistic-3d-model-v2/03_implementation_log.md`

### Wireframe 3D Generator (2026-01-03) ✅
**Objectif:** Nouveau systeme de rendu 3D style wireframe/blueprint technique professionnel.
**Workflow:** APEX (`/analyze` → `/plan` → `/implement`)

**Fichiers crees:**
- `3d_visual_spec.md` - Specification complete du rendu 3D
- `backend/scripts/create_wireframe_model.py` - Generateur wireframe principal
- Dependencies: `mapbox-earcut` (backend), `@react-three/postprocessing` (frontend)

**Caracteristiques:**
- Coque yacht realiste (11 points de controle, 5 niveaux Z)
- 4 ponts: lower, main, upper, sun deck
- Superstructure: cabin + bridge + windshield + flybridge + mast
- Features conditionnelles: aft_pool, bow_jacuzzi, side_balcony, beach_club, hardtop
- Rendu wireframe via cylindres fins (edges visibles dans GLB)
- 3 styles: WIREFRAME_GLOW, BLUEPRINT, SOLID_WITH_EDGES
- Couleur emissive cyan (#00ffff) avec effet bloom

**Modifications frontend:**
- `BoatViewer.tsx`: EffectComposer + Bloom post-processing
- `BoatViewer.css`: Style wireframe-style avec gradient sombre
- Auto-rotation quand pas de modele

**Taille modeles:**
- Ancien (solid): 16 KB
- Nouveau (wireframe sans features): ~500 KB
- Nouveau (wireframe toutes features): ~900 KB

**Tests:**
- 6/6 tests passes (health, model access, CORS, API, build, generation)
- Generation < 3s
- Frontend build OK (1.2MB bundle)

**Logs:**
- `tasks/wireframe-3d-generator/01_analyze.md`
- `tasks/wireframe-3d-generator/02_plan.md`
- `tasks/wireframe-3d-generator/03_implementation_log.md`
- `tasks/wireframe-3d-generator/04_test_report.md`

### LLM 3D Architect & Plan-Based Generator (2026-01-03) ✅
**Objectif:** Remplacer la logique 3D rigide par une architecture pilotée par IA (Prompt Expert -> JSON -> 3D) pour un style "blueprint" flexible.
**Workflow:** APEX (`/analyze` -> `/plan` -> `/implement`)

**Fichiers créés:**
- `backend/services/llm_3d_architect.py`: Service Gemini pour générer le `geometry_plan.json`.
- `backend/scripts/generate_from_plan.py`: Script de construction 3D purement data-driven.
- `tasks/wireframe-3d-rework/`: Documentation complète APEX.

**Architecture:**
1. **LLM Architect**: Reçoit boat_params -> Génère JSON descriptif (ratios, styles, features).
2. **3D Builder**: Construit le GLB strictement selon le plan (pas d'arbitrage).
3. **Model Generator**: Orchestre le tout avec fallback procédural si pas de clé API.

**Dépendances:** Ajout de `google-generativeai`.

**Logs:** `tasks/wireframe-3d-rework/03_implementation_log.md`

## MVP Complet - Etat Final

### Serveurs
- Backend: http://127.0.0.1:8000
- Frontend: http://localhost:5173

### Flux fonctionnel
1. Upload PDF → parsing specs (LOA, beam, draft, etc.)
2. Stockage JSON → recuperation donnees
3. Generation modele 3D → 500-900KB GLB wireframe
4. Affichage Three.js → rotation/zoom + effet bloom
5. Plans GA → images PNG extraites

### Architecture Generation 3D
```
boat_params (from PDF)
    ↓
boat_params_to_visual_params()
    ↓
create_wireframe_yacht()
    ├── create_hull_mesh()
    ├── create_deck_platform() x4
    ├── create_superstructure()
    └── create_features() (pool, jacuzzi, balcony...)
    ↓
mesh_to_wireframe_lines()
    ↓
Export GLB avec material emissif
```

## Prochaines etapes suggerees
- Validation visuelle dans navigateur
- Optimisation taille modele si necessaire
- Styles additionnels (blueprint, solid_with_edges)
- Labels/annotations sur le modele
- Animation intro (rotation progressive)
