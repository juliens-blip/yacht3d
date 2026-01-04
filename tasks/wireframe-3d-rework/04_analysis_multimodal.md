# Analyse: Multimodal 3D Architect Upgrade

## 📋 Contexte
**Date:** 2026-01-03
**Demande initiale:** Le rendu est "catastrophique" pour l'utilisateur. Il veut un système "très réaliste" qui analyse *l'ensemble du PDF et des images* pour produire un résultat similaire à ses références (blueprint propre, forme précise).
**Problème Actuel:**
1. Le LLM Architect ne reçoit que `boat_params` JSON (texte). Il "imagine" le bateau sans le voir.
2. Les formes générées par `generate_from_plan.py` sont trop génériques (courbes sinusoïdales simples).
3. Le parseur PDF `brochure_parser.py` extrait des images (`extract_marketing_images`), mais elles ne sont PAS passées au LLM Architect.

## 🔍 Codebase Exploration Results

### 1. `brochure_parser.py`
- Extrait déjà les images dans `images_dir` (`boat_ID_img_X.png`).
- Ces images sont retournées comme `marketing_images`.

### 2. `model_generator.py`
- Appelle `generate_3d_model` avec `source_images`.
- **CRITIQUE:** Dans la branche `USE_WIREFRAME_GENERATOR`, on appelle `architect.design_yacht(boat_params)`, mais on ignore totalement `source_images` !
- Le LLM est aveugle.

### 3. `llm_3d_architect.py`
- La méthode `design_yacht` prend uniquement `boat_params: Dict`.
- Elle construit un prompt texte simple.
- Gemini 1.5 Flash supporte pourtant l'input Multimodal (Texte + Images).

## 💡 Solution: Vision 3D Architect
Il faut donner la vue au LLM.

### Plan d'action
1. **Upgrade `LLM3DArchitect`**:
   - Modifier `design_yacht` pour accepter `images: List[Path]`.
   - Utiliser l'API Gemini pour uploader/encoder ces images (base64 ou Path object selon SDK).
   - Mettre à jour le System Prompt pour lui demander explicitement d'analyser la silhouette et les volumes sur les images.

2. **Connecter le tout (`model_generator.py`)**:
   - Passer `source_images` (et potentiellement `plan_images` GA) à l'architecte.

3. **(Optionnel) Affiner le constructeur (`generate_from_plan`)**:
   - Si le LLM voit les images, il peut spécifier des courbes plus complexes dans le JSON.
   - On peut ajouter un champ `hull_profile_curve` (liste de points relative) dans le JSON que le script Python interpolera, au lieu de la fonction `sin()` générique.

## ⚠️ Checklist SDK Gemini
- Le SDK `google-generativeai` permet de passer des objets `PIL.Image` directement à `model.generate_content([prompt, img1, img2])`.
- On a déjà `Pillow` dans les requirements.

## 🚀 Le Workflow Cible
Brochure -> Images Extraction -> **LLM (Text + Images)** -> "Ah, je vois un étrave inversée (reverse bow) et un hardtop très long" -> JSON détaillé -> Script 3D -> GLB fidèle.
