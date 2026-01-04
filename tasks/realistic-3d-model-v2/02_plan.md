# Plan d implementation: realistic-3d-model-v2

## Informations
**Date:** 2026-01-03
**Base sur:** 01_analysis.md
**Approche:** Ameliorer extraction silhouette + exploiter un plan GA top-view pour une largeur variable, puis reconstruire la coque via loft dans Blender.

## Objectif final
Apres upload, le GLB genere presente une coque courbe avec largeur variable, une proue mieux arrondie, des superstructures plus credibles et des vitrages visibles. Le rendu doit etre nettement plus proche des photos brochure.

## Gap analysis
| Etat actuel | Etat cible | Action requise |
| --- | --- | --- |
| Silhouette 2D extrudee | Coque 3D profilee | Generer un mesh par loft de sections |
| Plans GA non utilises | Plans GA -> profil largeur | Extraire outline top-view |
| Superstructures en blocs | Volumes en gradins + arrondis | Nouveau generateur Blender |
| Vitrages minimalistes | Vitrages plus lisibles | Bandeaux + hublots proceduraux |

## Architecture proposee
```
PDF -> specs + plans + images marketing
  -> CV profile (silhouette laterale)
  -> CV top-view (outline plan GA)
  -> Blender: hull loft (side + top) + deckhouse + glass
  -> GLB export + model_url
Frontend -> viewer GLB
```

## Checklist technique (step-by-step)

### Phase 1: Preparation data
- [ ] **1.1** - Deriver les chemins des images GA depuis `plans`
  - Fichier: `backend/main.py`
  - Action: stocker aussi `plan_images` (paths) dans le record
  - Validation: `plan_images` non vide si plans extraits

- [ ] **1.2** - Ajouter un module `plan_analyzer.py`
  - Fichier: `backend/services/plan_analyzer.py`
  - Action: extraction outline top-view + width_profile normalise
  - Validation: renvoie une courbe utilisable (>= 10 points)

### Phase 2: CV pipeline (silhouette + plan)
- [ ] **2.1** - Renforcer `image_analyzer.py` (profil)
  - Action: segmentation robuste (GrabCut + heuristiques)
  - Output: silhouette lissee + debug images optionnels

- [ ] **2.2** - Selectionner un plan GA "top view"
  - Action: scorer les plans par ratio et contour principal
  - Output: width_profile (x_norm, width_norm)

### Phase 3: Blender pipeline (hull loft)
- [ ] **3.1** - Etendre `blender_pipeline.py` pour passer `width_profile`
  - Payload: `{ boat_params, silhouette, width_profile }`

- [ ] **3.2** - Refaire `build_hull` dans `blender_generate.py`
  - Logique: echantillonner x -> (top/bottom) + width -> section
  - Generer mesh par loft (bmesh) + subdivision
  - Validation: coque non plate, proue effilee

### Phase 4: Superstructures + vitrages
- [ ] **4.1** - Superstructures en gradins
  - Action: volumes et offset progressifs, front arrondi
- [ ] **4.2** - Vitrages proceduraux
  - Action: bandeaux lateraux + hublots bas

### Phase 5: Integration backend
- [ ] **5.1** - Mettre a jour `model_generator.py`
  - Action: appeler `plan_analyzer` et passer width_profile
- [ ] **5.2** - Mettre a jour `main.py`
  - Action: stocker `plan_images` et les reutiliser dans /generate

### Phase 6: Viewer (optionnel)
- [ ] **6.1** - Ajuster l eclairage si necessaire
  - Fichier: `frontend/src/components/BoatViewer.tsx`

### Phase 7: Validation
- [ ] **7.1** - Upload PDF -> GLB genere automatiquement
- [ ] **7.2** - Controle visuel: coque courbe + proue ok + vitrages visibles
- [ ] **7.3** - Verifier fallback si plan/silhouette manquants

## Commandes a executer
```bash
cd backend
python -m uvicorn main:app --reload
```

## Risques identifies
| Risque | Impact | Mitigation |
| --- | --- | --- |
| Plan GA bruit et lignes internes | Outline faux | Heuristiques + fallback |
| Images marketing mauvaises | Silhouette incorrecte | Score + fallback base |
| Blender non installe | Pipeline KO | Fallback base_model |

## Points de validation
- GLB genere sans erreur
- Coque non plate et largeur variable visible
- Superstructures plus credibles
- Temps de generation acceptable

## References (Context7)
- Non disponible dans cet environnement.

## Estimation
- Complexite: haute
- Fichiers modifies: 6-9
- Fichiers crees: 1-2

## Pret pour implementation
- [x] Analyse complete (01_analysis.md)
- [x] Plan valide par l utilisateur
