import { resolve } from 'node:path';
import { build } from 'esbuild';
import { normalizePath } from 'vite';

const moduleId = 'virtual:course-catalog';
const resolvedId = '\0' + moduleId;

/** @returns {import('vite').Plugin} */
export function courseCatalogPlugin() {
  let root = '';
  let sourceFiles = new Set();

  return {
    name: 'course-catalog',
    configResolved(config) {
      root = config.root;
    },
    resolveId(id) {
      if (id === moduleId) return resolvedId;
    },
    async load(id) {
      if (id !== resolvedId) return;

      // Run the projection in Node so only the resulting catalog reaches the browser.
      const { metafile, outputFiles } = await build({
        absWorkingDir: root,
        entryPoints: ['src/data/courseCatalogSource.ts'],
        platform: 'node',
        format: 'cjs',
        bundle: true,
        write: false,
        metafile: true,
      });
      sourceFiles = new Set(Object.keys(metafile.inputs).map((file) => normalizePath(resolve(root, file))));
      for (const file of sourceFiles) this.addWatchFile(file);

      const compiled = { exports: {} };
      new Function('module', outputFiles[0].text)(compiled);
      return 'export default ' + JSON.stringify(compiled.exports.default) + ';';
    },
    handleHotUpdate({ file, modules, server }) {
      if (!sourceFiles.has(normalizePath(file))) return;
      const catalog = server.moduleGraph.getModuleById(resolvedId);
      if (catalog && !modules.includes(catalog)) return [...modules, catalog];
    },
  };
}
