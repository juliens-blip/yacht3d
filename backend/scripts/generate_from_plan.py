
"""
Generate 3D model from a structured JSON plan (produced by LLM).
This script interprets the 'geometry_plan' to build a SOLID scene using Trimesh.
"""
import sys
import json
import logging
import numpy as np
import trimesh
from pathlib import Path
from typing import Dict, List, Tuple, Any

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def hex_to_rgba(hex_code: str, alpha=255) -> List[int]:
    hex_code = hex_code.lstrip('#')
    return list(int(hex_code[i:i+2], 16) for i in (0, 2, 4)) + [alpha]

def create_hull_mesh(loa: float, beam: float, draft: float, plan: Dict) -> trimesh.Trimesh:
    """Create a more realistic hull mesh."""
    segments = plan.get("segments", 60)
    
    # Profile (Top view shape)
    xs = np.linspace(-loa/2, loa/2, segments)
    ys = []
    
    # Better curve: standard yacht shape
    for x in xs:
        x_norm = (x + loa/2) / loa
        # Bow section (0 to 0.3): sharp curve
        if x_norm < 0.3:
            width_factor = np.sin(x_norm / 0.3 * (np.pi/2))
        # Mid section (0.3 to 0.8): near full beam
        elif x_norm < 0.8:
            width_factor = 1.0
        # Stern section (0.8 to 1.0): slight taper typically
        else:
            width_factor = 1.0 - (x_norm - 0.8) * 0.2
            
        ys.append(width_factor * beam/2)
        
    vertices = []
    faces = []
    
    # Vertical Stations (Cross sections)
    freeboard = loa * 0.08  # approx
    
    levels = [
        # (z, width_scale)
        (-draft, 0.1),       # Bottom of keel (narrow)
        (-draft*0.5, 0.6),   # Mid draft (curved)
        (0, 0.95),           # Waterline (nearly full width)
        (freeboard*0.5, 0.98), # Mid freeboard
        (freeboard, 1.0)     # Deck level
    ]
    
    n_x = len(xs)
    n_z = len(levels)
    
    for z_idx, (z, w_scale) in enumerate(levels):
        for x_idx, x in enumerate(xs):
            y = ys[x_idx] * w_scale
            vertices.append([x, y, z])      # Port
            vertices.append([x, -y, z])     # Starboard

    # Faces
    for j in range(n_z - 1):
        row_start = j * n_x * 2
        next_row_start = (j + 1) * n_x * 2
        
        for i in range(n_x - 1):
            # Port side
            p1 = row_start + i * 2
            p2 = row_start + (i + 1) * 2
            p3 = next_row_start + i * 2
            p4 = next_row_start + (i + 1) * 2
            
            # Port Face
            faces.append([p1, p2, p4])
            faces.append([p1, p4, p3])
            
            # Starboard side
            s1 = p1 + 1
            s2 = p2 + 1
            s3 = p3 + 1
            s4 = p4 + 1
            
            # Starboard Face (reverse winding)
            faces.append([s1, s4, s2])
            faces.append([s1, s3, s4])

    # Close Deck (Top)
    top_row_start = (n_z - 1) * n_x * 2
    # Simple strip triangulation for deck
    for i in range(n_x - 1):
        p1 = top_row_start + i * 2
        p2 = top_row_start + (i + 1) * 2
        s1 = p1 + 1
        s2 = p2 + 1
        
        # p1(port) - s1(star)
        # |          |
        # p2(port) - s2(star)
        
        faces.append([p1, s1, s2]) 
        faces.append([p1, s2, p2])

    mesh = trimesh.Trimesh(vertices=vertices, faces=faces)
    return mesh

def generate_from_plan(plan_json: Dict, output_path: Path, loa: float = 40.0, beam: float = 8.0, draft: float = 2.0):
    """
    Main function to generate GLB from plan.
    """
    geo_plan = plan_json.get("geometry_plan", {})
    rend_plan = plan_json.get("rendering_plan", {})
    
    # Colors
    hull_color = hex_to_rgba(rend_plan.get("hull_color", "#FFFFFF"))
    deck_color = hex_to_rgba(rend_plan.get("deck_color", "#888888"))
    super_color = hex_to_rgba(rend_plan.get("superstructure_color", "#EEEEEE"))
    glass_color = hex_to_rgba(rend_plan.get("glass_color", "#111111"), alpha=200)

    logger.info(f"Generating SOLID model... LOA={loa}, Colors={rend_plan}")
    
    scene = trimesh.Scene()
    
    # 2. Hull
    hull_plan = geo_plan.get("hull", {})
    hull_mesh = create_hull_mesh(loa, beam, draft, hull_plan)
    hull_mesh.visual.face_colors = hull_color
    scene.add_geometry(hull_mesh, node_name="hull_solid")
    
    # 3. Superstructure (Decks)
    current_z = loa * 0.08 # Freeboard height start
    super_plan = geo_plan.get("superstructure", [])
    
    for deck in super_plan:
        l = deck.get("length_ratio", 0.5) * loa
        w = deck.get("width_ratio", 0.8) * beam
        h = deck.get("height_ratio", 0.08) * loa
        off_x = deck.get("offset_x_ratio", 0) * loa
        off_z = deck.get("offset_z_ratio", 0) * loa 
        
        # Main Block
        box = trimesh.creation.box([l, w, h])
        box.apply_translation([off_x, 0, current_z + h/2 + off_z])
        box.visual.face_colors = super_color
        scene.add_geometry(box, node_name=f"deck_{deck.get('deck', 'unk')}")
        
        # Windows (Simplified strip)
        win_h = h * 0.6
        win_l = l * 0.9
        win_w = w * 1.01 # Slightly wider to stick out
        win = trimesh.creation.box([win_l, win_w, win_h])
        win.apply_translation([off_x, 0, current_z + h/2 + off_z])
        win.visual.face_colors = glass_color
        scene.add_geometry(win, node_name=f"deck_{deck.get('deck', 'unk')}_glass")

        # Deck Floor (Teck color on top)
        # We can just color the top face of the box, but separate geometry is easier
        floor = trimesh.creation.box([l * 0.95, w * 0.95, 0.05])
        floor.apply_translation([off_x, 0, current_z + h + off_z]) # On top
        floor.visual.face_colors = deck_color
        scene.add_geometry(floor, node_name=f"deck_{deck.get('deck', 'unk')}_floor")
        
        # Stack up
        current_z += h
        
    # 4. Features
    feats = geo_plan.get("features", {})
    
    # Aft Pool
    if feats.get("aft_pool", {}).get("enabled"):
        pool_params = feats["aft_pool"]
        l = pool_params.get("length_ratio", 0.1) * loa
        w = pool_params.get("width_ratio", 0.4) * beam
        z_pos = current_z 
        
        pool = trimesh.creation.box([l, w, 0.5])
        x_pos = pool_params.get("position_x_ratio", 0.3) * loa
        pool.apply_translation([x_pos, 0, z_pos])
        pool.visual.face_colors = [0, 200, 255, 200] # Water blue
        scene.add_geometry(pool, node_name="aft_pool")
        
    # Bow Jacuzzi
    if feats.get("bow_jacuzzi", {}).get("enabled"):
        jac_params = feats["bow_jacuzzi"]
        r = jac_params.get("radius_ratio", 0.05) * loa
        cyl = trimesh.creation.cylinder(radius=r, height=0.6)
        x_pos = jac_params.get("position_x_ratio", -0.3) * loa
        z_pos = loa * 0.08 + loa*0.06*2 # Rough guess
        
        cyl.apply_translation([x_pos, 0, z_pos])
        cyl.visual.face_colors = [255, 255, 255, 255]
        scene.add_geometry(cyl, node_name="bow_jacuzzi")

    # Save
    scene.export(str(output_path))
    logger.info(f"Saved to {output_path}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python generate_from_plan.py plan.json output.glb [loa] [beam] [draft]")
        sys.exit(1)
        
    json_path = sys.argv[1]
    out_path = sys.argv[2]
    
    loa = float(sys.argv[3]) if len(sys.argv) > 3 else 40.0
    beam = float(sys.argv[4]) if len(sys.argv) > 4 else 8.0
    draft = float(sys.argv[5]) if len(sys.argv) > 5 else 2.0
    
    with open(json_path, 'r') as f:
        plan = json.load(f)
        
    generate_from_plan(plan, Path(out_path), loa, beam, draft)
