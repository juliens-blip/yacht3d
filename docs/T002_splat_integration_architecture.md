# T-002: Web Integration Architecture for Splat/Photogrammetry Assets

## Executive Summary

This document proposes an architecture to integrate Gaussian Splatting (3DGS) and photogrammetry assets into the yacht3d React/Three.js frontend, including interactive hotspots derived from GA (General Arrangement) deck plans.

---

## 1. Technology Selection

### 1.1 Rendering Framework: **Three.js** (Recommended)

**Rationale:** The existing codebase already uses `@react-three/fiber` and `@react-three/drei`. Switching to Babylon.js would require a full rewrite.

### 1.2 Gaussian Splatting Library

| Library | Pros | Cons | Recommendation |
|---------|------|------|----------------|
| **@mkkellogg/gaussian-splats-3d** | MIT, active, Three.js native, WebGL2 | ~300KB bundle | ✅ Primary choice |
| **gsplat.js** | Lightweight, WebGPU support | Less mature | Fallback for WebGPU |
| **Luma AI WebGL viewer** | High quality | Proprietary, no self-host | ❌ Not suitable |

### 1.3 Asset Formats

| Format | Use Case | Tool Chain |
|--------|----------|------------|
| `.splat` / `.ply` | Gaussian Splatting scenes | COLMAP → 3DGS training → export |
| `.glb` | Photogrammetry meshes | Meshroom/Reality Capture → Blender → glTF |
| `.ktx2` | Compressed textures | Basis Universal encoder |

---

## 2. System Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                          FRONTEND (React + R3F)                     │
├─────────────────────────────────────────────────────────────────────┤
│  ┌──────────────┐  ┌──────────────┐  ┌────────────────────────────┐ │
│  │ BoatViewer   │  │ SplatViewer  │  │ HotspotOverlay             │ │
│  │ (GLB mesh)   │  │ (3DGS scene) │  │ (interactive markers)      │ │
│  └──────────────┘  └──────────────┘  └────────────────────────────┘ │
│         │                 │                      │                  │
│         └─────────────────┴──────────────────────┘                  │
│                           │                                         │
│              ┌────────────▼────────────┐                            │
│              │   SceneController       │                            │
│              │ (mode switching,        │                            │
│              │  camera sync, LOD)      │                            │
│              └────────────┬────────────┘                            │
├───────────────────────────┼─────────────────────────────────────────┤
│                           │  REST API                               │
├───────────────────────────▼─────────────────────────────────────────┤
│                        BACKEND (FastAPI)                            │
├─────────────────────────────────────────────────────────────────────┤
│  ┌──────────────┐  ┌──────────────┐  ┌────────────────────────────┐ │
│  │ /api/splats  │  │ /api/hotspots│  │ /api/ga-plans              │ │
│  │ (CRUD splat  │  │ (CRUD spots) │  │ (plan image + annotations) │ │
│  │  assets)     │  │              │  │                            │ │
│  └──────────────┘  └──────────────┘  └────────────────────────────┘ │
├─────────────────────────────────────────────────────────────────────┤
│                         STORAGE                                     │
│  /splats/{boat_id}/   /hotspots/{boat_id}.json   /plans/{boat_id}/ │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 3. Frontend Components

### 3.1 New Component: `SplatViewer.tsx`

```typescript
// frontend/src/components/SplatViewer.tsx
import { useEffect, useRef } from 'react';
import { useThree } from '@react-three/fiber';
import * as GaussianSplats3D from '@mkkellogg/gaussian-splats-3d';

interface SplatViewerProps {
  splatUrl: string;
  onLoad?: () => void;
  onProgress?: (pct: number) => void;
}

export function SplatViewer({ splatUrl, onLoad, onProgress }: SplatViewerProps) {
  const { scene, camera, gl } = useThree();
  const viewerRef = useRef<GaussianSplats3D.Viewer | null>(null);

  useEffect(() => {
    const viewer = new GaussianSplats3D.Viewer({
      threeScene: scene,
      renderer: gl,
      camera: camera,
      useBuiltInControls: false, // Use R3F OrbitControls
      selfDrivenMode: false,
    });

    viewer.addSplatScene(splatUrl, {
      progressiveLoad: true,
      onProgress: (pct) => onProgress?.(pct * 100),
    }).then(() => {
      onLoad?.();
    });

    viewerRef.current = viewer;

    return () => {
      viewer.dispose();
    };
  }, [splatUrl, scene, camera, gl]);

  return null; // Renders directly into R3F scene
}
```

### 3.2 New Component: `HotspotMarker.tsx`

```typescript
// frontend/src/components/HotspotMarker.tsx
import { Html } from '@react-three/drei';
import { Vector3 } from 'three';

export interface Hotspot {
  id: string;
  position: [number, number, number];
  label: string;
  description?: string;
  targetView?: { position: [number, number, number]; lookAt: [number, number, number] };
  linkedDeck?: string;
  linkedRoom?: string;
}

interface HotspotMarkerProps {
  hotspot: Hotspot;
  onClick: (hotspot: Hotspot) => void;
  isActive: boolean;
}

export function HotspotMarker({ hotspot, onClick, isActive }: HotspotMarkerProps) {
  return (
    <group position={new Vector3(...hotspot.position)}>
      <mesh onClick={() => onClick(hotspot)}>
        <sphereGeometry args={[0.15, 16, 16]} />
        <meshBasicMaterial color={isActive ? '#ff6600' : '#00aaff'} />
      </mesh>
      <Html distanceFactor={10} center>
        <div className={`hotspot-label ${isActive ? 'active' : ''}`}>
          {hotspot.label}
        </div>
      </Html>
    </group>
  );
}
```

### 3.3 New Component: `HotspotOverlay.tsx`

```typescript
// frontend/src/components/HotspotOverlay.tsx
import { useHotspots } from '../hooks/useHotspots';
import { HotspotMarker, Hotspot } from './HotspotMarker';

interface Props {
  boatId: string;
  onHotspotClick: (hotspot: Hotspot) => void;
  activeHotspotId?: string;
}

export function HotspotOverlay({ boatId, onHotspotClick, activeHotspotId }: Props) {
  const { hotspots, loading } = useHotspots(boatId);

  if (loading || !hotspots.length) return null;

  return (
    <group name="hotspots">
      {hotspots.map((hs) => (
        <HotspotMarker
          key={hs.id}
          hotspot={hs}
          onClick={onHotspotClick}
          isActive={hs.id === activeHotspotId}
        />
      ))}
    </group>
  );
}
```

### 3.4 Extended `BoatViewer.tsx` with Mode Switching

```typescript
// Add to existing BoatViewer.tsx
type ViewMode = 'wireframe' | 'mesh' | 'splat';

interface ExtendedProps {
  modelUrl: string | null;
  splatUrl: string | null;
  boatId: string;
  viewMode: ViewMode;
}

export function BoatViewer({ modelUrl, splatUrl, boatId, viewMode }: ExtendedProps) {
  const [activeHotspot, setActiveHotspot] = useState<string | null>(null);

  return (
    <Canvas shadows dpr={[1, 2]} camera={{ position: [10, 8, 10], fov: 40 }}>
      <Suspense fallback={<Loader />}>
        {viewMode === 'splat' && splatUrl && <SplatViewer splatUrl={splatUrl} />}
        {viewMode === 'mesh' && modelUrl && <Model url={modelUrl} />}
        {viewMode === 'wireframe' && <PlaceholderWireframe />}
        
        <HotspotOverlay
          boatId={boatId}
          onHotspotClick={(hs) => setActiveHotspot(hs.id)}
          activeHotspotId={activeHotspot}
        />
      </Suspense>
      <OrbitControls />
    </Canvas>
  );
}
```

---

## 4. Hotspot Placement Workflow (from GA Plans)

### 4.1 Workflow Overview

```
┌───────────────┐     ┌────────────────┐     ┌─────────────────┐
│  GA Plan PNG  │────▶│ Admin Editor   │────▶│ hotspots.json   │
│  (2D image)   │     │ (click-to-place)│     │ (3D positions)  │
└───────────────┘     └────────────────┘     └─────────────────┘
        │                     │                       │
        │              2D→3D Transform                │
        │                     │                       ▼
        └─────────────────────┴──────────────▶ 3D Viewer
```

### 4.2 Coordinate Mapping: 2D Plan → 3D Space

```typescript
// frontend/src/utils/planTo3D.ts
interface PlanConfig {
  deckKey: string;          // e.g., 'main_deck'
  imageWidth: number;       // pixels
  imageHeight: number;
  worldOrigin: [number, number, number];  // 3D origin of this deck
  worldScale: number;       // meters per pixel
  yHeight: number;          // Y coordinate (deck height)
}

export function planPointTo3D(
  pixelX: number,
  pixelY: number,
  config: PlanConfig
): [number, number, number] {
  const x = (pixelX - config.imageWidth / 2) * config.worldScale + config.worldOrigin[0];
  const z = (pixelY - config.imageHeight / 2) * config.worldScale + config.worldOrigin[2];
  return [x, config.yHeight, z];
}
```

### 4.3 Admin Editor Component: `HotspotEditor.tsx`

```typescript
// frontend/src/components/admin/HotspotEditor.tsx
interface HotspotEditorProps {
  boatId: string;
  planUrl: string;
  deckKey: string;
  planConfig: PlanConfig;
  onSave: (hotspots: Hotspot[]) => void;
}

export function HotspotEditor({ boatId, planUrl, deckKey, planConfig, onSave }: HotspotEditorProps) {
  const [hotspots, setHotspots] = useState<Hotspot[]>([]);

  const handlePlanClick = (e: React.MouseEvent<HTMLImageElement>) => {
    const rect = e.currentTarget.getBoundingClientRect();
    const pixelX = e.clientX - rect.left;
    const pixelY = e.clientY - rect.top;
    const [x, y, z] = planPointTo3D(pixelX, pixelY, planConfig);

    const newHotspot: Hotspot = {
      id: `hs_${Date.now()}`,
      position: [x, y, z],
      label: `Hotspot ${hotspots.length + 1}`,
      linkedDeck: deckKey,
    };
    setHotspots([...hotspots, newHotspot]);
  };

  return (
    <div className="hotspot-editor">
      <div className="plan-canvas">
        <img src={planUrl} onClick={handlePlanClick} />
        {/* Render 2D markers for existing hotspots */}
      </div>
      <button onClick={() => onSave(hotspots)}>Save Hotspots</button>
    </div>
  );
}
```

---

## 5. Backend API Extensions

### 5.1 New Endpoints

```python
# backend/main.py (additions)

from fastapi import Body
from typing import List
from schemas import Hotspot, SplatAsset

SPLATS_DIR = BASE_DIR / "splats"
HOTSPOTS_DIR = BASE_DIR / "hotspots"

app.mount("/splats", StaticFiles(directory=SPLATS_DIR), name="splats")

@app.get("/api/boat/{boat_id}/splat")
def get_splat_url(boat_id: str) -> dict:
    splat_path = SPLATS_DIR / f"{boat_id}.splat"
    if not splat_path.exists():
        return {"splat_url": None}
    return {"splat_url": f"/splats/{boat_id}.splat"}

@app.get("/api/boat/{boat_id}/hotspots")
def get_hotspots(boat_id: str) -> List[Hotspot]:
    hotspots_file = HOTSPOTS_DIR / f"{boat_id}.json"
    if not hotspots_file.exists():
        return []
    return json.loads(hotspots_file.read_text())

@app.put("/api/boat/{boat_id}/hotspots")
def save_hotspots(boat_id: str, hotspots: List[Hotspot] = Body(...)) -> dict:
    hotspots_file = HOTSPOTS_DIR / f"{boat_id}.json"
    hotspots_file.write_text(json.dumps([h.dict() for h in hotspots], indent=2))
    return {"status": "saved", "count": len(hotspots)}
```

### 5.2 New Schemas

```python
# backend/schemas.py (additions)

class Hotspot(BaseModel):
    id: str
    position: tuple[float, float, float]
    label: str
    description: Optional[str] = None
    target_view: Optional[dict] = None
    linked_deck: Optional[str] = None
    linked_room: Optional[str] = None

class SplatAsset(BaseModel):
    boat_id: str
    splat_url: str
    created_at: datetime
    file_size_mb: float
```

---

## 6. Directory Structure (New Additions)

```
yacht3d/
├── backend/
│   ├── splats/                    # NEW: .splat files
│   │   └── {boat_id}.splat
│   ├── hotspots/                  # NEW: hotspot JSON configs
│   │   └── {boat_id}.json
│   └── services/
│       └── splat_processor.py     # NEW: optional splat validation
│
├── frontend/src/
│   ├── components/
│   │   ├── SplatViewer.tsx        # NEW
│   │   ├── HotspotMarker.tsx      # NEW
│   │   ├── HotspotOverlay.tsx     # NEW
│   │   └── admin/
│   │       └── HotspotEditor.tsx  # NEW
│   ├── hooks/
│   │   ├── useHotspots.ts         # NEW
│   │   └── useSplatAsset.ts       # NEW
│   └── utils/
│       └── planTo3D.ts            # NEW
```

---

## 7. Integration Flow Diagram

```
User uploads brochure PDF
         │
         ▼
┌─────────────────────────┐
│ parse_brochure()        │──▶ Extract GA plan images
└─────────────────────────┘
         │
         ▼
┌─────────────────────────┐     ┌─────────────────────────┐
│ generate_3d_model()     │     │ (External) COLMAP +     │
│ (wireframe GLB)         │     │ 3DGS training pipeline  │
└─────────────────────────┘     │ → .splat file           │
         │                      └─────────────────────────┘
         │                                 │
         ▼                                 ▼
┌─────────────────────────┐     ┌─────────────────────────┐
│ BoatViewer (mesh mode)  │◀───▶│ SplatViewer (splat mode)│
└─────────────────────────┘     └─────────────────────────┘
         │                                 │
         └─────────────┬───────────────────┘
                       ▼
              ┌─────────────────────────┐
              │ HotspotOverlay          │
              │ (clickable 3D markers)  │
              └─────────────────────────┘
                       │
         ┌─────────────┴─────────────┐
         ▼                           ▼
┌─────────────────┐       ┌─────────────────────────┐
│ Fly-to camera   │       │ Show deck plan overlay  │
│ animation       │       │ (linked room highlight) │
└─────────────────┘       └─────────────────────────┘
```

---

## 8. Performance Considerations

| Concern | Mitigation |
|---------|------------|
| Large .splat files (50-200MB) | Progressive loading, LOD, gzip compression |
| Mobile WebGL limits | Fallback to mesh-only mode if WebGL2 unavailable |
| Hotspot clutter | Distance-based visibility culling, cluster markers |
| Memory pressure | Dispose splat viewer on mode switch |

---

## 9. Implementation Phases

### Phase 1 (MVP)
- [ ] Add `SplatViewer` component with basic loading
- [ ] Static hotspots from JSON file
- [ ] Mode toggle button (mesh ↔ splat)

### Phase 2 (Interactive)
- [ ] `HotspotEditor` admin tool for GA plan annotation
- [ ] 2D→3D coordinate mapping utility
- [ ] Camera fly-to animation on hotspot click

### Phase 3 (Polish)
- [ ] Progressive splat loading with progress bar
- [ ] Hotspot clustering for dense areas
- [ ] Mobile fallback detection

---

## 10. Dependencies to Add

```json
// frontend/package.json
{
  "dependencies": {
    "@mkkellogg/gaussian-splats-3d": "^0.4.0"
  }
}
```

---

## 11. Open Questions for T-001 (Claude)

1. What is the recommended image count/resolution for viable 3DGS from brochure photos?
2. Are there free cloud services for COLMAP → 3DGS training, or must it be self-hosted?
3. What fallback mesh format should we use if splat generation fails?

---

*Document prepared by AMP (w4) for yacht3d multi-LLM orchestration.*
