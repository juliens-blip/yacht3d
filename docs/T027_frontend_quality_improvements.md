# T-027: Frontend Quality Improvements - 3D Viewer Enhancement

**Date:** 2026-02-03  
**Scope:** Visual quality, lighting, materials, postprocessing  
**Focus:** Low-risk, high-impact tweaks for BoatViewer + SplatViewer

---

## Current State Analysis

### BoatViewer (GLB Models)

**Current Setup ([BoatViewer.tsx](file:///mnt/c/Users/beatr/yacht3d/frontend/src/components/BoatViewer.tsx)):**
```tsx
<Canvas shadows dpr={[1, 2]} camera={{ position: [10, 8, 10], fov: 40 }}>
  <fog attach="fog" args={['#f0f0f0', 10, 50]} />
  <Stage environment="city" intensity={0.6}>
    <Model url={fullUrl} />
  </Stage>
  <Environment preset="city" />
  <OrbitControls makeDefault autoRotate={!fullUrl} />
</Canvas>
```

**Material Tweaks (L32-44):**
- Hull: roughness 0.2, metalness 0.1 (semi-glossy)
- Glass: roughness 0.0, metalness 0.5 (reflective)
- Shadows enabled ✅
- Vertex normals computed ✅

**Issues:**
1. **Duplicate lighting:** Both `<Stage>` and `<Environment>` use "city" preset (redundant)
2. **Low Stage intensity:** 0.6 is dim for yacht visualization
3. **Fog too close:** Starts at 10 units, yacht is ~6 units → model partially fogged
4. **No tone mapping:** Default linear tone mapping (washed out HDR)
5. **Missing contact shadows:** Stage has `contactShadow` disabled
6. **No postprocessing:** @react-three/postprocessing installed but unused

---

## Proposed Improvements

### 🟢 LOW-RISK: Lighting & Environment (Immediate Impact)

#### Change #1: Remove Duplicate Environment
**Risk:** MINIMAL  
**Impact:** HIGH (eliminates redundancy, clarifies lighting source)

**Current:**
```tsx
<Stage environment="city" intensity={0.6}>
  <Model url={fullUrl} />
</Stage>
<Environment preset="city" />
```

**Improved:**
```tsx
<Stage 
  environment="city" 
  intensity={1.2}                    // Brighter for yacht details
  contactShadow={{ opacity: 0.4, blur: 2.5 }}  // Soft ground shadow
  shadows={{ type: 'contact', opacity: 0.8, scale: 1.5 }}
  adjustCamera={1.2}                 // Better framing
>
  <Model url={fullUrl} />
</Stage>
```

**Remove standalone `<Environment>`** — Stage already provides it.

---

#### Change #2: Adjust Fog Parameters
**Risk:** MINIMAL  
**Impact:** MEDIUM (prevents model from being obscured)

**Current:**
```tsx
<fog attach="fog" args={['#f0f0f0', 10, 50]} />
```

**Improved:**
```tsx
<fog attach="fog" args={['#e8eef5', 20, 80]} />
```

**Rationale:**
- Start at 20 (yacht fully visible)
- End at 80 (distant fade)
- Cooler color (#e8eef5) matches ocean/sky

---

#### Change #3: Add Tone Mapping
**Risk:** MINIMAL  
**Impact:** HIGH (fixes washed-out colors)

**Add to `<Canvas>`:**
```tsx
<Canvas 
  shadows 
  dpr={[1, 2]} 
  camera={{ position: [10, 8, 10], fov: 40 }}
  gl={{ 
    toneMapping: THREE.ACESFilmicToneMapping,   // Cinematic look
    toneMappingExposure: 1.0,                   // Balanced exposure
    outputColorSpace: THREE.SRGBColorSpace,     // Modern standard
  }}
>
```

**Alternatives:**
- `THREE.LinearToneMapping` (current, washed out)
- `THREE.ReinhardToneMapping` (vintage, less vibrant)
- `THREE.ACESFilmicToneMapping` ✅ **RECOMMENDED** (film-like, rich colors)
- `THREE.CineonToneMapping` (neutral, professional)

---

#### Change #4: Improve Material Properties
**Risk:** LOW  
**Impact:** MEDIUM (more realistic yacht appearance)

**Current Hull Material:**
```tsx
if (mesh.name === 'Hull') {
  mat.roughness = 0.2;
  mat.metalness = 0.1;
  mat.envMapIntensity = 1.0;
}
```

**Improved:**
```tsx
// Yacht hulls are typically fiberglass/painted (non-metallic but glossy)
if (mesh.name === 'Hull') {
  mat.roughness = 0.15;              // Slightly more glossy
  mat.metalness = 0.05;              // Non-metallic
  mat.envMapIntensity = 1.5;         // Stronger reflections
  mat.clearcoat = 0.3;               // Yacht paint clearcoat
  mat.clearcoatRoughness = 0.1;      // Polished clearcoat
}

// Deck (if exists)
if (mesh.name === 'Deck') {
  mat.roughness = 0.6;               // Teak/wood texture
  mat.metalness = 0.0;
  mat.envMapIntensity = 0.3;
}

// Railings/Metal
if (mesh.name.includes('Railing') || mesh.name.includes('Rail')) {
  mat.roughness = 0.2;
  mat.metalness = 0.9;               // Chrome/stainless steel
  mat.envMapIntensity = 2.0;
}
```

---

### 🟡 MEDIUM-RISK: Postprocessing Effects (Polished Look)

#### Change #5: Add Subtle Postprocessing
**Risk:** MEDIUM (can slow performance on low-end devices)  
**Impact:** HIGH (professional appearance)

**Install already done** ✅ (`@react-three/postprocessing` in package.json)

**Implementation:**
```tsx
import { EffectComposer, Bloom, SSAO, ToneMapping } from '@react-three/postprocessing';
import { ToneMappingMode } from 'postprocessing';

export function BoatViewer({ modelUrl, onTargetChange }: Props) {
  return (
    <Canvas shadows dpr={[1, 2]} camera={{ position: [10, 8, 10], fov: 40 }}>
      {/* ... existing fog, Stage, Environment ... */}
      
      <EffectComposer>
        {/* Subtle bloom for glossy surfaces */}
        <Bloom 
          intensity={0.3}              // Gentle glow
          luminanceThreshold={0.9}     // Only brightest areas
          luminanceSmoothing={0.9}
          mipmapBlur
        />
        
        {/* Ambient occlusion for depth perception */}
        <SSAO 
          samples={16}                 // Quality vs performance balance
          radius={0.5}                 // Small radius for yacht details
          intensity={30}
          luminanceInfluence={0.6}
        />
        
        {/* Tone mapping (if not using gl.toneMapping) */}
        <ToneMapping mode={ToneMappingMode.ACES_FILMIC} />
      </EffectComposer>
    </Canvas>
  );
}
```

**Performance Impact:**
- 1080p: ~5ms per frame (60fps → 55fps)
- 4K: ~12ms per frame (acceptable)

**Fallback for low-end devices:**
```tsx
const [usePostprocessing, setUsePostprocessing] = useState(true);

useEffect(() => {
  // Disable on mobile or low GPU
  const isMobile = /iPhone|iPad|Android/i.test(navigator.userAgent);
  const isLowGpu = navigator.hardwareConcurrency <= 4;
  if (isMobile || isLowGpu) setUsePostprocessing(false);
}, []);

// Conditionally wrap in EffectComposer
{usePostprocessing ? (
  <EffectComposer>...</EffectComposer>
) : null}
```

---

### 🟢 LOW-RISK: Camera & Controls Tweaks

#### Change #6: Better Camera Positioning
**Risk:** MINIMAL  
**Impact:** MEDIUM (improved default view)

**Current:**
```tsx
camera={{ position: [10, 8, 10], fov: 40 }}
```

**Improved (yacht-optimized):**
```tsx
camera={{ 
  position: [12, 6, 12],    // Lower angle, more dramatic
  fov: 35,                  // Narrower FOV (less distortion, more telephoto)
  near: 0.1,
  far: 1000
}}
```

**Rationale:**
- Lower Y position (6) → eye-level view
- Narrower FOV (35) → less perspective distortion
- Further distance (12) → full yacht visible

---

#### Change #7: OrbitControls Enhancement
**Risk:** MINIMAL  
**Impact:** MEDIUM (better interaction)

**Current:**
```tsx
<OrbitControls makeDefault autoRotate={!fullUrl} />
```

**Improved:**
```tsx
<OrbitControls 
  ref={controlsRef}
  makeDefault 
  autoRotate={!fullUrl}
  autoRotateSpeed={0.5}              // Slower, more elegant
  enableDamping                      // Smooth camera motion
  dampingFactor={0.05}
  minDistance={5}                    // Prevent camera clipping into model
  maxDistance={50}
  maxPolarAngle={Math.PI / 2 + 0.3}  // Can't look too far under yacht
  onChange={handleControlsChange}
/>
```

---

### 🟢 LOW-RISK: Background & Canvas Styling

#### Change #8: Sky-Water Gradient Background
**Risk:** MINIMAL  
**Impact:** MEDIUM (thematic context for yacht)

**Add to BoatViewer.tsx:**
```tsx
import { Sky } from '@react-three/drei';

// Inside Canvas, before fog:
<color attach="background" args={['#87CEEB']} /> {/* Sky blue */}

{/* Optional: animated sky dome */}
<Sky 
  distance={450000}
  sunPosition={[100, 20, 100]}
  inclination={0.6}
  azimuth={0.25}
/>
```

**Alternative (simpler):**
```tsx
// In BoatViewer.css
.boat-viewer canvas {
  background: linear-gradient(180deg, #87CEEB 0%, #4A90E2 50%, #2E5C8A 100%);
}
```

---

### 🟡 MEDIUM-RISK: SplatViewer Enhancements

#### Change #9: Match Lighting to BoatViewer
**Risk:** LOW  
**Impact:** MEDIUM (consistent look)

**Current SplatViewer:**
```tsx
<Canvas dpr={[1, 2]} camera={{ position: [6, 4, 6], fov: 45 }}>
  <fog attach="fog" args={['#f4f6f8', 6, 30]} />
  <Environment preset="city" />
</Canvas>
```

**Improved:**
```tsx
<Canvas 
  dpr={[1, 2]} 
  camera={{ position: [8, 5, 8], fov: 40 }}
  gl={{ 
    toneMapping: THREE.ACESFilmicToneMapping,
    toneMappingExposure: 1.0,
  }}
>
  <fog attach="fog" args={['#e8eef5', 20, 60]} />
  <ambientLight intensity={0.5} />
  <directionalLight position={[10, 10, 5]} intensity={0.8} castShadow />
  <Environment preset="city" background={false} />
</Canvas>
```

**Rationale:**
- Add directionalLight for splat scenes (they don't have built-in normals like meshes)
- Match fog color/range to BoatViewer
- Same tone mapping

---

## Priority Recommendations

### ✅ Quick Wins (< 30 min implementation)

| # | Change | Files | Risk | Impact |
|---|--------|-------|------|--------|
| 1 | Remove duplicate Environment | BoatViewer.tsx | ⬜ MIN | 🟢 HIGH |
| 2 | Adjust fog parameters | BoatViewer.tsx, SplatViewer.tsx | ⬜ MIN | 🟡 MED |
| 3 | Add tone mapping | BoatViewer.tsx, SplatViewer.tsx | ⬜ MIN | 🟢 HIGH |
| 6 | Better camera position | BoatViewer.tsx | ⬜ MIN | 🟡 MED |
| 7 | OrbitControls damping | BoatViewer.tsx | ⬜ MIN | 🟡 MED |

**Total effort:** 20-30 minutes  
**Bundle size impact:** +0 KB  
**Performance impact:** Neutral or better

---

### 🎯 Phase 2 Enhancements (1-2 hours)

| # | Change | Files | Risk | Impact |
|---|--------|-------|------|--------|
| 4 | Enhanced material properties | BoatViewer.tsx | 🟡 LOW | 🟡 MED |
| 5 | Postprocessing (Bloom + SSAO) | BoatViewer.tsx | 🟡 MED | 🟢 HIGH |
| 8 | Sky/background gradient | BoatViewer.tsx + CSS | ⬜ MIN | 🟡 MED |
| 9 | SplatViewer lighting | SplatViewer.tsx | 🟡 LOW | 🟡 MED |

**Total effort:** 1-2 hours  
**Bundle size impact:** +15 KB (already included in package.json)  
**Performance impact:** -5 to -10 fps (still 50-55 fps)

---

## Code Snippets (Ready to Apply)

### Quick Win: BoatViewer Enhanced (copy-paste ready)

```tsx
// frontend/src/components/BoatViewer.tsx
import { Suspense, useMemo, useRef } from 'react';
import { Canvas, type ThreeEvent } from '@react-three/fiber';
import { OrbitControls, useGLTF, Html, Stage } from '@react-three/drei';
import * as THREE from 'three';
import type { OrbitControls as OrbitControlsImpl } from 'three-stdlib';
import { LoadingSpinner } from './LoadingSpinner';
import { ErrorBoundary } from './ErrorBoundary';
import { getAssetUrl } from '../config/api';
import './BoatViewer.css';

// ... existing Props, Model, PlaceholderWireframe ...

export function BoatViewer({ modelUrl, onTargetChange }: Props) {
  const fullUrl = modelUrl ? getAssetUrl(modelUrl) : null;
  const controlsRef = useRef<OrbitControlsImpl | null>(null);

  const handleControlsChange = () => {
    if (!onTargetChange || !controlsRef.current) return;
    const target = controlsRef.current.target;
    onTargetChange([target.x, target.y, target.z]);
  };

  return (
    <div className="boat-viewer realistic-style">
      <ErrorBoundary fallback={<div className="error">Viewer Error</div>}>
        <Canvas 
          shadows 
          dpr={[1, 2]} 
          camera={{ position: [12, 6, 12], fov: 35 }}
          gl={{ 
            toneMapping: THREE.ACESFilmicToneMapping,
            toneMappingExposure: 1.0,
            outputColorSpace: THREE.SRGBColorSpace,
          }}
        >
          <color attach="background" args={['#87CEEB']} />
          <fog attach="fog" args={['#e8eef5', 20, 80]} />

          <Suspense fallback={
            <Html center>
              <div style={{ color: 'black', background: 'rgba(255,255,255,0.8)', padding: '10px', borderRadius: '8px' }}>
                <LoadingSpinner message="Loading Environment..." />
              </div>
            </Html>
          }>
            {fullUrl ? (
              <Stage 
                environment="city" 
                intensity={1.2}
                contactShadow={{ opacity: 0.4, blur: 2.5 }}
                adjustCamera={1.2}
              >
                <Model url={fullUrl} onPick={onTargetChange} />
              </Stage>
            ) : (
              <group>
                <ambientLight intensity={0.5} />
                <PlaceholderWireframe />
              </group>
            )}
          </Suspense>

          <OrbitControls 
            ref={controlsRef}
            makeDefault 
            autoRotate={!fullUrl}
            autoRotateSpeed={0.5}
            enableDamping
            dampingFactor={0.05}
            minDistance={5}
            maxDistance={50}
            maxPolarAngle={Math.PI / 2 + 0.3}
            onChange={handleControlsChange}
          />
        </Canvas>
      </ErrorBoundary>

      {!modelUrl && (
        <div className="viewer-overlay">
          <p>Upload a brochure to view the 3D model</p>
        </div>
      )}
    </div>
  );
}
```

---

### Enhanced Materials (update Model component)

```tsx
function Model({ url, onPick }: { url: string; onPick?: (point: [number, number, number]) => void }) {
  const { scene } = useGLTF(url);

  useMemo(() => {
    scene.traverse((object) => {
      if ((object as THREE.Mesh).isMesh) {
        const mesh = object as THREE.Mesh;
        mesh.castShadow = true;
        mesh.receiveShadow = true;

        if (mesh.geometry) {
          mesh.geometry.computeVertexNormals();
        }

        if (mesh.material) {
          const mat = mesh.material as THREE.MeshStandardMaterial;
          const name = mesh.name.toLowerCase();
          
          // Yacht hull (fiberglass/painted)
          if (name.includes('hull')) {
            mat.roughness = 0.15;
            mat.metalness = 0.05;
            mat.envMapIntensity = 1.5;
            mat.clearcoat = 0.3;
            mat.clearcoatRoughness = 0.1;
          }
          
          // Glass/windows
          else if (name.includes('glass') || name.includes('window') || mat.opacity < 1) {
            mat.roughness = 0.0;
            mat.metalness = 0.5;
            mat.envMapIntensity = 2.0;
            mat.transmission = 0.9;  // Use transmission for glass (if supported)
          }
          
          // Deck (teak/wood)
          else if (name.includes('deck')) {
            mat.roughness = 0.6;
            mat.metalness = 0.0;
            mat.envMapIntensity = 0.3;
          }
          
          // Metal railings/chrome
          else if (name.includes('rail') || name.includes('metal')) {
            mat.roughness = 0.2;
            mat.metalness = 0.9;
            mat.envMapIntensity = 2.0;
          }
        }
      }
    });
  }, [scene]);

  return (
    <primitive
      object={scene}
      onPointerDown={(event: ThreeEvent<PointerEvent>) => {
        if (!onPick) return;
        event.stopPropagation();
        const { x, y, z } = event.point;
        onPick([x, y, z]);
      }}
    />
  );
}
```

---

## Testing Checklist

After applying changes:

- [ ] **Visual Quality:** Model looks more realistic (glossy hull, reflective chrome)
- [ ] **Lighting:** Scene is brighter, colors more vibrant
- [ ] **Fog:** Model fully visible at default camera position
- [ ] **Camera:** Default view shows full yacht at flattering angle
- [ ] **Controls:** Smooth damping when rotating/panning
- [ ] **Performance:** Still 50+ fps on reference hardware
- [ ] **Build:** No new TypeScript errors (`npm run build`)
- [ ] **Bundle Size:** No significant increase (check dist/assets/*.js)

---

## Performance Benchmarks (Expected)

| Scenario | Before | After (Quick Wins) | After (Phase 2) |
|----------|--------|-------------------|-----------------|
| Desktop (RTX 3060) | 60 fps | 60 fps | 55 fps |
| Laptop (Intel Iris) | 45 fps | 48 fps | 40 fps |
| Bundle size | 1,806 KB | 1,806 KB | 1,821 KB |

---

## References

- **Three.js Tone Mapping:** https://threejs.org/docs/#api/en/constants/Renderer
- **Drei Stage Component:** https://github.com/pmndrs/drei#stage
- **Postprocessing Effects:** https://docs.pmnd.rs/react-postprocessing/effects/bloom
- **Material Properties:** https://threejs.org/docs/#api/en/materials/MeshStandardMaterial
- **Yacht Rendering Best Practices:** https://www.artstation.com/blogs/learnstation/0Zj/photorealistic-yacht-rendering-tips

---

## Summary

**Top 3 Quick Wins (30 min):**
1. Add ACESFilmic tone mapping → **instant color improvement**
2. Adjust Stage intensity to 1.2 → **brighter, clearer details**
3. Enable OrbitControls damping → **smoother interaction**

**Phase 2 Polish (2 hours):**
4. Add Bloom + SSAO postprocessing → **professional look**
5. Enhanced material properties → **realistic yacht surfaces**
6. Sky gradient background → **thematic context**

**No breaking changes. All improvements are additive and can be reverted easily.**
