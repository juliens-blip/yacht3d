import { useState, useEffect } from 'react';
import { UploadForm } from './components/UploadForm';
import { SpecsPanel } from './components/SpecsPanel';
import { BoatViewer } from './components/BoatViewer';
import { DeckPlans } from './components/DeckPlans';
import { LoadingSpinner } from './components/LoadingSpinner';
import { getBoat } from './api/boatApi';
import type { BoatParams } from './types/boat';
import './App.css';

function App() {
  const [boatId, setBoatId] = useState<string | null>(null);
  const [boatParams, setBoatParams] = useState<BoatParams | null>(null);
  const [modelUrl, setModelUrl] = useState<string | null>(null);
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
        setPlans(data.plans);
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
            <h2>3D Model</h2>
            <BoatViewer modelUrl={modelUrl} />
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
