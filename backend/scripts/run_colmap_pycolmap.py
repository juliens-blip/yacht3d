#!/usr/bin/env python3
"""Run COLMAP via pycolmap bindings (avoids GUI issues)"""

import pycolmap
from pathlib import Path
import sys

def main():
    base_path = Path(r"C:\Users\beatr\yacht3d\backend\storage\nerfstudio")
    db_path = base_path / "colmap" / "database.db"
    img_path = base_path / "images"
    sparse_path = base_path / "colmap" / "sparse"

    # Remove old db
    db_path.unlink(missing_ok=True)
    sparse_path.mkdir(parents=True, exist_ok=True)

    num_images = len(list(img_path.glob("*.png")))
    print(f"Images: {num_images} files in {img_path}")

    if num_images == 0:
        print("ERROR: No images found!")
        sys.exit(1)

    print("Step 1: Feature extraction...")
    pycolmap.extract_features(
        str(db_path),
        str(img_path),
        camera_model="OPENCV",
        camera_mode=pycolmap.CameraMode.SINGLE
    )
    print(f"  Database size: {db_path.stat().st_size / 1024:.1f} KB")

    print("Step 2: Feature matching...")
    pycolmap.match_exhaustive(str(db_path))
    print(f"  Database size: {db_path.stat().st_size / 1024:.1f} KB")

    print("Step 3: Sparse reconstruction (mapping)...")
    maps = pycolmap.incremental_mapping(str(db_path), str(img_path), str(sparse_path))
    print(f"  Reconstructed {len(maps)} model(s)")

    if maps:
        for idx, rec in maps.items():
            print(f"  Model {idx}: {rec.num_images()} images, {rec.num_points3D()} points")

    print("\nDone! Output in:", sparse_path)

if __name__ == "__main__":
    main()
