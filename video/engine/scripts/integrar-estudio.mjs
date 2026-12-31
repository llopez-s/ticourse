#!/usr/bin/env node
// Puts an uploaded studio episode in its lesson: public files, register, blocks and inventory. Without --aplicar it
// only says what it would do. No network, no Git: the branch, the tests and the pull request stay with whoever runs it.
import { existsSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { parseArgs } from 'node:util';
import { build } from 'esbuild';
import { ENGINE_DIR, REPO_ROOT, videoPaths } from './lib/paths.mjs';
import { trackNotice } from './lib/profiles.mjs';
import { read } from './lib/studio.mjs';
import { studioTools } from './lib/studio-tools.mjs';
import { voiceName } from './lib/studio-voice.mjs';
import { insertVideo, producedEntry, publicTranscript, sha256, verifiedDelivery } from './lib/studio-delivery.mjs';

const usage = 'npm run video:integrar -- --video <slug> [--aplicar]';
const ARCEDO = 'Consorcio Provincial de Arcedo: caso de ejemplo, con datos ficticios';
const text = (file) => readFileSync(file, 'utf8').replace(/\r\n/g, '\n');

function sources(dir) {
  return readdirSync(dir, { withFileTypes: true }).flatMap((e) =>
    e.isDirectory() ? sources(path.join(dir, e.name)) : /(?<!\.test)\.ts$/.test(e.name) ? [path.join(dir, e.name)] : []
  );
}

async function course(track, lesson) {
  const entry = path.join(REPO_ROOT, 'src/data/tracks.ts');
  const result = await build({ entryPoints: [entry], bundle: true, platform: 'node', format: 'esm', write: false });
  const { TRACKS } = await import('data:text/javascript;base64,' + Buffer.from(result.outputFiles[0].contents).toString('base64'));
  const module = TRACKS[track]?.modules.find((m) => m.id === lesson);
  if (!module) throw new Error(`no encuentro la lección ${lesson} en ${track}`);
  const section = TRACKS[track].sections.find((s) => s.id === module.sectionId);
  return { context: `${TRACKS[track].name} · ${section.title}`, hasVideo: module.blocks.some((b) => b.t === 'video') };
}

async function main() {
  const { values: opt } = parseArgs({ options: { video: { type: 'string' }, aplicar: { type: 'boolean' } } });
  if (!opt.video) throw new Error(usage);
  const slug = opt.video;
  const { manifest, outDir } = videoPaths(slug);
  const { track, lesson } = manifest;
  if (!lesson) throw new Error('video.json no dice a qué lección va');
  const { control, files, sha, script, questions } = verifiedDelivery(path.join(outDir, 'estudio/episodio'), slug);
  const upload = path.join(outDir, 'youtube-upload.json');
  const state = existsSync(upload) ? read(upload) : {};
  if (!state.videoId) throw new Error('falta subirlo: no consta su identificador de YouTube');
  if (state.sha256 !== sha) throw new Error('el vídeo subido no es la entrega revisada');

  const register = path.join(REPO_ROOT, 'src/data/security/produced-videos.json');
  const produced = JSON.parse(text(register));
  if (produced.some((v) => v.id === slug)) throw new Error('ya está registrado en produced-videos.json');
  const { context, hasVideo } = await course(track, lesson);
  const { title } = script;

  const poster = spawnSync(
    studioTools(ENGINE_DIR, REPO_ROOT).python,
    ['-c', "import sys\nfrom PIL import Image\nImage.open(sys.argv[1]).save(sys.stdout.buffer, 'PNG', optimize=True)", files.poster],
    { maxBuffer: 2 ** 26, windowsHide: true }
  );
  if (poster.status !== 0) throw new Error(`portada: ${poster.stderr || poster.error}`);
  const notice = track === 'opo' ? ARCEDO : trackNotice(track, manifest.profile, manifest.simulationLabel);
  const assets = {
    [`videos/${slug}-poster.png`]: poster.stdout,
    [`videos/${slug}-transcript.txt`]: Buffer.from(publicTranscript(text(files.transcript), { title, context, notice, questions, voice: voiceName(control.media.voice) })),
    [`videos/${slug}-captions.vtt`]: Buffer.from(text(files.vtt)),
  };
  const writes = new Map();
  for (const [name, data] of Object.entries(assets)) {
    const file = path.join(REPO_ROOT, 'public', name);
    if (existsSync(file) && sha256(readFileSync(file)) !== sha256(data)) throw new Error('ya existe otra versión de public/' + name);
    writes.set(file, data);
  }
  const entry = producedEntry({ slug, track, lesson, title, youtube: state.videoId, control, assets, day: new Date().toISOString().slice(0, 10) });
  writes.set(register, JSON.stringify([entry, ...produced], null, 2) + '\n');

  const data = path.join(REPO_ROOT, 'src/data');
  const holders = sources(data).filter((f) => new RegExp(`\\n *id: '${lesson}',\\n *sectionId: `).test(text(f)));
  if (holders.length !== 1) throw new Error(`la lección ${lesson} aparece en ${holders.length} archivos`);
  const helper = path.relative(path.dirname(holders[0]), path.join(data, 'security/chapter-links')).replaceAll('\\', '/');
  writes.set(
    holders[0],
    insertVideo(text(holders[0]), {
      lesson,
      slug,
      title,
      youtube: state.videoId,
      first: (manifest.part ?? '1') === '1',
      helper: helper.startsWith('.') ? helper : './' + helper,
    })
  );

  console.log(`${title}\n${lesson} · ${context} · https://youtu.be/${state.videoId}`);
  console.log(`${entry.chapters.length} capítulos · ${questions} preguntas · ${entry.durationSeconds} s`);
  if (hasVideo) console.log('La lección ya tenía vídeo: ' + ((manifest.part ?? '1') === '1' ? 'este va delante, es la primera parte.' : 'este va detrás.'));
  if (state.privacy !== 'public') console.log('AVISO: no consta como público. La rama no debe fusionarse hasta que lo sea.');
  for (const file of writes.keys()) console.log((opt.aplicar ? 'Escribo · ' : 'Escribiría · ') + path.relative(REPO_ROOT, file));
  if (!opt.aplicar) return console.log('No he cambiado nada. Añade --aplicar para hacerlo.');
  for (const [file, value] of writes) writeFileSync(file, value);
  const inventory = spawnSync(process.execPath, ['scripts/build-security-inventory.mjs'], { cwd: REPO_ROOT, stdio: 'inherit', windowsHide: true });
  if (inventory.status !== 0) throw new Error('el inventario no se ha podido rehacer. Revisa «git diff» antes de seguir');
  console.log('Falta: npm run check, mirar la lección en el navegador y abrir la propuesta de cambios.');
}

main().catch((e) => {
  console.error('Integración detenida. ' + e.message);
  process.exitCode = 1;
});
