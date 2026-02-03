import { Html } from '@react-three/drei';
import type { Hotspot } from '../types/boat';
import './HotspotOverlay.css';

interface Props {
  hotspots: Hotspot[];
}

export function HotspotOverlay({ hotspots }: Props) {
  if (!hotspots.length) return null;

  return (
    <>
      {hotspots.map((hotspot) => (
        <Html key={hotspot.id} position={hotspot.position} center>
          <div className="hotspot-marker" title={hotspot.description || hotspot.label}>
            <span className="hotspot-dot" />
            <span className="hotspot-label">{hotspot.label}</span>
          </div>
        </Html>
      ))}
    </>
  );
}
