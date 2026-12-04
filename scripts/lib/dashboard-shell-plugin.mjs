import { resolve } from 'node:path';
import { build } from 'esbuild';
import { createServer } from 'vite';
import { courseCatalogPlugin } from './course-catalog-plugin.mjs';

const startupId = 'virtual:returning-dashboard';
const resolvedStartupId = '\0' + startupId;

async function dashboardAssets(root) {
  // Use the same virtual catalog as the client build.
  const renderer = await createServer({
    configFile: false,
    root,
    plugins: [courseCatalogPlugin()],
    esbuild: { jsx: 'automatic' },
    optimizeDeps: { noDiscovery: true, include: [] },
    server: { middlewareMode: true, hmr: false, watch: null, ws: false },
  });
  try {
    const { renderDashboardShell } = await renderer.ssrLoadModule('/src/dashboardShell.tsx');
    const { COURSE_CATALOG } = await renderer.ssrLoadModule('/src/data/courseCatalog.ts');
    const { PROFILE_RESET_STORAGE_KEY, PROFILE_STORAGE_KEY, SYNC_STORAGE_KEY } =
      await renderer.ssrLoadModule('/src/lib/storageKeys.ts');
    return {
      html: renderDashboardShell(),
      catalog: COURSE_CATALOG,
      profileKey: PROFILE_STORAGE_KEY,
      resetKey: PROFILE_RESET_STORAGE_KEY,
      syncKey: SYNC_STORAGE_KEY,
    };
  } finally {
    await renderer.close();
  }
}

function startupAdapters(root, catalog) {
  return {
    name: 'dashboard-startup-adapters',
    setup(build) {
      // The same dashboard components read an isolated snapshot in the startup render.
      build.onResolve({ filter: /^\.\.\/lib\/(store|useSecurityLearning)$/ }, () => ({
        path: resolve(root, 'src/startupProfile.ts'),
      }));
      build.onResolve({ filter: /^(react-router-dom|\.\.\/components\/Skyline)$/ }, () => ({
        path: resolve(root, 'src/startupComponents.tsx'),
      }));
      build.onResolve({ filter: /^virtual:course-catalog$/ }, ({ path }) => ({
        path, namespace: 'startup-catalog',
      }));
      build.onLoad({ filter: /.*/, namespace: 'startup-catalog' }, () => ({
        contents: 'export default ' + JSON.stringify(catalog) + ';',
      }));
    },
  };
}

/** @returns {import('vite').Plugin} */
export function dashboardShellPlugin() {
  let root;
  let base;
  let production;
  let assets;
  return {
    name: 'dashboard-shell',
    configResolved(config) {
      root = config.root;
      base = config.base;
      production = config.command === 'build';
    },
    buildStart() {
      assets = undefined;
    },
    resolveId(id) {
      if (id === startupId) return resolvedStartupId;
    },
    async load(id) {
      if (id !== resolvedStartupId) return;
      if (!production) return 'export function renderReturningDashboard() {}';
      const { catalog } = await (assets ??= dashboardAssets(root));
      const { outputFiles, metafile } = await build({
        absWorkingDir: root,
        entryPoints: ['src/returningDashboard.tsx'],
        bundle: true,
        format: 'esm',
        jsx: 'automatic',
        jsxImportSource: 'preact',
        define: { 'process.env.NODE_ENV': '"production"' },
        alias: {
          react: 'preact/compat',
          'react/jsx-runtime': 'preact/jsx-runtime',
          'react-dom': 'preact/compat',
          'react-dom/server': 'preact-render-to-string',
        },
        plugins: [startupAdapters(root, catalog)],
        metafile: true,
        write: false,
      });
      for (const file of Object.keys(metafile.inputs)) {
        if (file.startsWith('src/')) this.addWatchFile(resolve(root, file));
      }
      return outputFiles[0].text;
    },
    transformIndexHtml: {
      order: 'post',
      async handler(_html, { chunk, bundle }) {
        if (!production) return;
        const { html, profileKey, resetKey, syncKey } = await (assets ??= dashboardAssets(root));
        /** @type {import('vite').HtmlTagDescriptor[]} */
        const tags = [{
          tag: 'template',
          attrs: { id: 'initial-dashboard' },
          children: html,
          injectTo: 'body',
        }];
        const entry = chunk?.dynamicImports.find((file) => bundle?.[file]?.name === 'main');
        const startup = chunk?.dynamicImports.find((file) => bundle?.[file]?.facadeModuleId === resolvedStartupId);
        if (entry && startup) {
          const options = JSON.stringify({ app: base + entry, dashboard: base + startup, profileKey, resetKey, syncKey })
            .replace(/</g, '\\u003c');
          // Keep the larger app transfer off the critical path of a saved dashboard.
          tags.push({
            tag: 'script',
            children: '(function(options){' +
              'var saved=false;' +
              'try{' +
              'var profile=localStorage.getItem(options.profileKey);' +
              'var sync=JSON.parse(localStorage.getItem(options.syncKey)||"null");' +
              'var reset=Number(localStorage.getItem(options.resetKey));' +
              'var pending=Number.isSafeInteger(reset)&&reset>0&&reset>(JSON.parse(profile||"null")?.state?.resetGeneration??0);' +
              'saved=(!location.hash||location.hash==="#/")&&!!profile&&!sync?.state?.code&&!pending;' +
              '}catch{}' +
              'var link=document.createElement("link");' +
              'link.rel="modulepreload";link.crossOrigin="anonymous";' +
              'link.href=saved?options.dashboard:options.app;link.fetchPriority=saved?"high":"low";' +
              'document.head.append(link);' +
              '})(' + options + ');',
            injectTo: 'head-prepend',
          });
        }
        return tags;
      },
    },
  };
}
