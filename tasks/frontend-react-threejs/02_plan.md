# Plan d'Implementation: Frontend React + Three.js

## Informations
**Date:** 2026-01-03
**Base sur:** 01_analysis.md
**Approche:** Setup Vite + React + TS, puis composants modulaires

---

## Objectif Final

Application React fonctionnelle permettant:
1. Upload d'une brochure PDF
2. Affichage des specs extraites (BoatParams)
3. Generation et visualisation du modele 3D (GLB)
4. Affichage des plans de ponts (GA images)

---

## Gap Analysis

| Etat Actuel | Etat Cible | Action Requise |
|-------------|------------|----------------|
| package.json minimal | Vite + React + TS | Reinit avec Vite template |
| Pas de src/ | Composants React | Creer structure |
| three.js seul | react-three-fiber | Installer @react-three/fiber + drei |
| Aucune UI | Layout complet | Creer App, Upload, Viewer, Plans |

---

## Architecture Proposee

```
frontend/
├── index.html
├── package.json
├── vite.config.ts
├── tsconfig.json
├── src/
│   ├── main.tsx              # Point d'entree React
│   ├── App.tsx               # Layout principal
│   ├── api/
│   │   └── boatApi.ts        # Fonctions fetch API
│   ├── types/
│   │   └── boat.ts           # Interfaces TypeScript
│   ├── components/
│   │   ├── UploadForm.tsx    # Upload PDF
│   │   ├── SpecsPanel.tsx    # Affichage BoatParams
│   │   ├── BoatViewer.tsx    # Canvas 3D + OrbitControls
│   │   ├── DeckPlans.tsx     # Tabs avec images GA
│   │   └── LoadingSpinner.tsx
│   └── styles/
│       └── index.css         # Styles globaux
```

---

## Checklist Technique (Step-by-Step)

### Phase 1: Setup Vite + React + TypeScript

- [ ] **1.1** - Supprimer l'ancien package.json minimal
  - Action: Backup puis supprimer `frontend/package.json` et `node_modules`

- [ ] **1.2** - Initialiser projet Vite React TS
  - Commande: `npm create vite@latest . -- --template react-ts`
  - Depuis: `frontend/`

- [ ] **1.3** - Installer dependances three.js
  - Commande: `npm install three @react-three/fiber @react-three/drei`

- [ ] **1.4** - Installer types three.js
  - Commande: `npm install -D @types/three`

- [ ] **1.5** - Verifier que le projet demarre
  - Commande: `npm run dev`
  - Validation: Page Vite par defaut s'affiche

---

### Phase 2: Types et API Client

- [ ] **2.1** - Creer `src/types/boat.ts`
  ```typescript
  export interface BoatParams {
    model_name: string;
    loa_m: number;
    beam_m: number;
    draft_m: number;
    decks: number;
    has_aft_pool: boolean;
    has_bow_jacuzzi: boolean;
    has_side_balcony: boolean;
    style: string;
  }

  export interface UploadResponse {
    boat_id: string;
    boat_params: BoatParams;
  }

  export interface BoatResponse {
    boat_params: BoatParams;
    model_url: string | null;
    plans: Record<string, string>;
  }

  export interface GenerateModelResponse {
    boat_id: string;
    model_url: string;
  }
  ```

- [ ] **2.2** - Creer `src/api/boatApi.ts`
  ```typescript
  const API_BASE = 'http://localhost:8000';

  export async function uploadBrochure(file: File): Promise<UploadResponse>
  export async function generateModel(boatId: string): Promise<GenerateModelResponse>
  export async function getBoat(boatId: string): Promise<BoatResponse>
  ```

---

### Phase 3: Composants UI

- [ ] **3.1** - Creer `src/components/UploadForm.tsx`
  - Props: `{ onUploadSuccess: (boatId: string, params: BoatParams) => void }`
  - Input file PDF avec validation
  - Bouton upload avec etat loading
  - Gestion erreurs

- [ ] **3.2** - Creer `src/components/SpecsPanel.tsx`
  - Props: `{ params: BoatParams | null }`
  - Affichage des specs en liste
  - Badges pour booleens (pool, jacuzzi, balcony)

- [ ] **3.3** - Creer `src/components/LoadingSpinner.tsx`
  - Spinner CSS simple pour etats de chargement

---

### Phase 4: Viewer 3D

- [ ] **4.1** - Creer `src/components/BoatViewer.tsx`
  ```tsx
  import { Canvas } from '@react-three/fiber'
  import { OrbitControls, useGLTF, Environment } from '@react-three/drei'
  import { Suspense } from 'react'

  interface Props {
    modelUrl: string | null;
    onGenerateClick: () => void;
    isGenerating: boolean;
  }
  ```
  - Canvas avec aspect ratio 16:9
  - OrbitControls avec damping
  - Eclairage: ambientLight + directionalLight
  - Suspense fallback pendant chargement
  - Bouton "Generer 3D" si model_url est null

- [ ] **4.2** - Creer composant interne `Model.tsx`
  ```tsx
  function Model({ url }: { url: string }) {
    const { scene } = useGLTF(url)
    return <primitive object={scene} />
  }
  ```

---

### Phase 5: Plans de Ponts

- [ ] **5.1** - Creer `src/components/DeckPlans.tsx`
  - Props: `{ plans: Record<string, string> }`
  - Tabs pour chaque pont (lower, main, upper, sun)
  - Image zoomable (CSS transform)
  - Fallback si aucun plan

---

### Phase 6: Integration App.tsx

- [ ] **6.1** - Creer le layout principal dans `App.tsx`
  ```
  +----------------------------------+
  |           HEADER                 |
  +----------------------------------+
  |  UPLOAD   |    3D VIEWER         |
  |  FORM     |                      |
  +-----------+                      |
  |  SPECS    |                      |
  |  PANEL    |                      |
  +-----------+----------------------+
  |         DECK PLANS (tabs)        |
  +----------------------------------+
  ```

- [ ] **6.2** - State management dans App.tsx
  ```tsx
  const [boatId, setBoatId] = useState<string | null>(null)
  const [boatParams, setBoatParams] = useState<BoatParams | null>(null)
  const [modelUrl, setModelUrl] = useState<string | null>(null)
  const [plans, setPlans] = useState<Record<string, string>>({})
  const [isLoading, setIsLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  ```

- [ ] **6.3** - Flux de donnees
  1. Upload PDF -> setBoatId, setBoatParams
  2. Clic "Generer 3D" -> setModelUrl
  3. Fetch boat data -> setPlans

---

### Phase 7: Styles CSS

- [ ] **7.1** - Creer `src/styles/index.css`
  - Reset CSS
  - Variables couleurs
  - Layout grid/flex
  - Responsive mobile

---

### Phase 8: Tests et Validation

- [ ] **8.1** - Tester upload PDF
  - Action: Uploader un PDF de test
  - Resultat attendu: boat_id et boat_params affiches

- [ ] **8.2** - Tester generation 3D
  - Action: Cliquer sur "Generer 3D"
  - Resultat attendu: Modele s'affiche dans le viewer

- [ ] **8.3** - Tester plans de ponts
  - Action: Cliquer sur onglets
  - Resultat attendu: Images GA s'affichent

- [ ] **8.4** - Verifier console (aucune erreur)
  - Commande: `npm run dev`
  - Check: Pas d'erreurs TypeScript ou runtime

---

## Commandes a Executer

```bash
# Phase 1: Setup
cd frontend
rm -rf node_modules package.json package-lock.json
npm create vite@latest . -- --template react-ts
npm install
npm install three @react-three/fiber @react-three/drei
npm install -D @types/three

# Dev
npm run dev

# Build
npm run build
```

---

## Risques Identifies

| Risque | Impact | Mitigation |
|--------|--------|------------|
| base_model.glb manquant | Moyen | Creer un cube placeholder |
| CORS issues | Faible | Backend deja configure |
| Performance modeles lourds | Moyen | Utiliser compression Draco |

---

## Points de Validation

- [ ] Code compile sans erreur TypeScript
- [ ] Upload PDF fonctionne
- [ ] Specs s'affichent correctement
- [ ] Modele 3D se charge et tourne
- [ ] Plans GA s'affichent avec tabs
- [ ] Etats loading visibles
- [ ] Erreurs gerees gracieusement

---

## Estimation

- **Complexite:** Moyenne
- **Fichiers a creer:** ~12 fichiers
- **Dependances:** 6 packages

---

## Pret pour Implementation

- [x] Analyse complete (01_analysis.md)
- [ ] Plan valide par l'utilisateur
- [x] Toutes les dependances identifiees
- [x] Strategie claire et sans ambiguite
