import json
import math
import sys
from pathlib import Path

import bmesh
import bpy


def main() -> None:
    input_path, output_path = parse_args()
    payload = json.loads(Path(input_path).read_text(encoding="utf-8"))

    boat_params = payload.get("boat_params", {})
    silhouette = payload.get("silhouette", [])
    width_profile = payload.get("width_profile", [])

    loa = float(boat_params.get("loa_m", 40.0))
    beam = float(boat_params.get("beam_m", 8.0))
    draft = float(boat_params.get("draft_m", 2.0))
    decks = int(boat_params.get("decks", 3))

    hull_height = max(draft * 1.4, beam * 0.25, decks * 2.3)
    if not silhouette:
        silhouette = default_silhouette()

    clear_scene()
    hull = build_hull(silhouette, width_profile, loa, beam, hull_height)
    superstructures = build_superstructure(loa, beam, hull_height, decks)
    add_windows(superstructures, beam, hull_height)
    add_hull_windows(loa, beam, hull_height)
    add_basic_lighting()

    assign_materials(hull, superstructures)
    export_glb(output_path)


def parse_args() -> tuple[str, str]:
    argv = sys.argv
    if "--" not in argv:
        raise RuntimeError("Expected args after --")
    args = argv[argv.index("--") + 1 :]
    if len(args) < 2:
        raise RuntimeError("Expected input and output paths")
    return args[0], args[1]


def clear_scene() -> None:
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)


def default_silhouette() -> list[list[float]]:
    return [
        [0.0, 0.15],
        [0.08, 0.3],
        [0.18, 0.55],
        [0.35, 0.75],
        [0.6, 0.8],
        [0.8, 0.7],
        [1.0, 0.5],
        [1.0, 0.15],
        [0.0, 0.15],
    ]


def build_hull(
    silhouette: list[list[float]],
    width_profile: list[list[float]],
    loa: float,
    beam: float,
    height: float,
):
    upper, lower = split_profile(silhouette)
    if not upper:
        upper = [(x, y) for x, y in default_silhouette()]
    if len(lower) < 2:
        lower = [(x, 0.0) for x, _ in reversed(upper)]

    upper = normalize_curve(upper)
    lower = normalize_curve(lower)
    width_curve = normalize_curve(width_profile)

    samples = 70
    ring_segments = 14
    x_samples = [i / float(samples - 1) for i in range(samples)]
    bottom_min = min(y for _, y in lower) if lower else 0.0

    bm = bmesh.new()
    rings = []

    for x_norm in x_samples:
        top = sample_curve(upper, x_norm) * height
        bottom = sample_curve(lower, x_norm) * height
        top -= bottom_min * height
        bottom -= bottom_min * height

        height_local = max(top - bottom, 0.2)
        center_z = (top + bottom) / 2.0

        width_norm = sample_curve(width_curve, x_norm) if width_curve else 1.0
        width_norm = max(min(width_norm, 1.2), 0.15)
        width_local = width_norm * beam

        radius_y = max(width_local / 2.0, 0.1)
        radius_z = max(height_local / 2.0, 0.1)

        ring = []
        for i in range(ring_segments):
            angle = 2.0 * math.pi * (i / ring_segments)
            y = math.cos(angle) * radius_y
            z = math.sin(angle) * radius_z + center_z
            flat_top = top - height_local * 0.04
            if z > flat_top:
                z = top
            ring.append(bm.verts.new((x_norm * loa, y, z)))
        rings.append(ring)

    for i in range(len(rings) - 1):
        ring_a = rings[i]
        ring_b = rings[i + 1]
        for j in range(ring_segments):
            v1 = ring_a[j]
            v2 = ring_a[(j + 1) % ring_segments]
            v3 = ring_b[(j + 1) % ring_segments]
            v4 = ring_b[j]
            try:
                bm.faces.new((v1, v2, v3, v4))
            except ValueError:
                continue

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    boundary_edges = [edge for edge in bm.edges if edge.is_boundary]
    if boundary_edges:
        bmesh.ops.holes_fill(bm, edges=boundary_edges, sides=ring_segments)

    mesh_data = bpy.data.meshes.new("HullMesh")
    bm.to_mesh(mesh_data)
    bm.free()

    obj = bpy.data.objects.new("Hull", mesh_data)
    bpy.context.collection.objects.link(obj)
    for poly in mesh_data.polygons:
        poly.use_smooth = True

    subsurf = obj.modifiers.new(name="Subsurf", type="SUBSURF")
    subsurf.levels = 2
    subsurf.render_levels = 2
    bevel = obj.modifiers.new(name="Bevel", type="BEVEL")
    bevel.width = max(beam * 0.015, 0.03)
    bevel.segments = 2

    return obj


def split_profile(profile: list[list[float]]) -> tuple[list[tuple[float, float]], list[tuple[float, float]]]:
    upper: list[tuple[float, float]] = []
    lower: list[tuple[float, float]] = []
    descending = False
    last_x = None
    for x, y in profile:
        x_val = float(x)
        y_val = float(y)
        if last_x is not None and x_val < last_x - 1e-4:
            descending = True
        if not descending:
            upper.append((x_val, y_val))
        else:
            lower.append((x_val, y_val))
        last_x = x_val
    if lower:
        lower = list(reversed(lower))
    return upper, lower


def normalize_curve(points: list[tuple[float, float]]) -> list[tuple[float, float]]:
    cleaned = [(float(x), float(y)) for x, y in points]
    return sorted(cleaned, key=lambda p: p[0])


def sample_curve(points: list[tuple[float, float]], x: float) -> float:
    if not points:
        return 0.0
    if x <= points[0][0]:
        return points[0][1]
    if x >= points[-1][0]:
        return points[-1][1]
    for i in range(1, len(points)):
        x0, y0 = points[i - 1]
        x1, y1 = points[i]
        if x <= x1:
            span = max(x1 - x0, 1e-6)
            t = (x - x0) / span
            return y0 + t * (y1 - y0)
    return points[-1][1]


def build_superstructure(loa: float, beam: float, hull_height: float, decks: int):
    base_length = loa * 0.5
    base_width = beam * 0.58
    level_height = max(2.0, hull_height * 0.18)
    levels = max(decks - 1, 1)
    objects = []

    for level in range(levels):
        length = base_length * (1.0 - level * 0.08)
        width = base_width * (1.0 - level * 0.09)
        height = level_height
        x_pos = loa * 0.42 + level * (length * 0.02)
        z_pos = hull_height * 0.6 + level * (height * 0.9) + height / 2.0

        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(x_pos, 0.0, z_pos))
        obj = bpy.context.object
        obj.name = f"Superstructure_{level}"
        obj.scale = (length / 2.0, width / 2.0, height / 2.0)

        bevel = obj.modifiers.new(name="Bevel", type="BEVEL")
        bevel.width = max(width * 0.05, 0.06)
        bevel.segments = 4
        subsurf = obj.modifiers.new(name="Subsurf", type="SUBSURF")
        subsurf.levels = 1
        subsurf.render_levels = 1
        objects.append(obj)

    return objects


def add_windows(superstructures, beam: float, hull_height: float) -> None:
    if not superstructures:
        return

    for superstructure in superstructures:
        length = superstructure.scale.x * 2.0
        height = superstructure.scale.z * 2.0
        width = superstructure.scale.y * 2.0
        x_start = superstructure.location.x - length * 0.35
        x_end = superstructure.location.x + length * 0.35
        z_pos = superstructure.location.z + height * 0.05

        for side in (-1.0, 1.0):
            bpy.ops.mesh.primitive_cube_add(size=1.0)
            window = bpy.context.object
            window.name = "WindowStrip"
            window.scale = (length * 0.35, 0.02, height * 0.15)
            window.location = (0.5 * (x_start + x_end), side * (width / 2.0 + 0.02), z_pos)


def add_hull_windows(loa: float, beam: float, hull_height: float) -> None:
    window_radius = max(beam * 0.015, 0.08)
    z_pos = hull_height * 0.35
    y_offset = beam * 0.52
    count = 10

    for i in range(count):
        x_pos = loa * (0.18 + i * (0.62 / max(count - 1, 1)))
        for side in (-1.0, 1.0):
            bpy.ops.mesh.primitive_cylinder_add(radius=window_radius, depth=0.02)
            window = bpy.context.object
            window.name = "HullWindow"
            window.rotation_euler[0] = math.radians(90.0)
            window.location = (x_pos, side * y_offset, z_pos)


def add_basic_lighting() -> None:
    bpy.ops.object.light_add(type="SUN", location=(0.0, -10.0, 10.0))
    sun = bpy.context.object
    sun.data.energy = 3.0

    bpy.ops.object.light_add(type="AREA", location=(10.0, 10.0, 8.0))
    area = bpy.context.object
    area.data.energy = 500.0


def assign_materials(hull, superstructures) -> None:
    hull_mat = make_material(
        name="HullMaterial",
        color=(0.05, 0.2, 0.4),
        metallic=0.1,
        roughness=0.3,
    )
    glass_mat = make_material(
        name="GlassMaterial",
        color=(0.6, 0.8, 1.0),
        metallic=0.0,
        roughness=0.05,
        transmission=0.85,
    )
    super_mat = make_material(
        name="SuperstructureMaterial",
        color=(0.9, 0.9, 0.95),
        metallic=0.05,
        roughness=0.25,
    )

    if hull and hull.data:
        hull.data.materials.append(hull_mat)

    if superstructures:
        for superstructure in superstructures:
            if superstructure.data:
                superstructure.data.materials.append(super_mat)

    for obj in bpy.data.objects:
        if obj.name.startswith("WindowStrip") or obj.name.startswith("HullWindow"):
            if obj.data:
                obj.data.materials.append(glass_mat)


def make_material(
    name: str,
    color: tuple[float, float, float],
    metallic: float,
    roughness: float,
    transmission: float = 0.0,
):
    material = bpy.data.materials.new(name=name)
    material.use_nodes = True
    nodes = material.node_tree.nodes
    bsdf = nodes.get("Principled BSDF")
    if bsdf is None:
        return material

    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Transmission"].default_value = transmission
    return material


def export_glb(output_path: str) -> None:
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.export_scene.gltf(
        filepath=str(output),
        export_format="GLB",
        export_yup=True,
        export_apply=True,
    )


if __name__ == "__main__":
    main()
