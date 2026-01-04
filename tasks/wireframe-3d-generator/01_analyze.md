# APEX /analyze - Wireframe 3D Generator

## 1. Contexte

Transformer le generateur 3D actuel (modele solide basique) en un systeme capable de produire des rendus style **wireframe/blueprint technique** professionnels.

## 2. Architecture Actuelle

### 2.1 Fichiers concernes

| Fichier | Role | Etat |
|---------|------|------|
| `backend/services/model_generator.py` | Orchestrateur generation 3D | Copie base_model ou appelle Blender |
| `backend/scripts/create_boat_model.py` | Generation mesh trimesh | Solide basique (ellipsoide + boxes) |
| `backend/schemas.py` | Schemas Pydantic | BoatParams sans visual_params |
| `frontend/src/components/BoatViewer.tsx` | Viewer Three.js | Standard materials, pas de bloom |

### 2.2 Flux actuel

```
upload_brochure()
  -> parse_brochure() -> boat_params
  -> generate_3d_model()
      -> (try) blender_pipeline (souvent echoue)
      -> (fallback) copie base_model.glb
  -> save GLB
```

### 2.3 Modele actuel (create_boat_model.py)

- Hull: icosphere etire en ellipsoide, coupe horizontale
- Deck: box plate
- Superstructure: 3 boxes empiles (cabin, bridge, flybridge)
- Bow: box pour proue
- **Style: mesh solide blanc opaque**

## 3. Problemes Identifies

### P0 - Critiques

| ID | Probleme | Impact |
|----|----------|--------|
| P0.1 | Modele solide, pas wireframe | Rendu ne correspond pas a la spec |
| P0.2 | Pas d'option de style (wireframe_glow, blueprint) | Impossible de choisir le rendu |
| P0.3 | Features non generees (pool, jacuzzi, balcony) | Yacht generique sans caracteristiques |

### P1 - Importants

| ID | Probleme | Impact |
|----|----------|--------|
| P1.1 | Pas de materials emissifs dans GLB | Pas de glow possible |
| P1.2 | Frontend sans post-processing | Effet bloom absent |
| P1.3 | Silhouette trop basique | Proportions yacht non realistes |

### P2 - Nice to have

| ID | Probleme | Impact |
|----|----------|--------|
| P2.1 | Pas de boat_visual_params etendu | Parametres visuels non stockes |
| P2.2 | Pas de labels/annotations | Zones non identifiees |
| P2.3 | Un seul niveau de detail | Pas de LOD pour performance |

## 4. Solution Proposee

### 4.1 Backend - Nouveau generateur wireframe

Creer `backend/scripts/create_wireframe_model.py`:
- Utiliser trimesh pour creer la geometrie
- Extraire les edges pour wireframe
- Exporter avec material emissif (KHR_materials_unlit)
- Supporter 3 styles: wireframe_glow, blueprint, solid_with_edges

### 4.2 Schemas etendus

Ajouter `BoatVisualParams` dans `schemas.py`:
```python
class RenderingStyle(str, Enum):
    WIREFRAME_GLOW = "wireframe_glow"
    BLUEPRINT = "blueprint"
    SOLID_WITH_EDGES = "solid_with_edges"

class BoatVisualParams(BaseModel):
    # ... deck_heights, hull config, features, rendering options
```

### 4.3 Frontend - Post-processing

Modifier `BoatViewer.tsx`:
- Ajouter @react-three/postprocessing
- Configurer EffectComposer avec Bloom
- Adapter background gradient

### 4.4 Features parametriques

Generer conditionnellement:
- `aft_pool`: rectangle arrondi sur sun deck arriere
- `bow_jacuzzi`: cercle sur sun deck avant
- `side_balcony`: plateformes laterales main deck
- `beach_club`: ouverture arriere main deck
- `hardtop`: toit sun deck avec piliers

## 5. Risques et Mitigations

| Risque | Probabilite | Mitigation |
|--------|-------------|------------|
| GLB wireframe pas supporte nativement | Moyenne | Utiliser LineSegments dans GLB ou EdgesGeometry cote frontend |
| Performance bloom sur mobile | Faible | Desactiver bloom si detecte mobile |
| Trimesh export materials limites | Moyenne | Fallback: definir material cote frontend par convention de nom |

## 6. Estimation Effort

| Phase | Complexite |
|-------|------------|
| create_wireframe_model.py | Moyenne |
| schemas.py mise a jour | Faible |
| model_generator.py integration | Faible |
| BoatViewer.tsx postprocessing | Moyenne |
| Tests | Faible |

## 7. Dependances

### Backend
- trimesh (deja installe)
- numpy (deja installe)

### Frontend (a ajouter)
- @react-three/postprocessing
- postprocessing

## 8. Criteres de Succes

- [ ] GLB genere avec geometry wireframe
- [ ] 3 styles de rendu fonctionnels
- [ ] Features visibles quand boat_params les active
- [ ] Effet glow visible dans viewer
- [ ] Silhouette yacht reconnaissable
- [ ] Performance acceptable (< 100ms generation, 60fps viewer)
