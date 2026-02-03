import { useState, useEffect } from 'react';
import { UploadForm } from './components/UploadForm';
import { SpecsPanel } from './components/SpecsPanel';
import { BoatViewer } from './components/BoatViewer';
import { SplatViewer } from './components/SplatViewer';
import { ViewModeToggle } from './components/ViewModeToggle';
import { SplatUploadForm } from './components/SplatUploadForm';
import { HotspotEditor } from './components/HotspotEditor';
import { SplatRendererToggle } from './components/SplatRendererToggle';
import { DeckPlans } from './components/DeckPlans';
import { LoadingSpinner } from './components/LoadingSpinner';
import { getBoat } from './api/boatApi';
import type { BoatParams, Hotspot } from './types/boat';
import './App.css';

function App() {
  const [boatId, setBoatId] = useState<string | null>(null);
  const [boatParams, setBoatParams] = useState<BoatParams | null>(null);
  const [modelUrl, setModelUrl] = useState<string | null>(null);
  const [splatUrl, setSplatUrl] = useState<string | null>(null);
  const [hotspots, setHotspots] = useState<Hotspot[]>([]);
  const [viewMode, setViewMode] = useState<'model' | 'splat'>('model');
  const [splatRenderer, setSplatRenderer] = useState<'drei' | 'gaussian'>('drei');
  const [viewTarget, setViewTarget] = useState<[number, number, number] | null>(null);
  const [plans, setPlans] = useState<Record<string, string>>({});
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!boatId) return;

    const fetchBoatData = async () => {
      setIsLoading(true);
      setError(null);

      try {
        const data = await getBoat(boatId);
        setBoatParams(data.boat_params);
        setModelUrl(data.model_url);
        setSplatUrl(data.splat_url ?? null);
        setHotspots(data.hotspots ?? []);
        setPlans(data.plans);
        if (data.splat_url && !data.model_url) {
          setViewMode('splat');
        } else if (!data.splat_url && data.model_url) {
          setViewMode('model');
        } else if (!data.splat_url) {
          setViewMode('model');
        }
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to load boat data');
      } finally {
        setIsLoading(false);
      }
    };

    fetchBoatData();
  }, [boatId]);

  const handleUploadSuccess = (newBoatId: string) => {
    setBoatId(newBoatId);
  };

  return (
    <div className="app">
      <header className="app-header">
        <h1>Yacht 3D Viewer</h1>
        <p>Upload a yacht brochure to visualize the 3D model</p>
      </header>

      <main className="app-main">
        <aside className="sidebar">
          <UploadForm onUploadSuccess={handleUploadSuccess} />
          <SplatUploadForm
            boatId={boatId}
            onUploaded={(url) => {
              setSplatUrl(url);
              setViewMode('splat');
            }}
          />
          <HotspotEditor
            boatId={boatId}
            hotspots={hotspots}
            viewTarget={viewTarget}
            onHotspotsChange={setHotspots}
          />

          {isLoading ? (
            <LoadingSpinner message="Loading boat data..." />
          ) : error ? (
            <div className="error-panel">
              <p>{error}</p>
            </div>
          ) : (
            <SpecsPanel params={boatParams} />
          )}
        </aside>

        <section className="content">
          <div className="viewer-section">
            <div className="viewer-header">
              <h2>3D View</h2>
              <ViewModeToggle mode={viewMode} onModeChange={setViewMode} hasSplat={!!splatUrl} />
            </div>
            {viewMode === 'splat' && (
              <div className="viewer-subheader">
                <span>Renderer</span>
                <SplatRendererToggle
                  renderer={splatRenderer}
                  onChange={setSplatRenderer}
                  disabled={!splatUrl}
                />
              </div>
            )}
            {viewMode === 'splat' ? (
              <SplatViewer
                splatUrl={splatUrl}
                hotspots={hotspots}
                renderer={splatRenderer}
                onTargetChange={setViewTarget}
              />
            ) : (
              <BoatViewer modelUrl={modelUrl} onTargetChange={setViewTarget} />
            )}
          </div>

          <div className="plans-section">
            <h2>Deck Plans</h2>
            <DeckPlans plans={plans} />
          </div>
        </section>
      </main>

      <footer className="app-footer">
        <p>Yacht Brochure Analyzer - MVP</p>
      </footer>
    </div>
  );
}

export default App;
