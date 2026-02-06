# Video -> Gaussian Splat (Local)

This is the highest‑quality path for realistic scenes from a video tour.

## 1) Extract frames (already automated)
PowerShell:
```powershell
.\scripts\run-video-splat.ps1 -ProjectRoot "C:\Users\beatr\yacht3d" -VideoPath "C:\Users\beatr\Downloads\Miss Candy BF.mov" -Every 10
```
This writes frames into:
`backend/storage/splat_frames/video`

## 2) Install nerfstudio (one‑time)
Nerfstudio requires C++ build tools on Windows.

Minimal steps:
1. Install “Visual Studio Build Tools” with **Desktop development with C++**.
2. Then:
```powershell
C:\Users\beatr\yacht3d\.venv-win\Scripts\python.exe -m pip install nerfstudio
```

If install fails with `fpsample`, it is almost always missing C++ build tools.
Common error:
```
no such file or directory: 'nmake'
CMAKE_CXX_COMPILER not set
```
Fix: install **Desktop development with C++** in Visual Studio Build Tools.

## 3) Process video and train splat
Once nerfstudio is installed, the script will process the video automatically and print the train command:
```powershell
.\scripts\run-video-splat.ps1 -ProjectRoot "C:\Users\beatr\yacht3d" -VideoPath "C:\Users\beatr\Downloads\Miss Candy BF.mov"
```

It runs:
```
ns-process-data video --data <video> --output-dir backend/storage/nerfstudio
ns-train splatfacto --data backend/storage/nerfstudio
```

## 4) Export a splat and use it in the app
After training, export a `.splat` (or `.ply`) and upload it in the app.

The frontend already supports:
- `Upload Splat`
- `Drei` and `Gaussian` renderers

## 5) If you prefer a no‑install path
Use Postshot or Luma to generate `.splat`, then upload it through the app.
