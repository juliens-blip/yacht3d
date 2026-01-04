import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  optimizeDeps: {
    // Pre-bundle three.js ecosystem and all drei sub-dependencies
    // to avoid "504 Outdated Optimize Dep" errors
    include: [
      'three',
      '@react-three/fiber',
      '@react-three/drei',
      // drei sub-dependencies that need pre-bundling
      'three-stdlib',
      'maath',
      'camera-controls',
      'suspend-react',
      'meshline',
      'troika-three-text',
      'three-mesh-bvh',
      '@use-gesture/react',
      'detect-gpu',
      'stats-gl',
      'stats.js',
      'hls.js',
      'tunnel-rat',
    ],
    // Exclude problematic dependencies that should be loaded as ESM
    exclude: [],
    // Use esbuild for faster optimization
    esbuildOptions: {
      target: 'esnext',
    },
  },
  server: {
    // Enable warm-up for faster initial load
    warmup: {
      clientFiles: ['./src/components/BoatViewer.tsx'],
    },
  },
})
