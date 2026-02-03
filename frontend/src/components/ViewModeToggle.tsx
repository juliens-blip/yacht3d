import './ViewModeToggle.css';

interface Props {
  mode: 'model' | 'splat';
  onModeChange: (mode: 'model' | 'splat') => void;
  hasSplat: boolean;
}

export function ViewModeToggle({ mode, onModeChange, hasSplat }: Props) {
  return (
    <div className="view-mode-toggle">
      <button
        type="button"
        className={mode === 'model' ? 'active' : ''}
        onClick={() => onModeChange('model')}
      >
        Mesh Model
      </button>
      <button
        type="button"
        className={mode === 'splat' ? 'active' : ''}
        onClick={() => onModeChange('splat')}
        disabled={!hasSplat}
        title={hasSplat ? 'View splat scene' : 'No splat scene available'}
      >
        Splat Scene
      </button>
    </div>
  );
}
