import { Suspense, useMemo, useRef, useState } from 'react';
import { Canvas, type ThreeEvent } from '@react-three/fiber';
import { OrbitControls, useGLTF, Html, Stage } from '@react-three/drei';
import * as THREE from 'three';
import type { OrbitControls as OrbitControlsImpl } from 'three-stdlib';
import { EffectComposer, Bloom, SSAO } from '@react-three/postprocessing';
import { LoadingSpinner } from './LoadingSpinner';
import { ErrorBoundary } from './ErrorBoundary';
import { getAssetUrl } from '../config/api';
import './BoatViewer.css';

interface Props {
  modelUrl: string | null;
  onTargetChange?: (target: [number, number, number]) => void;
}

function Model({ url, onPick }: { url: string; onPick?: (point: [number, number, number]) => void }) {
  const { scene } = useGLTF(url);

  useMemo(() => {
    scene.traverse((object) => {
      if ((object as THREE.Mesh).isMesh) {
        const mesh = object as THREE.Mesh;
        // ULTRA SYNC: Enable PBR, Shadows, and Smooth Normals
        mesh.castShadow = true;
        mesh.receiveShadow = true;

        if (mesh.geometry) {
          mesh.geometry.computeVertexNormals();
        }

        // Apply realistic material properties if missing
        if (mesh.material) {
          const mat = mesh.material as THREE.MeshStandardMaterial;
          // Glossy Hull
          if (mesh.name === 'Hull') {
            mat.roughness = 0.15;
            mat.metalness = 0.05;
            mat.envMapIntensity = 1.5;
          }
          // Glass
          if (mesh.name === 'Superstructure' && mat.opacity < 1) {
            mat.roughness = 0.0;
            mat.metalness = 0.5;
          }
          if (mesh.name === 'Deck') {
            mat.roughness = 0.6;
            mat.metalness = 0.0;
            mat.envMapIntensity = 0.3;
          }
          if (mesh.name.includes('Railing') || mesh.name.includes('Rail')) {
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

function PlaceholderWireframe() {
  const geometry = useMemo(() => {
    const geo = new THREE.BoxGeometry(3, 0.8, 6);
    return new THREE.EdgesGeometry(geo); // Uses EdgesGeometry for wireframe look
  }, []);

  return (
    <lineSegments geometry={geometry}>
      <lineBasicMaterial color="#00ffff" linewidth={2} />
    </lineSegments>
  );
}

export function BoatViewer({ modelUrl, onTargetChange }: Props) {
  const fullUrl = modelUrl ? getAssetUrl(modelUrl) : null;
  const controlsRef = useRef<OrbitControlsImpl | null>(null);
  const [usePostprocessing] = useState(() => {
    if (typeof navigator === 'undefined') return true;
    const isMobile = /iPhone|iPad|Android/i.test(navigator.userAgent);
    const isLowGpu = navigator.hardwareConcurrency <= 4;
    return !(isMobile || isLowGpu);
  });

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
          camera={{ position: [12, 6, 12], fov: 35, near: 0.1, far: 1000 }}
          gl={{
            toneMapping: THREE.ACESFilmicToneMapping,
            toneMappingExposure: 1.0,
            outputColorSpace: THREE.SRGBColorSpace,
          }}
        >
          <fog attach="fog" args={['#e8eef5', 20, 80]} />

          <Suspense fallback={
            <Html center>
              <div style={{ color: 'black', background: 'rgba(255,255,255,0.8)', padding: '10px', borderRadius: '8px' }}>
                <LoadingSpinner message="Loading Environment..." />
              </div>
            </Html>
          }>
            {fullUrl ? (
              <Stage environment="city" intensity={1.2} adjustCamera={1.2}>
                <Model url={fullUrl} onPick={onTargetChange} />
              </Stage>
            ) : (
              <group>
                <ambientLight intensity={0.5} />
                <PlaceholderWireframe />
              </group>
            )}
          </Suspense>

          {usePostprocessing && (
            <EffectComposer>
              <Bloom intensity={0.3} luminanceThreshold={0.9} luminanceSmoothing={0.9} mipmapBlur />
              <SSAO samples={16} radius={0.5} intensity={30} luminanceInfluence={0.6} />
            </EffectComposer>
          )}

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
