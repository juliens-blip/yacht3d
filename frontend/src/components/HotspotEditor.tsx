import { useMemo, useState } from 'react';
import type { Hotspot } from '../types/boat';
import { updateHotspots } from '../api/boatApi';
import './HotspotEditor.css';

interface Props {
  boatId: string | null;
  hotspots: Hotspot[];
  viewTarget: [number, number, number] | null;
  onHotspotsChange: (hotspots: Hotspot[]) => void;
}

function formatPosition(position: [number, number, number]) {
  return position.map((value) => value.toFixed(2)).join(', ');
}

export function HotspotEditor({ boatId, hotspots, viewTarget, onHotspotsChange }: Props) {
  const [label, setLabel] = useState('');
  const [description, setDescription] = useState('');
  const [isSaving, setIsSaving] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const canAdd = !!boatId && !!viewTarget && label.trim().length > 0;
  const previewPosition: [number, number, number] = useMemo(
    () => viewTarget ?? [0, 0, 0],
    [viewTarget],
  );

  const handleAdd = async () => {
    if (!boatId || !viewTarget || !label.trim()) return;

    const newHotspot: Hotspot = {
      id: typeof crypto !== 'undefined' && 'randomUUID' in crypto
        ? crypto.randomUUID()
        : `hotspot_${Date.now()}_${Math.random().toString(36).slice(2, 8)}`,
      label: label.trim(),
      description: description.trim() || undefined,
      position: viewTarget,
    };

    const nextHotspots = [...hotspots, newHotspot];
    setIsSaving(true);
    setError(null);

    try {
      const response = await updateHotspots(boatId, nextHotspots);
      onHotspotsChange(response.hotspots ?? nextHotspots);
      setLabel('');
      setDescription('');
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to save hotspots');
    } finally {
      setIsSaving(false);
    }
  };

  const handleDelete = async (id: string) => {
    if (!boatId) return;
    const nextHotspots = hotspots.filter((spot) => spot.id !== id);
    setIsSaving(true);
    setError(null);

    try {
      const response = await updateHotspots(boatId, nextHotspots);
      onHotspotsChange(response.hotspots ?? nextHotspots);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to save hotspots');
    } finally {
      setIsSaving(false);
    }
  };

  return (
    <div className="hotspot-editor">
      <h3>Hotspots</h3>
      <p className="hint">Click the 3D model to set a target (mesh mode) or orbit to aim the camera (splat mode).</p>

      <div className="field">
        <label htmlFor="hotspot-label">Label</label>
        <input
          id="hotspot-label"
          type="text"
          value={label}
          onChange={(event) => setLabel(event.target.value)}
          placeholder="Master Suite"
          disabled={!boatId || isSaving}
        />
      </div>

      <div className="field">
        <label htmlFor="hotspot-description">Description</label>
        <input
          id="hotspot-description"
          type="text"
          value={description}
          onChange={(event) => setDescription(event.target.value)}
          placeholder="Owner cabin"
          disabled={!boatId || isSaving}
        />
      </div>

      <div className="target-preview">
        <span>Target</span>
        <code>{formatPosition(previewPosition)}</code>
      </div>

      <button type="button" onClick={handleAdd} disabled={!canAdd || isSaving}>
        {isSaving ? 'Saving...' : 'Add Hotspot at View'}
      </button>

      {!boatId && <p className="note">Upload a brochure first to create a boat ID.</p>}
      {!viewTarget && <p className="note">Move the camera to set a target.</p>}
      {error && <p className="error">{error}</p>}

      {hotspots.length > 0 && (
        <ul className="hotspot-list">
          {hotspots.map((spot) => (
            <li key={spot.id}>
              <div>
                <strong>{spot.label}</strong>
                <span>{formatPosition(spot.position)}</span>
              </div>
              <button type="button" onClick={() => handleDelete(spot.id)} disabled={isSaving}>
                Remove
              </button>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
