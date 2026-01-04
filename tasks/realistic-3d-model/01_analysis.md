# Analyse: realistic-3d-model

## Contexte
Date: 2026-01-03
Demande initiale: Le rendu 3D reste une maquette abstraite. Il ne tient pas compte des courbes de coque, du pont avant, des vitrages, des arrondis, des superstructures, ni des photos de brochure.
Objectif: Generer un modele 3D plus realiste a partir du PDF en fusionnant specs techniques + plans GA + images marketing (silhouette).

## Etat actuel de la codebase

### Fichiers concernes
| Fichier | Type | Role | Notes |
| --- | --- | --- | --- |
| backend/services/model_generator.py | Service | Copie un GLB de base | Placeholder |
| backend/assets/base_model.glb | Asset | Modele de base | Low detail |
| backend/main.py | API | Upload -> parse -> generate | model_url persiste |
| backend/services/brochure_parser.py | Service | Extrait specs + plans | Pas de photos |
| frontend/src/components/BoatViewer.tsx | UI | Rendu GLB | Lighting simple |

### Architecture actuelle
```
Upload PDF
  -> parse_brochure (specs + plans)
  -> generate_3d_model (copie base_model.glb)
  -> model_url stocke
Frontend
  -> GET /api/boat/{id}
  -> render GLB dans BoatViewer
```

## Sources de donnees utiles du PDF
- Texte (loa, beam, draft, decks, style)
- Plans GA (top view / decks)
- Images marketing (profil coque, proue, superstructure, vitrages)

## Gaps critiques
- Pas d extraction de silhouette depuis les photos.
- Pas de fusion entre plans GA et silhouette pour la coque.
- Superstructures en blocs, vitrages absents.
- Un seul GLB placeholder, sans textures PBR.

## Observations
- Les informations de forme reelle sont surtout dans les photos marketing.
- Les GA ne suffisent pas pour reconstruire la coque.
- Une reconstruction realiste exige une pipeline CV + Blender (ou assets realistes).

## Options realistes (cibles)
1) **Shape from silhouette** (opencv/mediapipe): extraire la courbe laterale, generer une coque simplifiee.
2) **Fusion silhouette + GA**: aligner les ponts et volumes internes a la coque.
3) **Generation superstructures**: vitre/terrasses/arrondis proceduraux.
4) **Blender pipeline**: appliquer la deformation et exporter GLB.

## Risques
- Photos variables (angles, lumiere) -> extraction de courbes fragile.
- Pipeline Blender -> dependances lourdes et temps de calcul.
- Si une seule vue est disponible, la coque reste approximee.

## Resume executif
- Le modele actuel est limite par un asset placeholder.
- Pour un rendu realiste, il faut extraire la silhouette depuis les photos et la fusionner aux GA.
- Une pipeline CV + Blender est requise pour obtenir une coque courbe, proue, superstructures et vitrages.
