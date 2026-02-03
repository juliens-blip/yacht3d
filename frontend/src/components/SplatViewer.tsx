import { Suspense, useEffect, useRef } from 'react';
import { Canvas, useThree } from '@react-three/fiber';
import { OrbitControls, Html, Environment, Splat } from '@react-three/drei';
import * as THREE from 'three';
import * as GaussianSplats3D from '@mkkellogg/gaussian-splats-3d';
import type { OrbitControls as OrbitControlsImpl } from 'three-stdlib';
import { LoadingSpinner } from './LoadingSpinner';
import { ErrorBoundary } from './ErrorBoundary';
import { getAssetUrl } from '../config/api';
import type { Hotspot } from '../types/boat';
import { HotspotOverlay } from './HotspotOverlay';
import './SplatViewer.css';

interface Props {
  splatUrl: string | null;
  hotspots?: Hotspot[];
  renderer?: 'drei' | 'gaussian';
  onTargetChange?: (target: [number, number, number]) => void;
}

function GaussianSplatScene({ src }: { src: string }) {
  const { scene, gl } = useThree();

  useEffect(() => {
    const viewer = new GaussianSplats3D.DropInViewer({ gpuAcceleratedSort: true });
    viewer.addSplatScene(src, { showLoadingUI: false });
    scene.add(viewer);
    return () => {
      viewer.dispose();
      scene.remove(viewer);
      gl.renderLists.dispose();
    };
  }, [gl, scene, src]);

  return null;
}

export function SplatViewer({ splatUrl, hotspots = [], renderer = 'drei', onTargetChange }: Props) {
  const fullUrl = splatUrl ? getAssetUrl(splatUrl) : null;
  const controlsRef = useRef<OrbitControlsImpl | null>(null);
  const isDreiCompatible = fullUrl ? fullUrl.endsWith('.splat') : true;
  const effectiveRenderer = renderer === 'drei' && !isDreiCompatible ? 'gaussian' : renderer;

  const handleControlsChange = () => {
    if (!onTargetChange || !controlsRef.current) return;
    const target = controlsRef.current.target;
    onTargetChange([target.x, target.y, target.z]);
  };

  return (
    <div className="splat-viewer">
      <ErrorBoundary fallback={<div className="viewer-error"><p>Viewer Error</p></div>}>
        <Canvas
          dpr={[1, 2]}
          camera={{ position: [8, 5, 8], fov: 40, near: 0.1, far: 1000 }}
          gl={{
            toneMapping: THREE.ACESFilmicToneMapping,
            toneMappingExposure: 1.0,
            outputColorSpace: THREE.SRGBColorSpace,
          }}
        >
          <fog attach="fog" args={['#e8eef5', 20, 60]} />
          <ambientLight intensity={0.5} />
          <directionalLight position={[10, 10, 5]} intensity={0.8} castShadow />

          <Suspense
            fallback={
              <Html center>
                <div className="splat-loading">
                  <LoadingSpinner message="Loading Splat..." />
                </div>
              </Html>
            }
          >
            {fullUrl ? (
              <>
                {effectiveRenderer === 'gaussian' ? (
                  <GaussianSplatScene src={fullUrl} />
                ) : (
                  <Splat src={fullUrl} />
                )}
                <HotspotOverlay hotspots={hotspots} />
              </>
            ) : null}
            <Environment preset="city" background={false} />
          </Suspense>

          <OrbitControls ref={controlsRef} makeDefault autoRotate={!fullUrl} onChange={handleControlsChange} />
        </Canvas>
      </ErrorBoundary>

      {!splatUrl && (
        <div className="viewer-overlay">
          <p>No splat scene available yet</p>
        </div>
      )}
    </div>
  );
}
