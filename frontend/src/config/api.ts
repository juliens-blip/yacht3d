// Configuration API centralisee
// Utilise VITE_API_BASE depuis .env ou fallback localhost

export const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000';

/**
 * Construit une URL complete pour les assets (modeles, plans)
 * @param path - Chemin relatif (ex: "/models/boat.glb")
 * @returns URL complete (ex: "http://localhost:8000/models/boat.glb")
 */
export function getAssetUrl(path: string): string {
  if (!path) return '';
  // Si deja URL complete, retourner tel quel
  if (path.startsWith('http://') || path.startsWith('https://')) {
    return path;
  }
  // Sinon, prefixer avec API_BASE
  return `${API_BASE}${path}`;
}
