import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [react()],
  server: {
    proxy: {
      '/people': 'http://localhost:8080',
      '/add': 'http://localhost:8080',
      '/delete': 'http://localhost:8080',
    }
  }
});
