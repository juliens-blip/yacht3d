# Plan Ultra Sync: Realistic 3D Yacht Rework

## 🎯 Vision
Creating a **Photorealistic** result using Gemini 1.5 Pro ("The Architect") and a custom Python Spline Engine ("The Shipwright").

## 🧠 Gemini Integration (Vision -> Math)
We will leverage Gemini's spatial understanding to extract **Exact Curve Data** from the uploaded brochure images.
- **Input**: Brochure Images.
- **Output**: JSON containing:
    - `sheer_curve`: `[[x, z], ...]` (Side profile height).
    - `chine_curve`: `[[x, y, z], ...]` (Waterline width/height).
    - `section_shape`: `"V_deep"` or `"U_modified"`.

## ⚙️ The Spline Engine (`generate_realistic.py`)
Upgrading the script to:
1.  **Ingest Splines**: Accept the point lists from Gemini.
2.  **Loft Surface**: Use `scipy` to interpolate a smooth surface between the Sheer and Chine curves.
3.  **Subdivision**: Increase resolution (100+ stations) to eliminate "faceting".
4.  **Boolean Operations**: Carve out the "Interior" volume for the Maquette mode.

## 🎨 Frontend "Luxury" Upgrade
Moving away from "Wireframe/Tech".
1.  **PBR Materials**:
    - Hull: `MeshPhysicalMaterial` (Glossy Paint, `clearcoat=1.0`).
    - Windows: `MeshPhysicalMaterial` (Transmission/Glass, `roughness=0`).
    - Teak: Texture or Color with `roughness=0.8`.
2.  **Lighting**:
    - Use `<Environment preset="sunset" />` for realistic reflections.
    - Use `<Stage />` for studio-quality shadowing.

## 📝 Roadmap
1.  **Backend**: Update `LLM3DArchitect` (System Prompt 2.0).
2.  **Engine**: Upgrade `generate_realistic.py` with `scipy` Lofting.
3.  **Frontend**: overhaul `BoatViewer.tsx` with PBR materials.
