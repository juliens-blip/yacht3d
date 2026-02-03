import { useState, useRef } from 'react';
import { uploadBrochure } from '../api/boatApi';
import './UploadForm.css';

interface Props {
  onUploadSuccess: (boatId: string) => void;
}

export function UploadForm({ onUploadSuccess }: Props) {
  const [isUploading, setIsUploading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [fileName, setFileName] = useState<string | null>(null);
  const fileInputRef = useRef<HTMLInputElement>(null);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) {
      setFileName(file.name);
      setError(null);
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const file = fileInputRef.current?.files?.[0];

    if (!file) {
      setError('Please select a PDF file');
      return;
    }

    if (!file.name.toLowerCase().endsWith('.pdf')) {
      setError('Only PDF files are supported');
      return;
    }

    setIsUploading(true);
    setError(null);

    try {
      const response = await uploadBrochure(file);
      onUploadSuccess(response.boat_id);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Upload failed');
    } finally {
      setIsUploading(false);
    }
  };

  return (
    <form className="upload-form" onSubmit={handleSubmit}>
      <h2>Upload Brochure</h2>

      <div className="file-input-wrapper">
        <input
          ref={fileInputRef}
          type="file"
          accept=".pdf"
          onChange={handleFileChange}
          disabled={isUploading}
          id="pdf-input"
        />
        <label htmlFor="pdf-input" className="file-label">
          {fileName || 'Choose PDF file...'}
        </label>
      </div>

      {error && <p className="error-message">{error}</p>}

      <button type="submit" disabled={isUploading || !fileName}>
        {isUploading ? 'Uploading...' : 'Upload & Analyze'}
      </button>
    </form>
  );
}
