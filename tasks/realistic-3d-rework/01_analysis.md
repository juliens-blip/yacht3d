# Analysis: Realistic Yacht 3D Generation

## 1. Problem Statement
The previous 3D generation pipeline produced "blocky" and "cubic" models using simple geometric primitives (boxes, cylinders). The user requires a **High-Fidelity, Realistic, and Organic** yacht model that accurately reflects the input brochure photos.
The environment **does not have Blender** installed, necessitating a **Python-only** approach using advanced mathematical modeling (NURBS/Splines).

## 2. Requirements
- **Input**: PDF Brochure (Specs + Images).
- **Core Intelligence**: Gemini 1.5 Pro (via `google-generativeai`) to interpret photos and write Python geometry code.
- **Engine**: A new Python script (`generate_realistic.py`) using `scipy.interpolate` and `trimesh` to generate smooth Hulls and Superstructures.
- **Visuals**:
    - **Realistic Hull Curve**: Smooth sheer line, tumblehome, flare.
    - **Interior/Maquette**: A "Cutaway" view or transparent mode to see internal layout (cabins).
    - **Layers**: Frontend to toggle decks.

## 3. Gemini Role: The Naval Architect
We will upgrade the prompts to ask Gemini 1.5 Pro to:
1.  **Analyze Photos**: "Extract the sheer line curve points [x,z]...".
2.  **Generate Parametric Code**: Output purely the *Python dictionary* of control points for the Spline Engine.
3.  **Infer Interior**: "Based on LOA 40m, generate a plausible cabin layout (Master, VIP, 2x Twin)".

## 4. The Spline Engine (Implementation Plan)
We replace `primitive_cube_add` logic with **Lofted Surfaces**:
1.  Define **Ribs** (Cross-sections) of the hull at 10 stations.
2.  Use `scipy.interpolate.splprep` to interpolate vertex rings between stations.
3.  Stitch vertices into a high-poly Mesh.
4.  Export as GLB with hierarchy (`Hull`, `Deck.Main`, `Interior.Salon`).

## 5. Frontend Enhancements (Design System)
- **Maquette Mode**: A shader that discards fragments where `x > 0` (Cutaway).
- **Layer Toggle**: React state to toggle visibility of GLTF nodes.

## 6. Verification
- Install `scipy`.
- Verify `generate_realistic.py` output in `BoatViewer`.
