import { useState } from 'react';
import { uploadSplat } from '../api/boatApi';
import './SplatUploadForm.css';

interface Props {
  boatId: string | null;
  onUploaded: (splatUrl: string) => void;
}

export function SplatUploadForm({ boatId, onUploaded }: Props) {
  const [file, setFile] = useState<File | null>(null);
  const [isUploading, setIsUploading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (event: React.FormEvent) => {
    event.preventDefault();
    if (!boatId || !file) return;

    setIsUploading(true);
    setError(null);

    try {
      const result = await uploadSplat(boatId, file);
      onUploaded(result.splat_url);
      setFile(null);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Upload failed');
    } finally {
      setIsUploading(false);
    }
  };

  return (
    <form className="splat-upload-form" onSubmit={handleSubmit}>
      <h3>Splat Scene</h3>
      <p className="hint">Upload a .splat, .ksplat, or .ply file to enable splat view.</p>
      <input
        type="file"
        accept=".splat,.ksplat,.ply"
        disabled={!boatId || isUploading}
        onChange={(event) => setFile(event.target.files?.[0] ?? null)}
      />
      <button type="submit" disabled={!boatId || !file || isUploading}>
        {isUploading ? 'Uploading...' : 'Upload Splat'}
      </button>
      {!boatId && <p className="note">Upload a brochure first to create a boat ID.</p>}
      {error && <p className="error">{error}</p>}
    </form>
  );
}
