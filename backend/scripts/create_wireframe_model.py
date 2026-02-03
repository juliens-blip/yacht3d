"""
Generate wireframe/blueprint style yacht 3D models for the Yacht3D application.
Creates professional technical rendering with edges, glow materials, and yacht features.
"""
import numpy as np
import trimesh
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from enum import Enum


class RenderingStyle(str, Enum):
    WIREFRAME_GLOW = "wireframe_glow"
    BLUEPRINT = "blueprint"
    SOLID_WITH_EDGES = "solid_with_edges"


@dataclass
class BoatVisualParams:
    """Visual parameters for yacht 3D generation."""
    model_name: str = "yacht"
    loa_m: float = 40.0
    beam_m: float = 8.0
    draft_m: float = 2.0
    freeboard_m: float = 2.5
    decks: int = 4
    deck_heights: Dict[str, float] = None
    bow_angle_deg: float = 45.0
    stern_style: str = "transom"
    style: str = "modern_explorer"
    # Features
    has_aft_pool: bool = False
    has_bow_jacuzzi: bool = False
    has_side_balcony: bool = False
    has_beach_club: bool = False
    has_hardtop: bool = False
    # Rendering
    rendering_style: RenderingStyle = RenderingStyle.WIREFRAME_GLOW
    primary_color: Tuple[int, int, int] = (0, 255, 255)  # Cyan
    secondary_color: Tuple[int, int, int] = (0, 102, 204)  # Blue

    def __post_init__(self):
        if self.deck_heights is None:
            self.deck_heights = {
                "lower_deck": 0.0,
                "main_deck": self.freeboard_m,
                "upper_deck": self.freeboard_m + 2.7,
                "sun_deck": self.freeboard_m + 5.4,
            }


def create_hull_profile(loa: float, beam: float, draft: float, bow_angle_deg: float = 45) -> np.ndarray:
    """
    Create a realistic yacht hull profile with proper proportions.
    Returns array of (x, y) points for the hull outline from above.
    """
    # Hull profile points (normalized 0-1 along length)
    # x = position along length (0 = bow, 1 = stern)
    # y = half-width at that position (normalized to beam/2)
    profile_points = [
        (0.00, 0.00),   # Bow point
        (0.05, 0.15),   # Bow flare
        (0.10, 0.35),   # Forward shoulder
        (0.20, 0.60),   # Forward body
        (0.35, 0.85),   # Mid-forward
        (0.50, 0.95),   # Maximum beam
        (0.65, 1.00),   # Mid-aft (widest)
        (0.80, 0.95),   # Aft body
        (0.90, 0.88),   # Aft shoulder
        (0.95, 0.82),   # Near transom
        (1.00, 0.75),   # Transom
    ]

    # Scale to actual dimensions
    points = []
    for x_norm, y_norm in profile_points:
        x = (x_norm - 0.5) * loa  # Center at origin
        y = y_norm * beam / 2
        points.append([x, y])

    return np.array(points)


def create_hull_mesh(loa: float, beam: float, draft: float, freeboard: float,
                     bow_angle_deg: float = 45) -> trimesh.Trimesh:
    """
    Create a proper yacht hull mesh with realistic proportions.
    """
    profile = create_hull_profile(loa, beam, draft, bow_angle_deg)
    n_points = len(profile)

    # Create hull by extruding profile with varying depth
    vertices = []
    faces = []

    # Waterline level (z=0)
    # Bottom level (z=-draft)
    # Top level (z=freeboard)

    # Create vertices at different z levels
    z_levels = [
        -draft,        # Keel
        -draft * 0.5,  # Mid-bottom
        0,             # Waterline
        freeboard * 0.5,  # Mid-freeboard
        freeboard,     # Deck edge
    ]

    # Width factors at each z level (hull shape)
    width_factors = [
        0.3,   # Narrow at keel
        0.6,   # Wider mid-bottom
        0.85,  # Near full at waterline
        0.95,  # Almost full mid-freeboard
        1.0,   # Full width at deck
    ]

    # Generate vertices for both sides of hull
    for z_idx, (z, w_factor) in enumerate(zip(z_levels, width_factors)):
        for p_idx, (x, y_half) in enumerate(profile):
            # Starboard side (positive y)
            vertices.append([x, y_half * w_factor, z])
            # Port side (negative y)
            vertices.append([x, -y_half * w_factor, z])

    vertices = np.array(vertices)

    # Generate faces connecting the levels
    n_profile = n_points
    for z_idx in range(len(z_levels) - 1):
        base = z_idx * n_profile * 2
        next_base = (z_idx + 1) * n_profile * 2

        for p_idx in range(n_profile - 1):
            # Starboard face
            v0 = base + p_idx * 2
            v1 = base + (p_idx + 1) * 2
            v2 = next_base + (p_idx + 1) * 2
            v3 = next_base + p_idx * 2
            faces.append([v0, v1, v2])
            faces.append([v0, v2, v3])

            # Port face
            v0 = base + p_idx * 2 + 1
            v1 = base + (p_idx + 1) * 2 + 1
            v2 = next_base + (p_idx + 1) * 2 + 1
            v3 = next_base + p_idx * 2 + 1
            faces.append([v0, v2, v1])  # Reversed winding
            faces.append([v0, v3, v2])

    # Bottom faces (connect keel)
    base = 0
    for p_idx in range(n_profile - 1):
        v0 = base + p_idx * 2      # Starboard
        v1 = base + p_idx * 2 + 1  # Port
        v2 = base + (p_idx + 1) * 2 + 1
        v3 = base + (p_idx + 1) * 2
        faces.append([v0, v1, v2])
        faces.append([v0, v2, v3])

    # Transom (stern) face
    top_base = (len(z_levels) - 1) * n_profile * 2
    for z_idx in range(len(z_levels) - 1):
        base_z = z_idx * n_profile * 2
        next_z = (z_idx + 1) * n_profile * 2
        last_p = n_profile - 1

        v0 = base_z + last_p * 2      # Starboard
        v1 = base_z + last_p * 2 + 1  # Port
        v2 = next_z + last_p * 2 + 1
        v3 = next_z + last_p * 2
        faces.append([v0, v3, v2])
        faces.append([v0, v2, v1])

    faces = np.array(faces)

    hull = trimesh.Trimesh(vertices=vertices, faces=faces)
    hull.fix_normals()

    return hull


def create_deck_platform(loa: float, beam: float, z_height: float,
                          taper_bow: float = 0.5, taper_stern: float = 0.85,
                          inset: float = 0.1) -> trimesh.Trimesh:
    """Create a deck platform at specified height."""
    effective_beam = beam * (1 - inset)

    # Simple deck outline
    points = [
        [-loa * 0.45, 0],                     # Bow center
        [-loa * 0.35, effective_beam * taper_bow / 2],
        [-loa * 0.1, effective_beam * 0.45],
        [loa * 0.2, effective_beam * 0.48],
        [loa * 0.4, effective_beam * taper_stern / 2],
        [loa * 0.45, effective_beam * taper_stern / 2 * 0.9],  # Stern
        [loa * 0.45, -effective_beam * taper_stern / 2 * 0.9],
        [loa * 0.4, -effective_beam * taper_stern / 2],
        [loa * 0.2, -effective_beam * 0.48],
        [-loa * 0.1, -effective_beam * 0.45],
        [-loa * 0.35, -effective_beam * taper_bow / 2],
    ]

    # Create polygon and extrude
    from shapely.geometry import Polygon
    poly = Polygon(points)

    deck = trimesh.creation.extrude_polygon(poly, height=0.15)
    deck.apply_translation([0, 0, z_height])

    return deck


def create_superstructure(loa: float, beam: float, deck_heights: Dict[str, float],
                           style: str = "modern_explorer") -> List[trimesh.Trimesh]:
    """Create superstructure elements (cabin, bridge, flybridge)."""
    meshes = []

    main_z = deck_heights.get("main_deck", 2.5)
    upper_z = deck_heights.get("upper_deck", 5.2)
    sun_z = deck_heights.get("sun_deck", 7.8)

    # Main cabin
    cabin_length = loa * 0.35
    cabin_width = beam * 0.55
    cabin_height = upper_z - main_z - 0.2

    cabin = trimesh.creation.box(extents=[cabin_length, cabin_width, cabin_height])
    cabin.apply_translation([loa * 0.05, 0, main_z + cabin_height / 2 + 0.1])
    meshes.append(cabin)

    # Wheelhouse/bridge
    bridge_length = cabin_length * 0.6
    bridge_width = cabin_width * 0.75
    bridge_height = sun_z - upper_z - 0.2

    bridge = trimesh.creation.box(extents=[bridge_length, bridge_width, bridge_height])
    bridge.apply_translation([-loa * 0.05, 0, upper_z + bridge_height / 2 + 0.1])
    meshes.append(bridge)

    # Windshield (angled front of wheelhouse)
    windshield = trimesh.creation.box(extents=[0.3, bridge_width * 0.9, bridge_height * 0.7])
    windshield.apply_translation([-loa * 0.05 - bridge_length / 2 + 0.15,
                                    0,
                                    upper_z + bridge_height * 0.5])
    meshes.append(windshield)

    # Flybridge/sun deck roof support
    flybridge = trimesh.creation.box(extents=[bridge_length * 0.9, bridge_width * 0.85, 0.2])
    flybridge.apply_translation([-loa * 0.05, 0, sun_z + 0.1])
    meshes.append(flybridge)

    # Mast
    mast_height = 4.0
    mast = trimesh.creation.cylinder(radius=0.15, height=mast_height)
    mast.apply_translation([-loa * 0.15, 0, sun_z + mast_height / 2])
    meshes.append(mast)

    return meshes


def create_aft_pool(loa: float, beam: float, z_height: float) -> trimesh.Trimesh:
    """Create aft pool feature on sun deck using simple rim geometry."""
    pool_length = 4.0
    pool_width = 2.5
    rim_thickness = 0.15
    rim_height = 0.3

    meshes = []

    # Create pool rim as 4 boxes (no boolean needed)
    # Front rim
    front = trimesh.creation.box(extents=[rim_thickness, pool_width, rim_height])
    front.apply_translation([-pool_length / 2 + rim_thickness / 2, 0, rim_height / 2])
    meshes.append(front)

    # Back rim
    back = trimesh.creation.box(extents=[rim_thickness, pool_width, rim_height])
    back.apply_translation([pool_length / 2 - rim_thickness / 2, 0, rim_height / 2])
    meshes.append(back)

    # Left rim
    left = trimesh.creation.box(extents=[pool_length - rim_thickness * 2, rim_thickness, rim_height])
    left.apply_translation([0, -pool_width / 2 + rim_thickness / 2, rim_height / 2])
    meshes.append(left)

    # Right rim
    right = trimesh.creation.box(extents=[pool_length - rim_thickness * 2, rim_thickness, rim_height])
    right.apply_translation([0, pool_width / 2 - rim_thickness / 2, rim_height / 2])
    meshes.append(right)

    # Pool floor
    floor = trimesh.creation.box(extents=[pool_length - rim_thickness * 2, pool_width - rim_thickness * 2, 0.05])
    floor.apply_translation([0, 0, 0.025])
    meshes.append(floor)

    pool = trimesh.util.concatenate(meshes)
    pool.apply_translation([loa * 0.3, 0, z_height])

    return pool


def create_bow_jacuzzi(loa: float, beam: float, z_height: float) -> trimesh.Trimesh:
    """Create bow jacuzzi feature on sun deck using torus-like rim."""
    radius = 1.2
    rim_height = 0.4
    rim_width = 0.12

    meshes = []

    # Create rim as a series of vertical cylinders around the edge
    n_segments = 16
    for i in range(n_segments):
        angle = 2 * np.pi * i / n_segments
        x = (radius - rim_width / 2) * np.cos(angle)
        y = (radius - rim_width / 2) * np.sin(angle)

        segment = trimesh.creation.cylinder(radius=rim_width, height=rim_height, sections=8)
        segment.apply_translation([x, y, rim_height / 2])
        meshes.append(segment)

    # Base floor
    floor = trimesh.creation.cylinder(radius=radius - rim_width, height=0.05, sections=24)
    floor.apply_translation([0, 0, 0.025])
    meshes.append(floor)

    jacuzzi = trimesh.util.concatenate(meshes)
    jacuzzi.apply_translation([-loa * 0.35, 0, z_height])

    return jacuzzi


def create_side_balcony(loa: float, beam: float, z_height: float,
                         side: str = "starboard") -> trimesh.Trimesh:
    """Create fold-out balcony on main deck."""
    balcony_length = 3.0
    balcony_width = 1.2
    balcony_height = 0.1

    balcony = trimesh.creation.box(extents=[balcony_length, balcony_width, balcony_height])

    y_offset = beam / 2 + balcony_width / 2 - 0.1
    if side == "port":
        y_offset = -y_offset

    balcony.apply_translation([loa * 0.1, y_offset, z_height])

    # Railing posts
    for dx in [-balcony_length / 2 + 0.1, 0, balcony_length / 2 - 0.1]:
        post = trimesh.creation.cylinder(radius=0.03, height=1.0)
        post.apply_translation([loa * 0.1 + dx, y_offset + (balcony_width / 2 - 0.1) * (1 if side == "starboard" else -1), z_height + 0.5])
        balcony = trimesh.util.concatenate([balcony, post])

    return balcony


def create_beach_club(loa: float, beam: float, z_height: float) -> trimesh.Trimesh:
    """Create beach club opening at stern."""
    # Platform
    platform_length = 4.0
    platform_width = beam * 0.7
    platform_height = 0.15

    platform = trimesh.creation.box(extents=[platform_length, platform_width, platform_height])
    platform.apply_translation([loa * 0.42, 0, z_height - 0.5])

    # Steps
    for i in range(3):
        step = trimesh.creation.box(extents=[0.4, platform_width * 0.8, 0.15])
        step.apply_translation([loa * 0.45 + i * 0.25, 0, z_height - 0.8 - i * 0.3])
        platform = trimesh.util.concatenate([platform, step])

    return platform


def create_hardtop(loa: float, beam: float, z_height: float) -> trimesh.Trimesh:
    """Create hardtop roof structure."""
    roof_length = loa * 0.25
    roof_width = beam * 0.5
    roof_height = 0.15

    # Main roof
    roof = trimesh.creation.box(extents=[roof_length, roof_width, roof_height])
    roof.apply_translation([-loa * 0.05, 0, z_height + 2.5])

    # Support pillars (4 corners)
    pillar_positions = [
        (-roof_length / 2 + 0.2, roof_width / 2 - 0.2),
        (-roof_length / 2 + 0.2, -roof_width / 2 + 0.2),
        (roof_length / 2 - 0.2, roof_width / 2 - 0.2),
        (roof_length / 2 - 0.2, -roof_width / 2 + 0.2),
    ]

    for px, py in pillar_positions:
        pillar = trimesh.creation.cylinder(radius=0.08, height=2.3)
        pillar.apply_translation([-loa * 0.05 + px, py, z_height + 1.15])
        roof = trimesh.util.concatenate([roof, pillar])

    return roof


def extract_wireframe_edges(mesh: trimesh.Trimesh) -> trimesh.path.Path3D:
    """Extract edges from mesh for wireframe rendering."""
    # Get unique edges
    edges = mesh.edges_unique
    edge_vertices = mesh.vertices[edges]

    # Create line segments
    entities = []
    for i in range(len(edges)):
        entities.append(trimesh.path.entities.Line([i * 2, i * 2 + 1]))

    vertices = edge_vertices.reshape(-1, 3)

    return trimesh.path.Path3D(entities=entities, vertices=vertices)


def mesh_to_wireframe_lines(mesh: trimesh.Trimesh) -> trimesh.Trimesh:
    """
    Convert a mesh to wireframe representation using thin cylinders for edges.
    This ensures the wireframe is visible in GLB format.
    """
    edges = mesh.edges_unique
    edge_vertices = mesh.vertices[edges]

    line_meshes = []
    line_radius = 0.02  # Thin lines

    for edge_verts in edge_vertices:
        start = edge_verts[0]
        end = edge_verts[1]
        length = np.linalg.norm(end - start)

        if length < 0.01:  # Skip very short edges
            continue

        # Create cylinder for edge
        cyl = trimesh.creation.cylinder(radius=line_radius, height=length, sections=4)

        # Calculate rotation to align with edge direction
        direction = (end - start) / length
        up = np.array([0, 0, 1])

        # Rotation matrix to align z-axis with direction
        if np.abs(np.dot(direction, up)) < 0.99:
            axis = np.cross(up, direction)
            axis = axis / np.linalg.norm(axis)
            angle = np.arccos(np.dot(up, direction))
            rotation = trimesh.transformations.rotation_matrix(angle, axis)
            cyl.apply_transform(rotation)

        # Position at midpoint
        midpoint = (start + end) / 2
        cyl.apply_translation(midpoint)

        line_meshes.append(cyl)

    if not line_meshes:
        return mesh

    return trimesh.util.concatenate(line_meshes)


def apply_emissive_material(mesh: trimesh.Trimesh, color: Tuple[int, int, int],
                             intensity: float = 0.8) -> None:
    """Apply emissive material to mesh for glow effect."""
    # Set vertex colors with high brightness for emissive look
    r, g, b = color
    # Boost brightness for emissive effect
    boosted = [min(255, int(c * (1 + intensity))) for c in [r, g, b]]
    mesh.visual.face_colors = [boosted[0], boosted[1], boosted[2], 255]


def create_wireframe_yacht(params: BoatVisualParams) -> trimesh.Scene:
    """
    Main function to create a complete wireframe yacht model.

    Args:
        params: Visual parameters for the yacht

    Returns:
        trimesh.Scene with all yacht components as wireframe
    """
    scene = trimesh.Scene()

    loa = params.loa_m
    beam = params.beam_m
    draft = params.draft_m
    freeboard = params.freeboard_m
    deck_heights = params.deck_heights

    print(f"Creating wireframe yacht: {params.model_name}")
    print(f"  Dimensions: {loa}m x {beam}m x {draft}m draft")
    print(f"  Features: pool={params.has_aft_pool}, jacuzzi={params.has_bow_jacuzzi}, "
          f"balcony={params.has_side_balcony}")

    # 1. Create hull
    hull = create_hull_mesh(loa, beam, draft, freeboard, params.bow_angle_deg)

    # 2. Create decks
    decks = []
    for deck_name, z_height in deck_heights.items():
        taper = 0.4 if "lower" in deck_name else (0.6 if "sun" in deck_name else 0.8)
        deck = create_deck_platform(loa, beam, z_height, taper_bow=taper)
        decks.append(deck)

    # 3. Create superstructure
    superstructure_parts = create_superstructure(loa, beam, deck_heights, params.style)

    # 4. Create features based on params
    features = []
    sun_z = deck_heights.get("sun_deck", freeboard + 5.4)
    main_z = deck_heights.get("main_deck", freeboard)

    if params.has_aft_pool:
        features.append(create_aft_pool(loa, beam, sun_z))
    if params.has_bow_jacuzzi:
        features.append(create_bow_jacuzzi(loa, beam, sun_z))
    if params.has_side_balcony:
        features.append(create_side_balcony(loa, beam, main_z, "starboard"))
        features.append(create_side_balcony(loa, beam, main_z, "port"))
    if params.has_beach_club:
        features.append(create_beach_club(loa, beam, main_z))
    if params.has_hardtop:
        features.append(create_hardtop(loa, beam, sun_z))

    # 5. Combine all solid meshes
    all_meshes = [hull] + decks + superstructure_parts + features
    combined = trimesh.util.concatenate(all_meshes)

    # 6. Convert to wireframe based on style
    if params.rendering_style == RenderingStyle.WIREFRAME_GLOW:
        wireframe = mesh_to_wireframe_lines(combined)
        apply_emissive_material(wireframe, params.primary_color, intensity=1.0)
        scene.add_geometry(wireframe, node_name="yacht_wireframe")

    elif params.rendering_style == RenderingStyle.BLUEPRINT:
        wireframe = mesh_to_wireframe_lines(combined)
        apply_emissive_material(wireframe, (224, 240, 255), intensity=0.5)
        scene.add_geometry(wireframe, node_name="yacht_wireframe")

    elif params.rendering_style == RenderingStyle.SOLID_WITH_EDGES:
        # Add solid mesh with transparency
        combined.visual.face_colors = [200, 200, 210, 80]
        scene.add_geometry(combined, node_name="yacht_solid")

        # Add edge lines
        wireframe = mesh_to_wireframe_lines(combined)
        apply_emissive_material(wireframe, (50, 50, 60), intensity=0.2)
        scene.add_geometry(wireframe, node_name="yacht_edges")

    # 7. Add waterline reference
    waterline = trimesh.creation.cylinder(radius=loa * 0.52, height=0.02, sections=64)
    waterline.apply_translation([0, 0, 0])
    waterline.visual.face_colors = [0, 100, 200, 60]
    scene.add_geometry(waterline, node_name="waterline")

    print(f"  Created scene with {len(scene.geometry)} geometries")

    return scene


def boat_params_to_visual_params(boat_params: Dict) -> BoatVisualParams:
    """Convert standard boat_params dict to BoatVisualParams."""
    loa = boat_params.get("loa_m", 40.0)
    beam = boat_params.get("beam_m", 8.0)
    draft = boat_params.get("draft_m", 2.0)
    decks = boat_params.get("decks", 4)

    # Calculate freeboard from LOA
    freeboard = max(2.0, loa * 0.06)

    # Calculate deck heights based on number of decks
    deck_spacing = 2.7
    deck_heights = {"lower_deck": 0.0, "main_deck": freeboard}
    if decks >= 3:
        deck_heights["upper_deck"] = freeboard + deck_spacing
    if decks >= 4:
        deck_heights["sun_deck"] = freeboard + deck_spacing * 2

    return BoatVisualParams(
        model_name=boat_params.get("model_name", "yacht"),
        loa_m=loa,
        beam_m=beam,
        draft_m=draft,
        freeboard_m=freeboard,
        decks=decks,
        deck_heights=deck_heights,
        bow_angle_deg=45.0,
        style=boat_params.get("style", "modern_explorer"),
        has_aft_pool=boat_params.get("has_aft_pool", False),
        has_bow_jacuzzi=boat_params.get("has_bow_jacuzzi", False),
        has_side_balcony=boat_params.get("has_side_balcony", False),
        has_beach_club=False,  # Not in standard params yet
        has_hardtop=False,
        rendering_style=RenderingStyle.WIREFRAME_GLOW,
        primary_color=(0, 255, 255),  # Cyan
    )


def generate_wireframe_model(boat_params: Dict, output_path: Path) -> Path:
    """
    Generate a wireframe yacht model from boat parameters.

    Args:
        boat_params: Dictionary of boat parameters from PDF parser
        output_path: Path to save the GLB file

    Returns:
        Path to the generated GLB file
    """
    visual_params = boat_params_to_visual_params(boat_params)
    scene = create_wireframe_yacht(visual_params)

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    scene.export(str(output_path))
    print(f"Exported wireframe model to: {output_path} ({output_path.stat().st_size} bytes)")

    return output_path


if __name__ == "__main__":
    # Test generation
    test_params = {
        "model_name": "DOM133",
        "loa_m": 40.92,
        "beam_m": 8.69,
        "draft_m": 2.13,
        "decks": 4,
        "has_aft_pool": True,
        "has_bow_jacuzzi": True,
        "has_side_balcony": True,
        "style": "modern_explorer",
    }

    output = Path(__file__).parent.parent / "assets" / "wireframe_model.glb"
    generate_wireframe_model(test_params, output)
