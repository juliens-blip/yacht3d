import { Suspense, useMemo, useEffect } from 'react';
import { Canvas } from '@react-three/fiber';
import { OrbitControls, useGLTF, Html, Stage, Environment } from '@react-three/drei';
import * as THREE from 'three';
import { LoadingSpinner } from './LoadingSpinner';
import { ErrorBoundary } from './ErrorBoundary';
import { getAssetUrl } from '../config/api';
import './BoatViewer.css';

interface Props {
  modelUrl: string | null;
}

function Model({ url }: { url: string }) {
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
            mat.roughness = 0.2;
            mat.metalness = 0.1;
            mat.envMapIntensity = 1.0;
          }
          // Glass
          if (mesh.name === 'Superstructure' && mat.opacity < 1) {
            mat.roughness = 0.0;
            mat.metalness = 0.5;
          }
        }
      }
    });
  }, [scene]);

  return <primitive object={scene} />;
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

export function BoatViewer({ modelUrl }: Props) {
  const fullUrl = modelUrl ? getAssetUrl(modelUrl) : null;

  return (
    <div className="boat-viewer realistic-style">
      <ErrorBoundary fallback={<div className="error">Viewer Error</div>}>
        <Canvas shadows dpr={[1, 2]} camera={{ position: [10, 8, 10], fov: 40 }}>
          <fog attach="fog" args={['#f0f0f0', 10, 50]} />

          <Suspense fallback={
            <Html center>
              <div style={{ color: 'black', background: 'rgba(255,255,255,0.8)', padding: '10px', borderRadius: '8px' }}>
                <LoadingSpinner message="Loading Environment..." />
              </div>
            </Html>
          }>
            {fullUrl ? (
              <Stage environment="city" intensity={0.6} contactShadow={{ opacity: 0.5, blur: 2 }}>
                <Model url={fullUrl} />
              </Stage>
            ) : (
              <group>
                <ambientLight intensity={0.5} />
                <PlaceholderWireframe />
              </group>
            )}
            <Environment preset="city" />
          </Suspense>

          <OrbitControls makeDefault autoRotate={!fullUrl} />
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
