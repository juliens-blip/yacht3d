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

export async function getSplatData(boatId: string): Promise<{ splat_url: string | null }> {
  const response = await fetch(`${API_BASE}/api/boat/${boatId}/splat`);

  if (!response.ok) {
    throw new Error('Failed to fetch splat data');
  }

  return response.json();
}

export async function getHotspots(boatId: string): Promise<{ hotspots: BoatResponse['hotspots'] }> {
  const response = await fetch(`${API_BASE}/api/boat/${boatId}/hotspots`);

  if (!response.ok) {
    throw new Error('Failed to fetch hotspots');
  }

  return response.json();
}

export async function uploadSplat(boatId: string, file: File): Promise<{ splat_url: string }> {
  const formData = new FormData();
  formData.append('file', file);

  const response = await fetch(`${API_BASE}/api/boat/${boatId}/upload-splat`, {
    method: 'POST',
    body: formData,
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'Upload failed' }));
    throw new Error(error.detail || 'Upload failed');
  }

  return response.json();
}

export async function updateHotspots(boatId: string, hotspots: BoatResponse['hotspots']): Promise<{ hotspots: BoatResponse['hotspots'] }> {
  const response = await fetch(`${API_BASE}/api/boat/${boatId}/hotspots`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ hotspots }),
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'Hotspot update failed' }));
    throw new Error(error.detail || 'Hotspot update failed');
  }

  return response.json();
}
