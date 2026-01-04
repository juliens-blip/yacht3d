# APEX /plan - Wireframe 3D Generator Implementation

## Plan d'Implementation

### Phase 1: Backend - Nouveau generateur wireframe

#### 1.1 Creer `backend/scripts/create_wireframe_model.py`

**Fonctions a implementer:**

```python
def create_hull_wireframe(loa, beam, draft, bow_angle) -> trimesh.Trimesh
    # Hull avec profil yacht realiste
    # Points: proue pointue, maitre-bau au 1/3 arriere, poupe large

def create_deck_outline(deck_name, z_height, loa, beam, taper_factor) -> trimesh.Trimesh
    # Contour de pont (juste les edges)

def create_feature_geometry(feature_name, position, size) -> trimesh.Trimesh
    # Generateur pour: aft_pool, bow_jacuzzi, side_balcony, beach_club, hardtop

def create_superstructure_wireframe(loa, beam, deck_heights, style) -> trimesh.Trimesh
    # Superstructure multi-niveaux avec vitrage

def extract_edges(mesh) -> trimesh.path.Path3D
    # Convertir mesh solide en edges pour wireframe

def apply_wireframe_material(scene, style) -> None
    # Appliquer materials emissifs selon style

def create_wireframe_yacht(boat_visual_params) -> trimesh.Scene
    # Fonction principale assemblage
```

**Geometrie hull amelioree:**
```
# Points de controle profil lateral (normalisés 0-1)
hull_profile = [
    (0.0, 0.0),      # Proue pointe
    (0.1, 0.3),      # Proue haute
    (0.3, 0.9),      # Avant pont
    (0.5, 1.0),      # Milieu (beam max)
    (0.7, 0.95),     # Arriere pont
    (0.9, 0.85),     # Poupe haute
    (1.0, 0.7),      # Transom
]
```

#### 1.2 Mettre a jour `backend/schemas.py`

**Ajouter:**
```python
from enum import Enum

class RenderingStyle(str, Enum):
    WIREFRAME_GLOW = "wireframe_glow"
    BLUEPRINT = "blueprint"
    SOLID_WITH_EDGES = "solid_with_edges"

class DeckHeights(BaseModel):
    lower_deck: float = 0.0
    main_deck: float = 2.5
    upper_deck: float = 5.2
    sun_deck: float = 7.8

class HullConfig(BaseModel):
    type: str = "displacement"
    bow_angle_deg: float = 45.0
    stern_style: str = "transom"

class FeaturesConfig(BaseModel):
    aft_pool: bool = False
    bow_jacuzzi: bool = False
    side_balcony: bool = False
    beach_club: bool = False
    hardtop: bool = False

class RenderingConfig(BaseModel):
    style: RenderingStyle = RenderingStyle.WIREFRAME_GLOW
    primary_color: str = "#00ffff"
    line_width: float = 1.5

class BoatVisualParams(BaseModel):
    model_name: str
    loa_m: float
    beam_m: float
    draft_m: float
    freeboard_m: float = 2.5
    decks: int = 4
    deck_heights: DeckHeights = DeckHeights()
    hull: HullConfig = HullConfig()
    features: FeaturesConfig = FeaturesConfig()
    rendering: RenderingConfig = RenderingConfig()
```

#### 1.3 Modifier `backend/services/model_generator.py`

**Changements:**
```python
from scripts.create_wireframe_model import create_wireframe_yacht
from schemas import BoatVisualParams

def boat_params_to_visual_params(boat_params: Dict) -> BoatVisualParams:
    # Convertir ancien format vers nouveau avec defaults intelligents

def generate_3d_model(...) -> Path:
    # Utiliser create_wireframe_yacht au lieu de copier base_model
    visual_params = boat_params_to_visual_params(boat_params)
    scene = create_wireframe_yacht(visual_params)
    scene.export(output_path)
```

### Phase 2: Frontend - Post-processing bloom

#### 2.1 Installer dependances

```bash
cd frontend
npm install @react-three/postprocessing postprocessing
```

#### 2.2 Modifier `frontend/src/components/BoatViewer.tsx`

**Imports a ajouter:**
```typescript
import { EffectComposer, Bloom } from '@react-three/postprocessing';
```

**Modifications Canvas:**
```typescript
<Canvas
  gl={{
    antialias: true,
    toneMapping: THREE.ACESFilmicToneMapping,
    outputColorSpace: THREE.SRGBColorSpace,
  }}
>
  {/* ... existing content ... */}

  <EffectComposer>
    <Bloom
      luminanceThreshold={0.2}
      luminanceSmoothing={0.9}
      intensity={0.8}
      mipmapBlur
    />
  </EffectComposer>
</Canvas>
```

**Background gradient:**
```typescript
// Ajouter composant Background
function GradientBackground() {
  return (
    <mesh scale={100}>
      <planeGeometry />
      <shaderMaterial
        vertexShader={gradientVertexShader}
        fragmentShader={gradientFragmentShader}
        uniforms={{
          colorTop: { value: new THREE.Color('#1a2a48') },
          colorBottom: { value: new THREE.Color('#0a1628') },
        }}
      />
    </mesh>
  );
}
```

#### 2.3 Creer `frontend/src/components/BoatViewer.css` updates

```css
.boat-viewer {
  background: linear-gradient(180deg, #1a2a48 0%, #0a1628 100%);
}
```

### Phase 3: Integration et Tests

#### 3.1 Test generation backend

```python
# test_wireframe.py
from scripts.create_wireframe_model import create_wireframe_yacht
from schemas import BoatVisualParams

params = BoatVisualParams(
    model_name="TEST",
    loa_m=40.0,
    beam_m=8.5,
    draft_m=2.0,
    features=FeaturesConfig(aft_pool=True, bow_jacuzzi=True)
)
scene = create_wireframe_yacht(params)
scene.export("test_wireframe.glb")
# Verifier: fichier > 10KB, contient edges
```

#### 3.2 Test integration

```bash
# Backend
cd backend && uvicorn main:app --reload --port 8000

# Frontend
cd frontend && npm run dev

# Test
curl -X POST -F "file=@test.pdf" http://localhost:8000/api/upload-brochure
# Verifier: model_url pointe vers fichier GLB wireframe
```

---

## Ordre d'Execution

1. **[Backend]** Creer `create_wireframe_model.py` avec geometrie de base
2. **[Backend]** Ajouter schemas dans `schemas.py`
3. **[Backend]** Integrer dans `model_generator.py`
4. **[Test]** Generer un GLB et verifier dans Blender/viewer
5. **[Frontend]** Installer postprocessing
6. **[Frontend]** Ajouter Bloom a BoatViewer
7. **[Test]** Test complet upload -> viewer

---

## Fichiers a Creer/Modifier

| Fichier | Action | Priorite |
|---------|--------|----------|
| `backend/scripts/create_wireframe_model.py` | Creer | P0 |
| `backend/schemas.py` | Modifier | P0 |
| `backend/services/model_generator.py` | Modifier | P0 |
| `frontend/src/components/BoatViewer.tsx` | Modifier | P1 |
| `frontend/package.json` | Modifier (deps) | P1 |

---

## Definition of Done

- [ ] GLB genere contient wireframe visible
- [ ] Features (pool, jacuzzi) apparaissent si actives
- [ ] Effet bloom fonctionne dans viewer
- [ ] Upload PDF -> model 3D wireframe visible
- [ ] Performance OK (generation < 500ms, viewer 60fps)
