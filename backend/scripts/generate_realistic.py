
"""
High-Fidelity Realistic Yacht Generator (Python-Only)
Uses Scipy Splines and Trimesh to generate organic hull shapes based on spline control points.
"""
import sys
import json
import logging
import numpy as np
import trimesh
from scipy import interpolate
from pathlib import Path
from typing import Dict, List, Tuple

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def interpolate_profile(factors: List[List[float]], num_points=100) -> Tuple[np.ndarray, np.ndarray]:
    """Interpolate a curve defined by [x_norm, value] factors."""
    factors = np.array(factors)
    # Sort by X just in case
    factors = factors[factors[:,0].argsort()]
    
    # Use PchipInterpolator for monotonic smooth profile
    # or interp1d with cubic
    f = interpolate.PchipInterpolator(factors[:,0], factors[:,1])
    xs = np.linspace(0, 1, num_points)
    ys = f(xs)
    return xs, ys

def generate_rib_curve(width: float, height: float, style: str, y_offset=0.0):
    """
    Generate a 2D cross-section curve (Rib) for the hull.
    Returns list of 3D points (x=0 fixed here, y, z).
    """
    # Keel point (Bottom center)
    pts = [[0, -height]]
    
    if style == "U":
        # U-shaped hull
        pts.append([width * 0.5, -height * 0.8])
        pts.append([width * 0.9, -height * 0.3])
        pts.append([width, 0]) # Waterline
        pts.append([width, height * 0.5]) # Freeboard
        
    elif style == "V":
        # V-shaped planning hull
        pts.append([width * 0.4, -height * 0.9])
        pts.append([width, 0])
        pts.append([width * 1.05, height * 0.5]) # Flare
        
    # Spline interpolation (B-Spline)
    pts = np.array(pts)
    try:
        tck, u = interpolate.splprep([pts[:,0], pts[:,1]], s=0, k=min(2, len(pts)-1))
        u_new = np.linspace(0, 1, 30) # High res rib
        y_new, z_new = interpolate.splev(u_new, tck)
        return list(zip(np.zeros_like(y_new), y_new, z_new))
    except Exception as e:
        logger.warning(f"Spline failed for rib: {e}, linear fallback")
        return [[0, y, z] for y,z in pts]

def create_hull_mesh(loa: float, beam: float, draft: float, geometry: Dict) -> trimesh.Trimesh:
    """Loft a hull surface from ribs based on Gemini Control Points."""
    
    hull_profile = geometry.get("hull_profile", {})
    sheer_line = geometry.get("sheer_line", {})
    
    # Get Control Factors
    width_factors = hull_profile.get("width_factors", [[0,0], [0.5,1], [1,0.9]])
    height_factors = sheer_line.get("height_factors", [[0,1.2], [1,0.9]])
    
    bow_angle = hull_profile.get("bow_angle_deg", 45)
    
    # Interpolate Profiles
    num_stations = 100 # High res along length
    xs_norm, width_mults = interpolate_profile(width_factors, num_stations)
    _, height_mults = interpolate_profile(height_factors, num_stations)
    
    all_vertices = []
    station_indices = [] # Track vertex count per station for triangulation
    
    # Generate Stations
    for i in range(num_stations):
        x_norm = xs_norm[i]
        x_pos = (x_norm - 0.5) * loa # Center around 0
        
        # Beam at this X
        local_beam = beam * width_mults[i]
        
        # Calculate Bow Rake Offset
        local_draft = draft
        if x_norm < 0.1:
             # Cutaway
             rake_len = 0.2
             if x_norm < rake_len:
                 local_draft = draft * (x_norm / rake_len)

        # SAFETY: Clamp to avoid 0.0 dimensions which crash splprep (duplicate points)
        local_beam = max(0.1, local_beam)
        local_draft = max(0.1, local_draft)

        deck_h = loa * 0.08 * height_mults[i]
        
        # Style
        # Transition V to U
        style = "V" if x_norm < 0.4 else "U"
        
        rib_points = generate_rib_curve(local_beam/2, local_draft, style)
        
        # Add X coordinate
        rib_3d = [[x_pos, p[1], p[2]] for p in rib_points]
        
        all_vertices.extend(rib_3d)
        station_indices.append(len(rib_points))

    # Triangulate Loft
    faces = []
    pts_per_rib = station_indices[0] # Assuming constant
    
    for i in range(num_stations - 1):
        for j in range(pts_per_rib - 1):
            curr = i * pts_per_rib + j
            next_row = (i + 1) * pts_per_rib + j
            
            # Quads to Tris
            faces.append([curr, curr+1, next_row+1])
            faces.append([curr, next_row+1, next_row])
            
    # Mirror Starboard -> Port
    mesh_starboard = trimesh.Trimesh(vertices=all_vertices, faces=faces)
    matrix = np.eye(4); matrix[1,1] = -1
    mesh_port = mesh_starboard.copy().apply_transform(matrix)
    mesh_port.faces = np.fliplr(mesh_port.faces)
    
    combined = trimesh.util.concatenate([mesh_starboard, mesh_port])
    combined.merge_vertices()
    
    # Transom Closure (Stern)
    # Simple logic: convex hull of last ring? Or fan?
    # Leave open for now, trimesh can fix holes if needed
    
    return combined

def create_superstructure(loa: float, beam: float, super_plan: Dict) -> trimesh.Trimesh:
    """Create decks as rounded blocks stacking up."""
    parts = []
    
    decks = super_plan.get("decks", [])
    current_z = loa * 0.08 # Start above main deck sheer
    
    for deck in decks:
        l_pct = deck.get("length_pct", 0.5)
        w_pct = deck.get("width_pct", 0.8)
        off_x = deck.get("offset_x_pct", 0.0)
        
        l = l_pct * loa
        w = w_pct * beam
        h = 2.4 # Standard deck height meters
        
        # Create Primitive (Rounded Box ideally)
        # Using cylinder for rounded ends is a hack
        # Use simple box for Ultra Sync Step 1, will enhance step 2
        box = trimesh.creation.box([l, w, h])
        
        # Position
        x_box = (off_x * loa) 
        box.apply_translation([x_box, 0, current_z + h/2])
        parts.append(box)
        
        current_z += h
        
    return trimesh.util.concatenate(parts) if parts else trimesh.Trimesh()

def main():
    if len(sys.argv) < 2:
        return
    plan_path = Path(sys.argv[1])
    out_path = Path(sys.argv[2])
    with open(plan_path) as f: plan = json.load(f)
        
    # Extract params
    # Note: Plan structure changed in V2 Prompt
    if "hull_profile" in plan:
        # V2 Structure
        geo_plan = plan
        boat_params = plan.get('boat_params', {}) # Might be separate
    else:
        # V1 Fallback
        geo_plan = plan.get('geometry_plan', {})
        boat_params = plan.get('boat_params', {})

    loa = float(boat_params.get('loa_m', 40))
    beam = float(boat_params.get('beam_m', 8))
    draft = float(boat_params.get('draft_m', 2))
    
    scene = trimesh.Scene()
    
    # Hull
    hull = create_hull_mesh(loa, beam, draft, geo_plan)
    
    # Color
    mat_plan = plan.get("materials", {})
    hex_color = mat_plan.get("hull_color_hex", "#001A33")
    r,g,b,a = [int(hex_color.lstrip('#')[i:i+2], 16) for i in (0,2,4)] + [255]
    hull.visual.face_colors = [r,g,b,a]
    
    scene.add_geometry(hull, node_name="Hull")
    
    # Superstructure
    super_plan = geo_plan.get("superstructure", {})
    super_mesh = create_superstructure(loa, beam, super_plan)
    super_mesh.visual.face_colors = [255,255,255,255]
    scene.add_geometry(super_mesh, node_name="Superstructure")
    
    scene.export(str(out_path))

if __name__ == "__main__":
    main()
