# Generate Splat PLY from GLB (Local)

This helper converts the generated GLB model into a PLY point cloud suitable for the splat viewer.

## Command

```bash
# Windows venv
C:\Users\beatr\yacht3d\.venv-win\Scripts\python.exe C:\Users\beatr\yacht3d\backend\scripts\glb_to_pointcloud.py \
  C:\Users\beatr\yacht3d\backend\storage\models\boat_<id>.glb \
  C:\Users\beatr\yacht3d\backend\storage\splats\boat_<id>.ply \
  --points 2000
```

## E2E upload

```bash
C:\Users\beatr\yacht3d\.venv-win\Scripts\python.exe C:\Users\beatr\yacht3d\backend\tests\run_e2e_splat_from_glb.py
```

## Notes
- PLY uses uniform color by default (RGB 200,200,200).
- GaussianSplats3D supports `.ply` (Advanced renderer).
- Drei `<Splat>` supports `.splat` only.
