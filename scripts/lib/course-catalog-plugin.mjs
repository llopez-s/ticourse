import { resolve } from 'node:path';
import { build } from 'esbuild';
import { normalizePath } from 'vite';

const catalogId = 'virtual:course-catalog';
const loadersId = 'virtual:course-lesson-loaders';
const lessonPrefix = 'virtual:course-lesson/lesson-';
const quizLoadersId = 'virtual:course-quiz-loaders';
const quizPrefix = 'virtual:course-quiz/quiz-';
const studyModule = /^virtual:course-(exam|search)-(loaders|gcti|secplus|opo|actic)$/;
const isCourseModule = (id) => studyModule.test(id) || id === quizLoadersId || id.startsWith(quizPrefix) ||
  id === catalogId || id === loadersId || id.startsWith(lessonPrefix);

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
      const { catalog, lessons, quizzes } = await getProjection();
      for (const file of sourceFiles) this.addWatchFile(file);

      const study = studyModule.exec(request);
      if (study) {
        const [, kind, track] = study;
        const data = (await getProjection())[kind];
        if (track === 'loaders') {
          const entries = Object.keys(data).map(key =>
            JSON.stringify(key) + ': () => import("virtual:course-' + kind + '-' + key + '")',
          );
          return 'export default {' + entries.join(',') + '};';
        }
        if (!Object.hasOwn(data, track)) this.error('Unknown study track: ' + track);
        return 'export default ' + JSON.stringify(data[track]) + ';';
      }
      if (request === catalogId) return 'export default ' + JSON.stringify(catalog) + ';';
      if (request === quizLoadersId || request.startsWith(quizPrefix)) {
        if (request === quizLoadersId) {
          const entries = Object.keys(quizzes).map(key =>
            JSON.stringify(key) + ': () => import(' + JSON.stringify(quizPrefix + key) + ')',
          );
          return 'export default {' + entries.join(',') + '};';
        }
        const key = request.slice(quizPrefix.length);
        if (!Object.hasOwn(quizzes, key)) this.error('Unknown quiz: ' + key);
        return 'export default ' + JSON.stringify(quizzes[key]) + ';';
      }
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
    generateBundle(_options, bundle) {
      // These routes receive only metadata and their own practical content.
      // Fail the existing CI build if a static import reintroduces the full curriculum.
      const chunks = Object.values(bundle).filter((entry) => entry.type === 'chunk');
      for (const route of ['LabPage', 'SupuestoPage', 'BossPage', 'PlacementPage']) {
        const entry = chunks.find((chunk) =>
          normalizePath(chunk.facadeModuleId ?? '').endsWith(`/src/pages/${route}.tsx`),
        );
        if (!entry) this.error(`Missing practical route chunk: ${route}`);
        const seen = new Set();
        const pending = [entry];
        while (pending.length) {
          const chunk = pending.pop();
          if (seen.has(chunk.fileName)) continue;
          seen.add(chunk.fileName);
          if (Object.keys(chunk.modules).some((id) =>
            /\/src\/data\/(course|tracks)\.ts$/.test(normalizePath(id)),
          )) this.error(`${route} statically imports the full curriculum; use the course catalog`);
          for (const name of chunk.imports) {
            const dependency = bundle[name];
            if (dependency?.type === 'chunk') pending.push(dependency);
          }
        }
      }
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
