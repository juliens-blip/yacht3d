# Plan d Implementation: realistic-3d-model

## Informations
Date: 2026-01-03
Base sur: 01_analysis.md
Approche: Pipeline realiste CV + Blender (shape from silhouette + fusion GA).

## Objectif final
Apres upload, le modele 3D est visiblement plus realiste (coque courbe, proue, superstructures, vitrages), en s appuyant sur photos + plans + specs.

## Decisions a valider
1) Autoriser dependances CV (opencv/numpy, option: mediapipe) pour extraire silhouettes.
2) Autoriser Blender headless pour deformation et export GLB.
3) Optionnel: autoriser des assets GLB realistes en fallback.

## Architecture proposee
```
PDF -> extract specs + plans + images
  -> CV: silhouette extraction (side profile)
  -> Scale curve with LOA + beam
  -> Fusion GA: align decks to hull volume
  -> Blender: build hull mesh + bow curve + superstructures + glass
  -> Export GLB + store model_url
Frontend -> render GLB (lighting + shadows)
```

## Checklist technique

### Phase 1: Data extraction
- [ ] 1.1 Etendre `brochure_parser` pour extraire images marketing
  - Sauver les images (PNG) dans `backend/storage/images/`
  - Heuristique: conserver images grandes + ratio "profil"

### Phase 2: CV pipeline (shape from silhouette)
- [ ] 2.1 Ajouter `services/image_analyzer.py`
  - Detection silhouette coque (edge + contour)
  - Sortie: courbe laterale normalisee + bbox
- [ ] 2.2 Ajouter dependances CV
  - numpy, opencv-python (option: mediapipe)

### Phase 3: Fusion GA
- [ ] 3.1 Aligner les ponts (GA) sur la coque
  - Projeter les niveaux (decks) dans le volume
  - Ajuster la longueur utile selon courbe

### Phase 4: Blender pipeline (core)
- [ ] 4.1 Ajouter script Blender headless
  - Input: courbe coque + specs + decks
  - Generer hull mesh + bow curve + roundings
  - Ajouter superstructures (courbes/offset)
  - Ajouter vitrages (material glass)
  - Export GLB

### Phase 5: Backend integration
- [ ] 5.1 Modifier `services/model_generator.py`
  - Lancer image_analyzer + Blender
  - Fallback: base_model.glb si erreur

### Phase 6: Viewer realism
- [ ] 6.1 Ajuster `BoatViewer.tsx`
  - ContactShadows, env HDR, toneMapping
  - Charger textures si fournies

### Phase 7: Validation
- [ ] 7.1 Upload PDF + verif model_url
- [ ] 7.2 Verif rendu 3D (coque courbe + superstructure visible)
- [ ] 7.3 Temps de chargement acceptable

## Commandes
```bash
cd backend
python -m uvicorn main:app --reload
```

## Risques
| Risque | Impact | Mitigation |
| --- | --- | --- |
| CV fragile sur photos | Courbes mauvaises | Fallback base_model |
| Blender absent | Pipeline KO | Fallback base_model |
| GLB lourd | Chargement lent | Draco + LOD |

## Points de validation
- GLB realiste charge automatiquement
- Rendu plus proche des photos
- Pipeline reste stable sur plusieurs PDFs

## Estimation
- Complexite: haute
- Fichiers modifies: 6-10
- Fichiers crees: 3-6 (scripts + modules)

## Pret pour implementation
- [x] Analyse complete (01_analysis.md)
- [x] Plan valide par l utilisateur
