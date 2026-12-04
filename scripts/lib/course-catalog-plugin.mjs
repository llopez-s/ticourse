import { resolve } from 'node:path';
import { build } from 'esbuild';
import { normalizePath } from 'vite';

const catalogId = 'virtual:course-catalog';
const loadersId = 'virtual:course-lesson-loaders';
const lessonPrefix = 'virtual:course-lesson/lesson-';
const isCourseModule = (id) => id === catalogId || id === loadersId || id.startsWith(lessonPrefix);

/** @returns {import('vite').Plugin} */
export function courseCatalogPlugin() {
  let root = '';
  let sourceFiles = new Set();
  let projection;
  const loadedModules = new Set();

  async function projectCourse() {
    // Evaluate the source curriculum once. Only the projections reach these chunks.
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
    const compiled = { exports: {} };
    new Function('module', outputFiles[0].text)(compiled);
    return compiled.exports.default;
  }

  async function getProjection() {
    const pending = (projection ??= projectCourse());
    try {
      return await pending;
    } catch (error) {
      if (projection === pending) projection = undefined;
      throw error;
    }
  }

  return {
    name: 'course-catalog',
    configResolved(config) {
      root = config.root;
    },
    buildStart() {
      projection = undefined;
    },
    resolveId(id) {
      if (isCourseModule(id)) return '\0' + id;
    },
    async load(id) {
      if (!id.startsWith('\0')) return;
      const request = id.slice(1);
      if (!isCourseModule(request)) return;

      loadedModules.add(id);
      const { catalog, lessons } = await getProjection();
      for (const file of sourceFiles) this.addWatchFile(file);

      if (request === catalogId) return 'export default ' + JSON.stringify(catalog) + ';';
      if (request === loadersId) {
        const loaders = Object.keys(lessons).map((lessonId) =>
          JSON.stringify(lessonId) + ': () => import(' + JSON.stringify(lessonPrefix + lessonId) + ')',
        );
        return 'export default {\n' + loaders.join(',\n') + '\n};';
      }

      const lessonId = request.slice(lessonPrefix.length);
      if (!Object.hasOwn(lessons, lessonId)) this.error('Unknown course lesson: ' + lessonId);
      return 'export default ' + JSON.stringify(lessons[lessonId]) + ';';
    },
    handleHotUpdate({ file, modules, server }) {
      if (!sourceFiles.has(normalizePath(file))) return;
      projection = undefined;
      const affected = new Set(modules);
      for (const id of loadedModules) {
        const module = server.moduleGraph.getModuleById(id);
        if (module) affected.add(module);
      }
      return [...affected];
    },
  };
}
