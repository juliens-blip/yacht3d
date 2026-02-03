import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import { fileURLToPath } from 'url'
import { dirname, resolve } from 'path'

const __dirname = dirname(fileURLToPath(import.meta.url))

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  resolve: {
    alias: {
      'hls.js': resolve(__dirname, 'src/shims/hls.js'),
    },
  },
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
      'tunnel-rat',
      '@mkkellogg/gaussian-splats-3d',
    ],
    // Exclude problematic dependencies that should be loaded as ESM
    exclude: [],
    // Use esbuild for faster optimization
    esbuildOptions: {
      target: 'esnext',
    },
  },
  server: {
    headers: {
      'Cross-Origin-Embedder-Policy': 'require-corp',
      'Cross-Origin-Opener-Policy': 'same-origin',
    },
    // Enable warm-up for faster initial load
    warmup: {
      clientFiles: ['./src/components/BoatViewer.tsx'],
    },
  },
})
