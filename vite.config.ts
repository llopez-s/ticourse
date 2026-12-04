import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import tailwindcss from '@tailwindcss/vite';
import { courseCatalogPlugin } from './scripts/lib/course-catalog-plugin.mjs';
import { dashboardShellPlugin } from './scripts/lib/dashboard-shell-plugin.mjs';

// Deployed to GitHub Pages at https://llopez-s.github.io/ticourse/ , so assets
// must resolve under that sub-path. Override with BASE_PATH=/ when serving from
// a domain root — the HashRouter needs no rewrite rules either way.
const base = process.env.BASE_PATH ?? '/ticourse/';

export default defineConfig({
  base,
  // Only the course is a Vite app; local browser/video caches contain unrelated HTML.
  optimizeDeps: { entries: ['index.html'] },
  plugins: [react(), tailwindcss(), courseCatalogPlugin(), dashboardShellPlugin()],
});
