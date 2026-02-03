"""
Generate a simple parametric boat model for the Yacht3D MVP.
Creates a basic yacht hull shape using trimesh.
"""
import numpy as np
import trimesh
from pathlib import Path


def create_hull(length: float = 40.0, beam: float = 8.0, draft: float = 2.0) -> trimesh.Trimesh:
    """Create a simple boat hull using a stretched ellipsoid shape."""
    # Create base ellipsoid for hull
    hull = trimesh.creation.icosphere(subdivisions=3, radius=1.0)

    # Scale to boat proportions (length x beam x draft)
    scale_matrix = np.diag([length / 2, beam / 2, draft, 1.0])
    hull.apply_transform(scale_matrix)

    # Cut off top half to make hull shape
    hull = hull.slice_plane([0, 0, 0], [0, 0, 1])

    return hull


def create_deck(length: float = 40.0, beam: float = 8.0, height: float = 0.3) -> trimesh.Trimesh:
    """Create a simple deck as a flattened box."""
    # Slightly smaller than hull
    deck = trimesh.creation.box(extents=[length * 0.95, beam * 0.9, height])
    deck.apply_translation([0, 0, height / 2])
    return deck


def create_superstructure(length: float = 40.0, beam: float = 8.0) -> trimesh.Trimesh:
    """Create a simple superstructure (cabin/bridge)."""
    meshes = []

    # Main cabin - positioned toward stern
    cabin_length = length * 0.4
    cabin_width = beam * 0.6
    cabin_height = 3.0
    cabin = trimesh.creation.box(extents=[cabin_length, cabin_width, cabin_height])
    cabin.apply_translation([-length * 0.1, 0, cabin_height / 2 + 0.3])
    meshes.append(cabin)

    # Bridge on top
    bridge_length = cabin_length * 0.5
    bridge_width = cabin_width * 0.8
    bridge_height = 2.0
    bridge = trimesh.creation.box(extents=[bridge_length, bridge_width, bridge_height])
    bridge.apply_translation([-length * 0.1, 0, cabin_height + bridge_height / 2 + 0.3])
    meshes.append(bridge)

    # Flybridge/sun deck
    flybridge = trimesh.creation.box(extents=[bridge_length * 0.8, bridge_width * 0.9, 0.5])
    flybridge.apply_translation([-length * 0.1, 0, cabin_height + bridge_height + 0.5])
    meshes.append(flybridge)

    return trimesh.util.concatenate(meshes)


def create_bow_detail(length: float = 40.0, beam: float = 8.0) -> trimesh.Trimesh:
    """Create bow area details."""
    # Foredeck raised area
    bow = trimesh.creation.box(extents=[length * 0.2, beam * 0.5, 1.0])
    bow.apply_translation([length * 0.35, 0, 0.8])
    return bow


def create_boat_model(
    length: float = 40.0,
    beam: float = 8.0,
    draft: float = 2.0,
    output_path: Path = None
) -> trimesh.Trimesh:
    """
    Create a complete simple boat model.

    Args:
        length: Length overall in meters
        beam: Beam (width) in meters
        draft: Draft (depth below waterline) in meters
        output_path: Optional path to save GLB file

    Returns:
        Combined trimesh object
    """
    print(f"Creating boat model: {length}m x {beam}m x {draft}m draft")

    # Create all components
    hull = create_hull(length, beam, draft)
    deck = create_deck(length, beam)
    superstructure = create_superstructure(length, beam)
    bow = create_bow_detail(length, beam)

    # Combine all meshes
    boat = trimesh.util.concatenate([hull, deck, superstructure, bow])

    # Center the model
    boat.apply_translation([0, 0, draft])

    # Apply a nice color (yacht white)
    boat.visual.face_colors = [240, 240, 245, 255]

    if output_path:
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        boat.export(str(output_path))
        print(f"Saved to: {output_path} ({output_path.stat().st_size} bytes)")

    return boat


if __name__ == "__main__":
    # Create default model for assets
    output = Path(__file__).parent.parent / "assets" / "base_model.glb"
    create_boat_model(length=40.0, beam=8.0, draft=2.0, output_path=output)
