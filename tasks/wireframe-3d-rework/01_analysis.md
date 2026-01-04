# Analyse: Rework 3D Generation Model (Wireframe/Blueprint)

## 📋 Contexte
**Date:** 2026-01-03
**Demande initiale:** Refondre le système de génération 3D pour obtenir un rendu "wireframe/blueprint" technique de haute qualité, piloté par un JSON structuré généré par LLM, car la solution actuelle est jugée "horrible" (trop primitive).
**Objectif:** Implémenter le pipeline : `boat_params` + `PDF content` → **LLM (Prompt Expert)** → `geometry_plan.json` → **Script 3D** → `GLB`.

## 🔍 État Actuel de la Codebase

### Fichiers Concernés
| Fichier | Type | Rôle |
|---------|------|------|
| `backend/scripts/create_wireframe_model.py` | Script Python | Génération procédurale rigide (hardcoded shapes) avec trimesh. Source du rendu actuel. |
| `backend/services/model_generator.py` | Service Python | Orchestre la génération. Appelle directement le script procédural sans étape intermédiaire d'intelligence (LLM). |
| `3d_visual_spec.md` | Documentation | Spécification visuelle existante (similaire à la demande mais implémentation rigide). |

### Architecture Actuelle
```
boat_params → Procedural Logic (Python) → Geometric Primitives (Box/Cylinder) → GLB
```
*Problème:* La logique est figée dans le code Python (`create_superstructure`, etc.). Pas de flexibilité pour adapter la forme au style du yacht décrit dans la brochure.

### Architecture Cible (Demandée)
```
[PDF/Images] + boat_params → LLM (Expert 3D Prompt) → JSON (Geometry Plan) → Generic 3D Builder (Python) → GLB
```
*Avantage:* Le LLM décide des proportions et des formes (via paramètres) pour coller au style "Explorer", "Sport", etc., au lieu d'une logique if/else rigide.

## 🧱 Plan du JSON (Geometry Plan)
Le format JSON cible est explicitement fourni par l'utilisateur:
```json
{
  "geometry_plan": {
    "hull": { "segments": 40, "smooth_subdivisions": 2, ... },
    "superstructure": [
      { "deck": "main", "length_ratio": 0.65, "height_ratio": 0.08, "offset_height_ratio": 0.00 },
      ...
    ],
    "features": { ... }
  },
  "rendering_plan": { ... }
}
```

## 🔗 Dépendances
- **Trimesh**: Utilisé actuellement, suffisant pour générer des meshes et wireframes lisses pré-calculés.
- **Google Generative AI (Gemini)**: Déjà intégré dans `lib/gemini.ts` (frontend) mais ici nous sommes côté Backend Python. Il faudra utiliser l'API Gemini ou Anthropic côté Python pour générer le JSON.
- **Backend**: FastAPI.

## ⚠️ Points d'Attention
1. **Hallucination du LLM**: Le script de construction 3D doit être robuste aux valeurs bizarres dans le JSON (valeurs par défaut, clamping).
2. **Coût/Temps**: Ajouter un appel LLM dans la boucle de génération 3D ajoute de la latence (~5-10s) et du coût. C'est acceptable pour une génération "per boat".
3. **Prompt Engineering**: Le prompt fourni est un bon départ, mais il faudra l'intégrer proprement dans le code Python.

## 💡 Opportunités
- Utiliser ce nouveau pipeline pour permettre à l'utilisateur de "tweaker" le JSON manuellement plus tard (feature future).
- Le style "Blueprint" peut être généré simplement en changeant les matériaux dans le GLB ou via post-process Three.js, guidé par `rendering_plan`.

## 📊 Résumé Exécutif
- L'implémentation actuelle est trop "bête" (procédurale simple).
- Il faut créer un **générateur intelligent** qui passe par une étape de plan intermédiaire JSON.
- Tâches principales:
    1. Créer le script `generate_from_plan.py` (Moteur de rendu du JSON).
    2. Créer le service `llm_3d_architect.py` (Générateur du JSON).
    3. Connecter le tout dans `model_generator.py`.
