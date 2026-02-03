import type { BoatParams } from '../types/boat';
import './SpecsPanel.css';

interface Props {
  params: BoatParams | null;
}

export function SpecsPanel({ params }: Props) {
  if (!params) {
    return (
      <div className="specs-panel empty">
        <p>Upload a brochure to see specifications</p>
      </div>
    );
  }

  return (
    <div className="specs-panel">
      <h2>Specifications</h2>

      <div className="spec-item">
        <span className="label">Model</span>
        <span className="value">{params.model_name}</span>
      </div>

      <div className="spec-item">
        <span className="label">Length (LOA)</span>
        <span className="value">{params.loa_m} m</span>
      </div>

      <div className="spec-item">
        <span className="label">Beam</span>
        <span className="value">{params.beam_m} m</span>
      </div>

      <div className="spec-item">
        <span className="label">Draft</span>
        <span className="value">{params.draft_m} m</span>
      </div>

      <div className="spec-item">
        <span className="label">Decks</span>
        <span className="value">{params.decks}</span>
      </div>

      <div className="spec-item">
        <span className="label">Style</span>
        <span className="value">{params.style}</span>
      </div>

      <div className="features">
        <h3>Features</h3>
        <div className="badges">
          {params.has_aft_pool && <span className="badge">Aft Pool</span>}
          {params.has_bow_jacuzzi && <span className="badge">Bow Jacuzzi</span>}
          {params.has_side_balcony && <span className="badge">Side Balcony</span>}
          {!params.has_aft_pool && !params.has_bow_jacuzzi && !params.has_side_balcony && (
            <span className="badge empty">No special features</span>
          )}
        </div>
      </div>
    </div>
  );
}
