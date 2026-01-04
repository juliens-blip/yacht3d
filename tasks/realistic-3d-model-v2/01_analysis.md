# Analyse: realistic-3d-model-v2

## Contexte
**Date:** 2026-01-03
**Demande initiale:** Le rendu 3D reste trop abstrait apres upload. Il faut un modele plus proche de la realite, base sur photos marketing + plans GA, avec coque courbe, proue, superstructures et vitrages.
**Objectif:** Ameliorer la pipeline pour generer un GLB plus realiste en fusionnant silhouette laterale + plan top view, puis generer une coque 3D mieux profilee via Blender.

## Etat actuel de la codebase

### Fichiers concernes
| Fichier | Type | Role | Lignes |
| --- | --- | --- | --- |
| backend/services/brochure_parser.py | Service | Extraction specs + plans + images marketing | L24-L39, L115-L152 |
| backend/services/image_analyzer.py | Service | Extraction silhouette (profil) depuis images | L11-L137 |
| backend/services/blender_pipeline.py | Service | Execution Blender headless | L24-L63 |
| backend/scripts/blender_generate.py | Script | Generation hull/superstructures/windows | L64-L178 |
| backend/services/model_generator.py | Service | Orchestration silhouette -> Blender + fallback | L12-L49 |
| backend/main.py | API | Upload -> parse -> generate + stockage | L62-L112 |
| backend/storage.py | Storage | Repertoires storage (plans/images/models) | L7-L19 |
| frontend/src/components/BoatViewer.tsx | UI | Rendu GLB (lighting + shadows) | L40-L98 |

### Architecture actuelle
```
PDF upload
  -> parse_brochure (specs + plans + images marketing)
  -> build_silhouette_curve (1 image best-effort)
  -> Blender headless (build_hull extrude curve + cubes)
  -> GLB export + model_url
Frontend
  -> GET /api/boat/{id}
  -> Viewer charge GLB
```

### Code snippets cles

#### backend/services/image_analyzer.py
```python
def build_silhouette_curve(image_paths: Iterable[Path], points: int = 80, ...):
    selected = select_profile_image(image_paths)
    if not selected:
        return []
    return extract_silhouette_curve(selected, points=points, debug_path=debug_path)
```

#### backend/scripts/blender_generate.py
```python
def build_hull(silhouette, loa, beam, height):
    curve_data = bpy.data.curves.new("HullProfile", type="CURVE")
    ... # extrude 2D profile -> mesh
    curve_data.extrude = beam / 2.0
```

#### backend/services/model_generator.py
```python
if source_images:
    silhouette = build_silhouette_curve(source_images, ...)
    if silhouette:
        return generate_with_blender(...)
```

## Documentation externe (Context7)
Context7 MCP non disponible dans cet environnement, aucune doc chargee.

## Dependances

### Internes
- backend/main.py -> services.brochure_parser.parse_brochure
- backend/main.py -> services.model_generator.generate_3d_model
- services.model_generator -> services.image_analyzer.build_silhouette_curve
- services.model_generator -> services.blender_pipeline.generate_with_blender

### Externes
- pdfplumber, pdf2image, pypdf: extraction PDF
- opencv-python, numpy: detection contour et silhouette
- Blender (externe): generation GLB via script

## Points d attention
- Silhouette basee sur un seul visuel; selection fragile si image non profil.
- `build_hull` extrude un profil 2D: coque plate, pas de largeur variable ni proue arrondie.
- Plans GA extraits mais pas utilises pour definir le volume.
- Superstructures en cubes, vitrages en bandes simples.

## Opportunites identifiees
- Extraire la forme top-view depuis un plan GA pour obtenir une largeur variable.
- Ameliorer la segmentation (silhouette) via heuristiques + GrabCut.
- Generer la coque par loft de sections (side profile + top profile) au lieu d une extrusion plate.
- Affiner superstructures (decks en gradins) et vitrages (garde-corps + hublots).

## Resume executif
- La pipeline actuelle utilise uniquement une silhouette laterale et extrude un profil 2D.
- Les plans GA ne sont pas exploites pour la largeur de la coque.
- Le rendu reste abstrait a cause d une coque non profilee et de superstructures trop simples.
- Une approche hybride (silhouette laterale + plan top view) est necessaire pour un rendu plus realiste.
