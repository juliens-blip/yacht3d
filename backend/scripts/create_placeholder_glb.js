// Script to create a simple placeholder GLB model
// Run with: node create_placeholder_glb.js

import * as THREE from 'three';
import { GLTFExporter } from 'three/addons/exporters/GLTFExporter.js';
import * as fs from 'fs';
import * as path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

// Create a simple boat-like shape
const scene = new THREE.Scene();

// Hull (elongated box)
const hullGeometry = new THREE.BoxGeometry(4, 0.5, 1.5);
const hullMaterial = new THREE.MeshStandardMaterial({ color: 0x2c3e50 });
const hull = new THREE.Mesh(hullGeometry, hullMaterial);
hull.position.y = 0.25;
scene.add(hull);

// Cabin (smaller box on top)
const cabinGeometry = new THREE.BoxGeometry(2, 0.8, 1.2);
const cabinMaterial = new THREE.MeshStandardMaterial({ color: 0xecf0f1 });
const cabin = new THREE.Mesh(cabinGeometry, cabinMaterial);
cabin.position.set(0.5, 0.9, 0);
scene.add(cabin);

// Export to GLB
const exporter = new GLTFExporter();

exporter.parse(
  scene,
  (result) => {
    const outputPath = path.join(__dirname, '..', 'models', 'default_boat.glb');
    fs.mkdirSync(path.dirname(outputPath), { recursive: true });
    fs.writeFileSync(outputPath, Buffer.from(result));
    console.log('GLB file created:', outputPath);
  },
  (error) => {
    console.error('Export error:', error);
  },
  { binary: true }
);
