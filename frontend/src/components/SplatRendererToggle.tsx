import './SplatRendererToggle.css';

interface Props {
  renderer: 'drei' | 'gaussian';
  onChange: (renderer: 'drei' | 'gaussian') => void;
  disabled?: boolean;
}

export function SplatRendererToggle({ renderer, onChange, disabled }: Props) {
  return (
    <div className="splat-renderer-toggle">
      <button
        type="button"
        className={renderer === 'drei' ? 'active' : ''}
        onClick={() => onChange('drei')}
        disabled={disabled}
      >
        Standard
      </button>
      <button
        type="button"
        className={renderer === 'gaussian' ? 'active' : ''}
        onClick={() => onChange('gaussian')}
        disabled={disabled}
      >
        Advanced
      </button>
    </div>
  );
}
