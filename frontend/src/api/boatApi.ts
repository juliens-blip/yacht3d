import type { UploadResponse, BoatResponse } from '../types/boat';
import { API_BASE } from '../config/api';

export async function uploadBrochure(file: File): Promise<UploadResponse> {
  const formData = new FormData();
  formData.append('file', file);

  const response = await fetch(`${API_BASE}/api/upload-brochure`, {
    method: 'POST',
    body: formData,
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'Upload failed' }));
    throw new Error(error.detail || 'Upload failed');
  }

  return response.json();
}

export async function getBoat(boatId: string): Promise<BoatResponse> {
  const response = await fetch(`${API_BASE}/api/boat/${boatId}`);

  if (!response.ok) {
    throw new Error('Failed to fetch boat data');
  }

  return response.json();
}
