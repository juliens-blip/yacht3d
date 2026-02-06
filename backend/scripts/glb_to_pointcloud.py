"""Generate a simple PLY point cloud from a GLB mesh for splat viewer testing."""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import trimesh


def load_meshes(path: Path) -> list[trimesh.Trimesh]:
    scene = trimesh.load(path, force='scene')
    if isinstance(scene, trimesh.Trimesh):
        return [scene]
    meshes = []
    for geom in scene.geometry.values():
        if isinstance(geom, trimesh.Trimesh):
            meshes.append(geom)
    return meshes


def sample_points(meshes: list[trimesh.Trimesh], total: int) -> np.ndarray:
    if not meshes:
        return np.zeros((0, 3))
    areas = np.array([m.area for m in meshes], dtype=float)
    if areas.sum() == 0:
        areas = np.ones(len(meshes))
    weights = areas / areas.sum()
    points = []
    remaining = total
    for mesh, weight in zip(meshes, weights):
        count = max(1, int(total * weight))
        remaining -= count
        pts, _ = trimesh.sample.sample_surface(mesh, count)
        points.append(pts)
    if remaining > 0:
        pts, _ = trimesh.sample.sample_surface(meshes[0], remaining)
        points.append(pts)
    return np.vstack(points)


def write_ply(path: Path, points: np.ndarray, color: tuple[int, int, int]) -> None:
    header = [
        "ply",
        "format ascii 1.0",
        f"element vertex {len(points)}",
        "property float x",
        "property float y",
        "property float z",
        "property uchar red",
        "property uchar green",
        "property uchar blue",
        "end_header",
    ]
    with path.open("w", encoding="utf-8") as handle:
        handle.write("\n".join(header) + "\n")
        for x, y, z in points:
            handle.write(f"{x:.6f} {y:.6f} {z:.6f} {color[0]} {color[1]} {color[2]}\n")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input_glb", type=Path)
    parser.add_argument("output_ply", type=Path)
    parser.add_argument("--points", type=int, default=2000)
    parser.add_argument("--color", type=int, nargs=3, default=(200, 200, 200))
    args = parser.parse_args()

    meshes = load_meshes(args.input_glb)
    pts = sample_points(meshes, args.points)
    write_ply(args.output_ply, pts, tuple(args.color))
    print(f"Wrote {len(pts)} points to {args.output_ply}")


if __name__ == "__main__":
    main()
