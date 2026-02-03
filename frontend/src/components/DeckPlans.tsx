import { useState } from 'react';
import { getAssetUrl } from '../config/api';
import './DeckPlans.css';

interface Props {
  plans: Record<string, string>;
}

const DECK_LABELS: Record<string, string> = {
  lower_deck: 'Lower Deck',
  main_deck: 'Main Deck',
  upper_deck: 'Upper Deck',
  sun_deck: 'Sun Deck',
};

export function DeckPlans({ plans }: Props) {
  const deckKeys = Object.keys(plans);
  const [activeTab, setActiveTab] = useState<string>(deckKeys[0] || '');

  if (deckKeys.length === 0) {
    return (
      <div className="deck-plans empty">
        <p>No deck plans available</p>
      </div>
    );
  }

  const currentPlanUrl = plans[activeTab];
  const fullUrl = currentPlanUrl ? getAssetUrl(currentPlanUrl) : null;

  return (
    <div className="deck-plans">
      <div className="tabs">
        {deckKeys.map((key) => (
          <button
            key={key}
            className={`tab ${activeTab === key ? 'active' : ''}`}
            onClick={() => setActiveTab(key)}
          >
            {DECK_LABELS[key] || key.replace('_', ' ')}
          </button>
        ))}
      </div>

      <div className="plan-container">
        {fullUrl ? (
          <img
            src={fullUrl}
            alt={`${DECK_LABELS[activeTab] || activeTab} plan`}
            className="plan-image"
          />
        ) : (
          <div className="no-plan">
            <p>Plan image not available</p>
          </div>
        )}
      </div>
    </div>
  );
}
