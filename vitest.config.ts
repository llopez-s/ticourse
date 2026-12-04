import { defineConfig } from 'vitest/config';
import { courseCatalogPlugin } from './scripts/lib/course-catalog-plugin.mjs';

export default defineConfig({
  plugins: [courseCatalogPlugin()],
  test: {
    environment: 'node',
    include: ['src/**/*.test.ts'],
  },
});
