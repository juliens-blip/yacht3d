# Analyse: Frontend React + Three.js

## Contexte
**Date:** 2026-01-03
**Demande initiale:** Creer un frontend React + three.js complet pour visualiser les yachts 3D
**Objectif:** MVP fonctionnel avec upload PDF, affichage 3D, et plans de ponts

---

## Etat Actuel de la Codebase

### Backend (Deja Implemente)
| Fichier | Type | Role |
|---------|------|------|
| `backend/main.py` | FastAPI | 3 endpoints API |
| `backend/schemas.py` | Pydantic | BoatParams, Responses |
| `backend/services/brochure_parser.py` | Service | Parsing PDF + extraction GA |
| `backend/services/model_generator.py` | Service | Placeholder copie GLB |
| `backend/storage.py` | Utils | Gestion fichiers JSON |

### Frontend (Minimal)
| Fichier | Etat |
|---------|------|
| `frontend/package.json` | three.js v0.182.0 installe |
| `frontend/src/*` | INEXISTANT |
| `frontend/index.html` | INEXISTANT |

### API Endpoints Disponibles

#### POST /api/upload-brochure
```
Input: multipart/form-data avec fichier PDF
Output: {
  "boat_id": "uuid-hex",
  "boat_params": BoatParams
}
```

#### POST /api/generate-3d-model
```
Input: { "boat_id": "string" } ou { "boat_params": BoatParams }
Output: {
  "boat_id": "string",
  "model_url": "/models/boat_{id}.glb"
}
```

#### GET /api/boat/{boat_id}
```
Output: {
  "boat_params": BoatParams,
  "model_url": "/models/boat_{id}.glb" | null,
  "plans": {
    "main_deck": "/plans/{id}_main_deck.png",
    "upper_deck": "/plans/{id}_upper_deck.png",
    ...
  }
}
```

### Schema BoatParams
```typescript
interface BoatParams {
  model_name: string;    // default: "unknown_model"
  loa_m: number;         // Length Over All (meters)
  beam_m: number;        // Beam/Width (meters)
  draft_m: number;       // Draft (meters)
  decks: number;         // Number of decks
  has_aft_pool: boolean;
  has_bow_jacuzzi: boolean;
  has_side_balcony: boolean;
  style: string;         // default: "modern_explorer"
}
```

---

## Documentation Externe (Best Practices 2025)

### React Three Fiber (@react-three/fiber)
- **Canvas** : Composant racine qui cree le WebGLRenderer
- **Suspense** : Gestion du chargement asynchrone
- **On-demand rendering** : `frameloop="demand"` pour performance

### Drei (@react-three/drei)
- **useGLTF** : Hook pour charger les modeles GLB/GLTF (cache automatique)
- **OrbitControls** : Controles camera (rotation, zoom, pan) avec damping
- **Environment** : Eclairage realiste facile

### Patterns recommandes
```jsx
import { Canvas } from '@react-three/fiber'
import { OrbitControls, useGLTF } from '@react-three/drei'
import { Suspense } from 'react'

function Model({ url }) {
  const { scene } = useGLTF(url)
  return <primitive object={scene} />
}

export default function Viewer() {
  return (
    <Canvas>
      <ambientLight intensity={0.5} />
      <directionalLight position={[5, 10, 7.5]} />
      <Suspense fallback={null}>
        <Model url="/models/boat.glb" />
      </Suspense>
      <OrbitControls enableDamping />
    </Canvas>
  )
}
```

---

## Dependances Requises

### A Installer
```json
{
  "dependencies": {
    "react": "^18.x",
    "react-dom": "^18.x",
    "three": "^0.182.0",
    "@react-three/fiber": "^8.x",
    "@react-three/drei": "^9.x"
  },
  "devDependencies": {
    "typescript": "^5.x",
    "@types/react": "^18.x",
    "@types/react-dom": "^18.x",
    "vite": "^5.x",
    "@vitejs/plugin-react": "^4.x"
  }
}
```

---

## Points d'Attention

1. **CORS** : Backend configure avec `allow_origins=["*"]` - OK
2. **Static Files** : `/models` et `/plans` montes sur FastAPI
3. **Base Model** : `backend/assets/base_model.glb` doit exister (placeholder)
4. **Plans GA** : Images PNG servies depuis `/plans/`

---

## Opportunites Identifiees

1. **GLB preferee** : Utiliser .glb plutot que .gltf (33% plus leger)
2. **Suspense** : Fallback visuel pendant chargement
3. **OrbitControls** : Damping integre pour UX fluide
4. **Reuse** : useGLTF cache les modeles automatiquement

---

## Resume Executif

1. **Backend complet** : 3 endpoints fonctionnels, parsing PDF, extraction GA
2. **Frontend inexistant** : Seulement three.js installe, aucun composant React
3. **Stack cible** : Vite + React + TypeScript + react-three-fiber + drei
4. **Composants requis** : BoatViewer.tsx, DeckPlans.tsx, UploadForm.tsx, SpecsPanel.tsx
5. **Flux utilisateur** : Upload PDF -> Voir specs -> Generer 3D -> Visualiser modele + plans
