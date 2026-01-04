# Plan d'Implémentation: Wireframe 3D Rework (LLM-Driven)

## 📋 Informations
**Date:** 2026-01-03
**Basé sur:** 01_analysis.md
**Approche:** Ajouter une couche d'intelligence (Gemini Pro/Flash) dans le backend pour générer un "Plan de Construction 3D" (JSON) à partir des données brutes, puis exécuter ce plan avec un script de création 3D data-driven.

## 🎯 Objectif Final
Obtenir des modèles 3D "Wireframe/Blueprint" visuellement époustouflants et variés (pas juste des cubes empilés), qui respectent la silhouette et les features extraites de la brochure, grâce à la flexibilité du LLM.

## 📊 Gap Analysis
| État Actuel | État Cible | Action |
|-------------|------------|--------|
| Génération procédurale rigide (hardcoded) | Génération pilotée par JSON descriptif | Créer `generate_from_plan.py` |
| Pas d'analyse sémantique 3D | LLM infère la forme 3D depuis textes/params | Créer `llm_3d_architect.py` (Backend) |
| Backend sans IA | Backend capable d'appeler Gemini | Ajouter `google-generativeai` |

## 🏗️ Architecture Proposée
```
Backend API (/upload-brochure)
    ↓
Parser PDF
    ↓
boat_params + (opt) text/images
    ↓
[NEW] LLM 3D Architect (Gemini)
  → Prompt: "Agis comme expert 3D, génère le JSON de construction..."
  ← Retourne: geometry_plan.json
    ↓
[NEW] 3D Builder Script
  → Lit geometry_plan.json
  → Construit Mesh (Trimesh)
  → Applique Wireframe Style
  → Export GLB
```

## 📝 Checklist Technique

### Phase 1: Préparation Backend
- [ ] **1.1** - Ajouter `google-generativeai` à `backend/requirements.txt`.
- [ ] **1.2** - Ajouter `GEMINI_API_KEY` à `backend/.env` (et `config.py`).

### Phase 2: Le Cerveau (LLM Architect)
- [ ] **2.1** - Créer `backend/services/llm_3d_architect.py`.
    - Class `LLM3DArchitect`.
    - Méthode `design_yacht(boat_params: dict) -> dict`.
    - Intégration du PROMPT SYSTEME fourni par l'utilisateur (adapté).
    - Gestion du parsing JSON (nettoyage markdown etc).

### Phase 3: Le Constructeur (3D Builder)
- [ ] **3.1** - Créer `backend/scripts/generate_from_plan.py`.
    - Remplacer la logique rigide par une logique data-driven.
    - `build_hull(params)`: Supporte dimensions, courbure, style proue/poupe.
    - `build_deck(params)`: Forme arbitraire définie par le JSON.
    - `build_superstructure(params)`: Empilement de volumes définis par le JSON.
    - `add_feature(params)`: Placement précis (x,y,z) et dimensionnel.

### Phase 4: Intégration & Test
- [ ] **4.1** - Modifier `backend/services/model_generator.py`.
    - Remplacer l'appel direct à `create_wireframe_model` par pipeline `LLM -> Builder`.
    - Fallback: Si LLM échoue/timeout, utiliser l'ancien générateur procédural (renommé `legacy_generator`).
- [ ] **4.2** - Test unitaire du pipeline avec un `boat_params` bouchonné.

## ⚠️ Risques
| Risque | Impact | Mitigation |
|--------|--------|------------|
| Latence LLM élevée | UX lente (>10s) | Accepter pour le moment (MVP), feedback UI "Designing..." |
| JSON invalide du LLM | Crash génération | Validation Pydantic + Fallback Legacy |
| Clé API manquante | Erreur 500 | Check au démarrage + Fallback Legacy |

## 🚀 Prompt System (Draft)
Utiliser le prompt fourni par l'utilisateur comme base, en forçant le format JSON strict.

## 🚦 Prêt pour Implémentation ?
- Architecture validée.
- Dépendances identifiées.
- Format JSON défini.
