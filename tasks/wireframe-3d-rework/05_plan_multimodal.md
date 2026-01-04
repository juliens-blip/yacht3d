# Plan: Multimodal 3D Generation

## 🎯 Objectif
Rendre le générateur "intelligent" visuellement en passant les images de la brochure au LLM Gemini. Cela permettra de capturer la vraie forme du yacht (silhouette, nombre de ponts visibles, style exact) au lieu de deviner.

## 📝 Étapes

### 1. Upgrade `LLM3DArchitect` (Vision)
- [ ] Modifier `design_yacht` pour accepter `images: List[Path]`.
- [ ] Charger les images avec `PIL.Image`.
- [ ] Mettre à jour `_call_llm` pour passer `[prompt, img1, img2, ...]` à Gemini.
- [ ] Update System Prompt: "Analyse les images fournies pour déterminer la forme exacte de la coque (bouchain, étrave) et la disposition des ponts."

### 2. Connecter `model_generator.py`
- [ ] Dans `generate_3d_model`, passer `source_images` (et `plan_images` si dispos) à `architect.design_yacht`.
- [ ] Filtrer pour ne passer que ~3-4 meilleures images pour éviter surcharge/coût (déjà fait par extraction, max 6).

### 3. Améliorer la Géométrie (Support Courbes)
- [ ] Mettre à jour `generate_from_plan.py` pour accepter des courbes personnalisées si présentes dans le JSON (ex: `hull_profile`).
- [ ] Si le plan contient `hull_profile` (liste de [x, width] ratios), l'utiliser pour interpoler la forme au lieu de la sinusoïde par défaut.

## 🚀 Impact attendu
Le `geometry_plan` généré par le LLM contiendra des données inspirées du *visuel* réel.
Le rendu wireframe collera beaucoup mieux à la réalité.
