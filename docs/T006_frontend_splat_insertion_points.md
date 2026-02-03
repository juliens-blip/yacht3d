# T-006: Frontend Splat Viewer Integration Plan

## Current 3D Viewer Stack

**Technology Stack:**
- **Framework:** React 19.2.0 + TypeScript
- **3D Engine:** Three.js 0.182.0
- **React Wrapper:** @react-three/fiber 9.5.0
- **Helpers:** @react-three/drei 10.7.7 (OrbitControls, useGLTF, Stage, Environment)
- **Postprocessing:** @react-three/postprocessing 3.0.4
- **Build:** Vite 7.2.4

**Current Architecture:**
- Main viewer: [BoatViewer.tsx](file:///mnt/c/Users/beatr/yacht3d/frontend/src/components/BoatViewer.tsx)
  - Canvas setup with shadows, fog, lighting
  - GLB model loader via `useGLTF(url)`
  - `Stage` component for environment + shadows
  - `OrbitControls` for camera interaction
  - Wireframe placeholder when no model loaded
  - Material enhancement (PBR, shadows, normals) via scene traverse

## Insertion Points for Splat Viewer

### 1. New Component: `SplatViewer.tsx` (L104-L150 in BoatViewer.tsx)
**Location:** `frontend/src/components/SplatViewer.tsx`

**Purpose:** Dedicated component for Gaussian Splat rendering

**Stack Choice (from T-002 recommendation):**
- **@mkkellogg/gaussian-splats-3d** (MIT, Three.js native)

**Props Interface:**
```typescript
interface SplatViewerProps {
  splatUrl: string | null;
  hotspots?: Hotspot[];
}
```

**Integration Pattern:**
- Clone `BoatViewer.tsx` structure
- Replace `useGLTF` with splat loader
- Replace `<Model>` with `<SplatPrimitive>`
- Keep same `Canvas`, `OrbitControls`, `Environment` setup

### 2. Conditional Viewer Toggle in `App.tsx`
**Location:** [App.tsx L68-L71](file:///mnt/c/Users/beatr/yacht3d/frontend/src/App.tsx#L68-L71)

**Current:**
```tsx
<BoatViewer modelUrl={modelUrl} />
```

**Updated:**
```tsx
{viewMode === 'model' ? (
  <BoatViewer modelUrl={modelUrl} />
) : (
  <SplatViewer splatUrl={splatUrl} hotspots={hotspots} />
)}
```

**New State:**
```typescript
const [viewMode, setViewMode] = useState<'model' | 'splat'>('model');
const [splatUrl, setSplatUrl] = useState<string | null>(null);
const [hotspots, setHotspots] = useState<Hotspot[]>([]);
```

### 3. Type Extension: `boat.ts`
**Location:** [types/boat.ts](file:///mnt/c/Users/beatr/yacht3d/frontend/src/types/boat.ts)

**Add:**
```typescript
export interface Hotspot {
  id: string;
  position: [number, number, number]; // 3D coords
  label: string;
  description?: string;
  plan_ref?: { deck: string; x: number; y: number }; // 2D GA plan link
}

export interface BoatResponse {
  // ... existing fields
  splat_url?: string | null;
  hotspots?: Hotspot[];
}
```

### 4. UI Toggle Component
**Location:** `frontend/src/components/ViewModeToggle.tsx` (new)

**Purpose:** Button to switch between `model` and `splat` views

**Placement:** Above viewer in [App.tsx L69](file:///mnt/c/Users/beatr/yacht3d/frontend/src/App.tsx#L69)

```tsx
<ViewModeToggle 
  mode={viewMode} 
  onModeChange={setViewMode}
  hasSplat={!!splatUrl}
/>
```

## Hotspot Overlay System

### 5. HotspotOverlay Component
**Location:** `frontend/src/components/HotspotOverlay.tsx` (new)

**Tech Stack:**
- `<Html>` from `@react-three/drei` for DOM overlays in 3D space
- CSS positioning for 2D coordinate mapping

**Two Modes:**

**A) 3D Splat Mode:**
```tsx
{hotspots.map(h => (
  <Html position={h.position} key={h.id}>
    <HotspotMarker {...h} />
  </Html>
))}
```

**B) 2D GA Plan Mode (future):**
- Render DOM overlay on plan image
- Use `plan_ref.{x,y}` for absolute positioning
- Click → pan camera to `hotspot.position` in 3D view

### 6. Backend API Integration Points
**Location:** `frontend/src/api/boatApi.ts`

**New Endpoints:**
```typescript
export async function getSplatData(boatId: string) {
  return fetch(`${API_URL}/boat/${boatId}/splat`).then(r => r.json());
}

export async function getHotspots(boatId: string) {
  return fetch(`${API_URL}/boat/${boatId}/hotspots`).then(r => r.json());
}
```

**Fetch in App.tsx `useEffect`:**
```typescript
const [splatData, hotspotData] = await Promise.all([
  getSplatData(boatId),
  getHotspots(boatId)
]);
setSplatUrl(splatData.splat_url);
setHotspots(hotspotData.hotspots);
```

## Minimal Integration Steps

1. **Install splat library:** `npm install @mkkellogg/gaussian-splats-3d`
2. **Extend types:** Add `Hotspot`, `splat_url` to [boat.ts](file:///mnt/c/Users/beatr/yacht3d/frontend/src/types/boat.ts)
3. **Create `SplatViewer.tsx`:** Clone `BoatViewer`, swap loader
4. **Create `HotspotOverlay.tsx`:** Drei `<Html>` wrapper for markers
5. **Create `ViewModeToggle.tsx`:** Simple button component
6. **Update `App.tsx`:** Add state, toggle, conditional render
7. **Update `boatApi.ts`:** Add splat/hotspot fetch functions
8. **CSS:** Clone `BoatViewer.css` styles for splat viewer

## Files to Modify/Create

**Modify:**
- [frontend/src/types/boat.ts](file:///mnt/c/Users/beatr/yacht3d/frontend/src/types/boat.ts) (L18-L23: add splat/hotspot fields)
- [frontend/src/App.tsx](file:///mnt/c/Users/beatr/yacht3d/frontend/src/App.tsx) (L14-L16: new state; L68-L71: toggle render)
- [frontend/src/api/boatApi.ts](file:///mnt/c/Users/beatr/yacht3d/frontend/src/api/boatApi.ts) (add 2 fetch functions)
- `frontend/package.json` (add @mkkellogg/gaussian-splats-3d)

**Create:**
- `frontend/src/components/SplatViewer.tsx`
- `frontend/src/components/HotspotOverlay.tsx`
- `frontend/src/components/ViewModeToggle.tsx`
- `frontend/src/components/SplatViewer.css`

## Notes

- Current stack (React Three Fiber + Drei) is ideal for splat integration
- No breaking changes to existing GLB workflow
- Hotspot system ready for future 2D↔3D navigation feature
- Splat viewer can reuse existing camera/lighting setup from `BoatViewer`
