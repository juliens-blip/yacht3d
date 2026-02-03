# T-012: @mkkellogg/gaussian-splats-3d Integration Guide for R3F

## Executive Summary

Integration of `@mkkellogg/gaussian-splats-3d` with React Three Fiber in yacht3d repo requires:
1. **Install:** `cd frontend && npm install @mkkellogg/gaussian-splats-3d`
2. **COOP/COEP headers** in vite.config.ts (required for worker threads)
3. **R3F integration pattern:** Manual wiring via `useThree()` + `useEffect()`
4. **Known pitfall:** Quaternion/rotation issues in R3F (#274)

**Alternative:** Drei `<Splat>` component (zero install, simpler, but less performant).

---

## Option A: @mkkellogg/gaussian-splats-3d (Advanced Path)

### 1. Installation

```bash
cd frontend
npm install @mkkellogg/gaussian-splats-3d
```

**Package size:** ~200KB  
**License:** MIT  
**Formats supported:** `.ply`, `.splat`, `.ksplat`

### 2. COOP/COEP Headers Configuration

**WHY REQUIRED:** The library uses Web Workers with `SharedArrayBuffer` for GPU-accelerated splat sorting. This requires cross-origin isolation.

**UPDATE:** [vite.config.ts](file:///mnt/c/Users/beatr/yacht3d/frontend/vite.config.ts)

```typescript
// vite.config.ts
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  optimizeDeps: {
    include: [
      'three',
      '@react-three/fiber',
      '@react-three/drei',
      '@mkkellogg/gaussian-splats-3d', // ADD THIS
      // ... existing deps
    ],
  },
  server: {
    // ADD THESE HEADERS FOR WORKER SUPPORT
    headers: {
      'Cross-Origin-Embedder-Policy': 'require-corp',
      'Cross-Origin-Opener-Policy': 'same-origin',
    },
    warmup: {
      clientFiles: ['./src/components/BoatViewer.tsx'],
    },
  },
})
```

**⚠️ IMPORTANT:** These headers apply to **development server only**. For production, configure your hosting provider:
- **Vercel:** Add to `vercel.json`
- **Netlify:** Add to `netlify.toml` or `_headers` file
- **Nginx:** Add to server block config
- **Apache:** Add to `.htaccess`

### 3. React Three Fiber Integration Pattern

**CHALLENGE:** `@mkkellogg/gaussian-splats-3d` is designed for vanilla Three.js, not R3F. It needs manual wiring.

**SplatViewer.tsx Implementation:**

```typescript
import { useEffect, useRef } from 'react';
import { Canvas, useThree } from '@react-three/fiber';
import { OrbitControls, Environment } from '@react-three/drei';
import * as GaussianSplats3D from '@mkkellogg/gaussian-splats-3d';
import type { Viewer } from '@mkkellogg/gaussian-splats-3d';

interface SplatSceneProps {
  src: string;
  onLoad?: () => void;
}

// Inner component that accesses R3F context
function SplatScene({ src, onLoad }: SplatSceneProps) {
  const { scene, renderer, camera } = useThree();
  const viewerRef = useRef<Viewer | null>(null);

  useEffect(() => {
    // Create viewer in "DropIn" mode (integrates with existing Three.js scene)
    const viewer = new GaussianSplats3D.DropInViewer({
      gpuAcceleratedSort: true,        // Enable GPU sorting for performance
      sharedMemoryForWorkers: true,    // Requires COOP/COEP headers
      halfPrecisionCovariancesOnGPU: true, // Memory optimization
      integerBasedSort: false,         // Use float-based sort (more accurate)
      dynamicScene: false,             // Static scene (no splat animations)
      webXRMode: 'None',               // No VR support needed
      renderMode: 'OnChange',          // Render only when camera moves
    });

    // Add splat scene file
    viewer.addSplatScene(src, {
      showLoadingUI: false,            // We'll handle loading state in React
      progressiveLoad: true,           // Load incrementally for large files
      rotation: [0, 0, 0, 1],          // Quaternion [x, y, z, w]
      position: [0, 0, 0],             // Initial position
      scale: [1, 1, 1],                // Initial scale
    })
    .then(() => {
      // Splat scene loaded successfully
      if (onLoad) onLoad();
    })
    .catch((err) => {
      console.error('Failed to load splat scene:', err);
    });

    // Add viewer to Three.js scene
    scene.add(viewer);
    viewerRef.current = viewer;

    // Cleanup on unmount
    return () => {
      if (viewerRef.current) {
        viewer.dispose(); // Release GPU resources
        scene.remove(viewer);
        viewerRef.current = null;
      }
    };
  }, [src, scene, renderer, camera, onLoad]);

  return null; // No JSX rendering (viewer manages its own Three.js objects)
}

// Main component with Canvas wrapper
export function SplatViewer({ splatUrl }: { splatUrl: string | null }) {
  if (!splatUrl) {
    return (
      <div className="boat-viewer">
        <div className="viewer-overlay">
          <p>No splat scene available</p>
        </div>
      </div>
    );
  }

  return (
    <div className="boat-viewer realistic-style">
      <Canvas shadows dpr={[1, 2]} camera={{ position: [10, 8, 10], fov: 40 }}>
        <fog attach="fog" args={['#f0f0f0', 10, 50]} />
        <Environment preset="city" />
        <SplatScene src={splatUrl} />
        <OrbitControls makeDefault />
      </Canvas>
    </div>
  );
}
```

### 4. Known Pitfalls & Workarounds

#### Pitfall #1: Quaternion Rotation Issues (Issue #274)

**Problem:** R3F uses Euler angles for rotation props, but GaussianSplats3D expects quaternions. Direct conversion can cause gimbal lock or unexpected behavior.

**Workaround:**
```typescript
import * as THREE from 'three';

// Convert Euler to Quaternion for splat scene
const euler = new THREE.Euler(0, Math.PI / 2, 0); // 90° Y-axis rotation
const quat = new THREE.Quaternion().setFromEuler(euler);

viewer.addSplatScene(src, {
  rotation: [quat.x, quat.y, quat.z, quat.w], // Pass as array
});
```

#### Pitfall #2: Memory Leaks

**Problem:** Splat scenes are large (50-200MB). Not disposing properly causes memory buildup.

**Solution:** Always call `viewer.dispose()` in cleanup:
```typescript
useEffect(() => {
  // ... viewer setup
  return () => {
    viewer.dispose(); // CRITICAL: Releases GPU buffers + worker threads
    scene.remove(viewer);
  };
}, [src]);
```

#### Pitfall #3: COOP/COEP Headers Not Set

**Symptom:** Error in console: `SharedArrayBuffer is not defined` or worker fails to initialize.

**Diagnosis:**
```bash
# Check headers in browser DevTools > Network > Response Headers
Cross-Origin-Embedder-Policy: require-corp
Cross-Origin-Opener-Policy: same-origin
```

**Fix:** See section 2 above.

#### Pitfall #4: Slow Sorting Performance

**Problem:** CPU-based sorting causes lag on large splat scenes (>1M splats).

**Solution:** Enable GPU sorting (already in code above):
```typescript
new GaussianSplats3D.DropInViewer({
  gpuAcceleratedSort: true, // Offloads to GPU
  halfPrecisionCovariancesOnGPU: true, // Reduces memory
});
```

#### Pitfall #5: File Format Confusion

**Supported Formats:**
- `.ply` – Standard Gaussian splatting output (uncompressed, 100-500MB)
- `.splat` – Antimatter15 format (compressed, 20-50MB) ✅ RECOMMENDED
- `.ksplat` – GaussianSplats3D compressed format (5-20MB, best performance)

**Conversion:**
```bash
# Convert .ply to .splat using library CLI (if available)
# OR use SuperSplat editor: https://playcanvas.com/supersplat/editor
```

#### Pitfall #6: OrbitControls Conflicts

**Problem:** Both R3F's `<OrbitControls>` and GaussianSplats3D manage camera. Can cause double-rotation.

**Solution:** Use R3F controls only:
```tsx
// CORRECT: R3F controls manage camera
<OrbitControls makeDefault />
<SplatScene src={url} />

// WRONG: Don't enable controls in DropInViewer options
```

---

## Option B: Drei `<Splat>` (Simple Path)

**Pros:**
- Already installed (`@react-three/drei@^10.7.7`)
- Zero config (no COOP/COEP headers)
- Native R3F component (position/rotation/scale props work normally)

**Cons:**
- Based on older antimatter15 backend (unmaintained)
- No `.ksplat` support
- Slower performance (CPU-only sorting)
- No VR support

**Usage:**
```tsx
import { Splat } from '@react-three/drei';

function SplatViewer({ splatUrl }: { splatUrl: string | null }) {
  return (
    <Canvas>
      <Splat 
        src={splatUrl} 
        scale={1} 
        position={[0, 0, 0]} 
        rotation={[0, Math.PI / 2, 0]} // Euler angles work directly
      />
      <OrbitControls />
    </Canvas>
  );
}
```

---

## Recommendation for yacht3d

### Phase 1: MVP (Use Drei `<Splat>`)
- **Goal:** Get splat viewer working quickly for demo
- **Approach:** Use Drei `<Splat>` (zero friction, no COOP/COEP)
- **Limitation:** Accept slower performance for now

### Phase 2: Production (Upgrade to GaussianSplats3D)
- **Trigger:** If performance is inadequate OR `.ksplat` support needed
- **Required:** Add COOP/COEP headers + manual R3F wiring
- **Benefit:** 3-5x faster sorting, VR support, better memory usage

---

## Integration Checklist

- [ ] Install: `npm install @mkkellogg/gaussian-splats-3d`
- [ ] Add COOP/COEP headers to [vite.config.ts](file:///mnt/c/Users/beatr/yacht3d/frontend/vite.config.ts)
- [ ] Add package to `optimizeDeps.include` array
- [ ] Create `SplatViewer.tsx` with `useThree()` hook pattern
- [ ] Test with sample `.splat` file from [HuggingFace splat-data](https://huggingface.co/cakewalk/splat-data)
- [ ] Verify headers in browser DevTools (Network tab)
- [ ] Implement `viewer.dispose()` cleanup
- [ ] Add loading state UI (progressive load callback)
- [ ] Test quaternion rotation alignment
- [ ] Configure production hosting headers

---

## Backend API Requirements

### Splat File Storage

**Extend:** [backend/storage.py](file:///mnt/c/Users/beatr/yacht3d/backend/storage.py)

```python
SPLAT_DIR = Path("data/splats")
SPLAT_DIR.mkdir(parents=True, exist_ok=True)

def save_splat_file(boat_id: str, splat_bytes: bytes) -> str:
    splat_path = SPLAT_DIR / f"{boat_id}.splat"
    splat_path.write_bytes(splat_bytes)
    return f"/assets/splats/{boat_id}.splat"
```

### API Endpoint

**Add to:** [backend/main.py](file:///mnt/c/Users/beatr/yacht3d/backend/main.py)

```python
@app.get("/assets/splats/{filename}")
async def serve_splat(filename: str):
    splat_path = SPLAT_DIR / filename
    if not splat_path.exists():
        raise HTTPException(status_code=404)
    return FileResponse(
        splat_path, 
        media_type="application/octet-stream",
        headers={
            "Cross-Origin-Embedder-Policy": "require-corp", # Required for workers
            "Cross-Origin-Resource-Policy": "cross-origin",
        }
    )
```

---

## File Format Best Practices

| Format | Size | Quality | Compatibility | Use Case |
|--------|------|---------|---------------|----------|
| `.ply` | 500MB | Original | Universal | Archive/source |
| `.splat` | 50MB | Good | Drei + GS3D | **Production** ✅ |
| `.ksplat` | 10MB | Best | GS3D only | Advanced/VR |

**Recommendation:** Store `.ply` on server, serve `.splat` to frontend.

---

## Production Hosting Configuration Examples

### Vercel (`vercel.json`)
```json
{
  "headers": [
    {
      "source": "/(.*)",
      "headers": [
        { "key": "Cross-Origin-Embedder-Policy", "value": "require-corp" },
        { "key": "Cross-Origin-Opener-Policy", "value": "same-origin" }
      ]
    }
  ]
}
```

### Netlify (`netlify.toml`)
```toml
[[headers]]
  for = "/*"
  [headers.values]
    Cross-Origin-Embedder-Policy = "require-corp"
    Cross-Origin-Opener-Policy = "same-origin"
```

### Nginx
```nginx
add_header Cross-Origin-Embedder-Policy "require-corp";
add_header Cross-Origin-Opener-Policy "same-origin";
```

---

## References

- **Library GitHub:** https://github.com/mkkellogg/GaussianSplats3D
- **Issue #274 (R3F quaternion):** https://github.com/mkkellogg/GaussianSplats3D/issues/274
- **COOP/COEP Explainer:** https://web.dev/coop-coep/
- **Drei Splat Component:** https://github.com/pmndrs/drei#splat
- **Sample `.splat` files:** https://huggingface.co/cakewalk/splat-data

---

## Summary

**@mkkellogg/gaussian-splats-3d** is the most performant option for yacht3d but requires:
1. COOP/COEP headers (dev + prod)
2. Manual R3F integration via `useThree()`
3. Careful cleanup (`viewer.dispose()`)
4. Quaternion rotation handling

**Drei `<Splat>`** is simpler but slower—good for MVP, upgrade later if needed.

**Recommended path:** Start with **Drei** for T-009/T-010 implementation, document upgrade path to **GaussianSplats3D** for future optimization (T-013).
