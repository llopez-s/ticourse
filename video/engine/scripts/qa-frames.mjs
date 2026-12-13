#!/usr/bin/env node
// Renders review stills at the moments that matter — each scene's start and
// end, every cue, exam card and think prompt — in ONE Remotion render call.
//
//   node video/engine/scripts/qa-frames.mjs --video <slug>                   # all scenes -> video/<slug>/out/qa/all/
//   node video/engine/scripts/qa-frames.mjs --video <slug> --scene s05-correlate
//   node video/engine/scripts/qa-frames.mjs --video <slug> --scene s05-correlate --pre-recording
//   node video/engine/scripts/qa-frames.mjs --video <slug> --extra 1200,1350
//   node video/engine/scripts/qa-frames.mjs --video <slug> --sheet          # + out/qa/sheets/sheetNN.jpg
//
// Works in estimate and audio mode. Files are renamed to
// f<frame>_<scene>_<label>.jpeg and listed in index.json next to them. With --sheet, the stills
// are also laid out 3×4 per contact sheet (qa_sheet.py, Pillow in the Chatterbox venv).
// The bundle is reused from out/bundle-cache/ while its inputs are unchanged (--no-bundle-cache
// or BUNDLE_CACHE=0 rebuilds it in a temp folder).
import { spawnSync } from 'node:child_process';
import { existsSync, mkdirSync, readFileSync, readdirSync, renameSync, rmSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { parseArgs } from 'node:util';
import { parseJsonText } from './lib/narration.mjs';
import { QA_LOCK_FILE, acquireHeavyLock } from './lib/heavy-lock.mjs';
import { COMPOSITION, PATHS, REPO_ROOT, SCRIPTS_DIR, VIDEO, isMainModule } from './lib/paths.mjs';
import { assertCliFlags, bundleVideo, runRemotion } from './lib/remotion.mjs';
import { VENV_PYTHON } from './tts-chatterbox.mjs';

/**
 * The folder to hand `remotion render --sequence`, relative to the repo root (the CLI's cwd).
 * Remotion reads everything after the first "." of the path as an extension and refuses an image
 * sequence with one, so an absolute path through a dotted folder (a worktree under .claude/) fails.
 */
export function sequenceOutDir(outDir, root = REPO_ROOT) {
  const rel = path.relative(root, outDir);
  if (!rel || rel.startsWith('..') || path.isAbsolute(rel)) return outDir;
  return rel.split(path.sep).join('/');
}

/** Frames worth looking at, with what they show. */
export function pickFrames(timeline, { scene = null, extra = [] } = {}) {
  const last = timeline.durationInFrames - 1;
  const picks = new Map(); // frame -> Set(labels)
  const add = (frame, sceneId, label) => {
    const f = Math.max(0, Math.min(last, Math.round(frame)));
    if (!picks.has(f)) picks.set(f, []);
    picks.get(f).push(`${sceneId}/${label}`);
  };
  const scenes = timeline.scenes.filter((s) => !scene || s.id === scene);
  for (const s of scenes) {
    add(s.from + 20, s.id, 'start');
    for (const c of timeline.cues.filter((x) => x.scene === s.id)) add(c.frame + 12, s.id, `cue-${c.id}`);
    for (const e of timeline.exam.filter((x) => x.scene === s.id)) add(e.from + 20, s.id, `exam-${e.objective}`);
    for (const t of timeline.think.filter((x) => x.scene === s.id)) add(t.from + 10, s.id, 'think');
    for (const i of (timeline.intercept ?? []).filter((x) => x.scene === s.id)) {
      add(i.from + 30, s.id, 'intercept-typing');
      add(i.from + i.durationInFrames - 20, s.id, 'intercept');
    }
    add(s.from + s.durationInFrames - 10, s.id, 'end');
  }
  for (const f of extra) {
    const owner = timeline.scenes.find((s) => f >= s.from && f < s.from + s.durationInFrames);
    add(f, owner?.id ?? 'video', 'extra');
  }
  return [...picks.entries()].sort((a, b) => a[0] - b[0]).map(([frame, labels]) => ({ frame, labels }));
}

/** True when the installed CLI accepts --frames=1,5,9 (non-contiguous frame lists). */
function supportsFrameLists() {
  const file = path.join(REPO_ROOT, 'node_modules', '@remotion', 'renderer', 'dist', 'options', 'frames.js');
  if (!existsSync(file)) return false;
  const src = readFileSync(file, 'utf8');
  return src.includes("includes(',')") && src.includes("type: 'frames'");
}

const slug = (s) => s.replace(/[^\w.-]+/g, '-').slice(0, 80);

/** Presents the same estimate-mode stills at the two approved review widths. */
export function preRecordingHtml(index) {
  const escape = (value) => value.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;');
  const frames = index.map(({ file, frame, labels }) => {
    const description = `Fotograma ${frame} · ${labels.join(', ')}`;
    const sizes = [800, 480].map((width) => `<figure>
      <figcaption>${width} px</figcaption>
      <div class="preview"><img src="${escape(file)}" width="${width}" alt="${escape(description)}"></div>
    </figure>`).join('');
    return `<section><h2>${escape(description)}</h2><div class="sizes">${sizes}</div></section>`;
  }).join('\n');
  return `<!doctype html>
<html lang="es">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Revisión visual antes de grabar</title>
<style>
  body { margin: 24px; color: #e6eef7; background: #101724; font: 16px system-ui, sans-serif; }
  section { border-top: 1px solid #5a6780; margin-top: 24px; }
  .sizes { display: flex; flex-wrap: wrap; gap: 16px; }
  figure { margin: 0; max-width: 100%; overflow-x: auto; }
  figcaption { margin-bottom: 4px; }
  .preview { position: relative; width: max-content; }
  img { display: block; }
  #guide:checked ~ main .preview::after {
    content: "";
    position: absolute;
    inset: 80.74% 0 3.15%;
    border-block: 1px dashed #fff;
    background: rgb(0 0 0 / 55%);
    pointer-events: none;
  }
</style>
<h1>Revisión visual antes de grabar</h1>
<p>Comprueba la lectura, el contraste y que sigan visibles los pasos y el resultado. En las preguntas, revisa las cuatro opciones y las explicaciones.</p>
<input id="guide" type="checkbox" checked>
<label for="guide">Mostrar la franja reservada para subtítulos (872–1046 px)</label>
<main>${frames}</main>
</html>
`;
}

/** Exit code qa_sheet.py uses when Pillow is missing. */
const NO_PILLOW = 3;

/**
 * Lays the stills of `srcDir` out as out/qa/sheets/sheetNN.jpg. The stills are already written,
 * so a missing venv or Pillow only prints how to get them; any other failure sets exit code 1.
 */
function contactSheets(srcDir) {
  const out = path.join(PATHS.qaDir, 'sheets');
  mkdirSync(out, { recursive: true });
  for (const f of readdirSync(out)) if (/^sheet\d+\.jpg$/i.test(f)) rmSync(path.join(out, f));
  const pipHint = `"${VENV_PYTHON}" -m pip install pillow`;
  if (!existsSync(VENV_PYTHON)) {
    console.warn(`qa-frames: no contact sheets — the Chatterbox venv is missing (${VENV_PYTHON}). Create it as in video/engine/README.md («Voz: Chatterbox»), then: ${pipHint}`);
    return;
  }
  const res = spawnSync(VENV_PYTHON, ['-X', 'utf8', path.join(SCRIPTS_DIR, 'qa_sheet.py'), '--src', srcDir, '--out', out], {
    cwd: REPO_ROOT,
    encoding: 'utf8',
    windowsHide: true,
  });
  if (res.status === NO_PILLOW) {
    console.warn(`qa-frames: no contact sheets — Pillow is not installed in the venv. Install it with: ${pipHint}`);
    return;
  }
  if (res.error || res.status !== 0) {
    console.error(`qa-frames: contact sheets failed: ${res.error?.message ?? (res.stderr.trim() || `exit ${res.status}`)}`);
    process.exitCode = 1;
    return;
  }
  const sheets = res.stdout.split(/\r?\n/).filter((l) => /sheet\d+\.jpg$/i.test(l));
  console.log(`qa-frames: ${sheets.length} contact sheet(s) -> ${out}`);
}

async function main() {
  const { values } = parseArgs({
    options: {
      scene: { type: 'string' },
      extra: { type: 'string' },
      scale: { type: 'string', default: '0.5' },
      video: { type: 'string' },
      sheet: { type: 'boolean', default: false },
      'pre-recording': { type: 'boolean', default: false },
      'no-bundle-cache': { type: 'boolean', default: false },
    },
  });
  const timeline = parseJsonText(readFileSync(PATHS.timeline, 'utf8'), PATHS.timeline);
  if (values['pre-recording'] && (!values.scene || timeline.mode !== 'estimate')) {
    throw new Error('--pre-recording requires --scene and an estimate-mode timeline');
  }
  if (values.scene && !timeline.scenes.some((s) => s.id === values.scene)) {
    throw new Error(`unknown scene ${values.scene} (known: ${timeline.scenes.map((s) => s.id).join(', ')})`);
  }
  const extra = (values.extra ?? '')
    .split(',')
    .map((x) => x.trim())
    .filter(Boolean)
    .map((x) => {
      const n = Number(x);
      if (!Number.isInteger(n) || n < 0) throw new Error(`--extra: "${x}" is not a frame number`);
      return n;
    });
  const picks = pickFrames(timeline, { scene: values.scene ?? null, extra });
  if (!picks.length) throw new Error('no frames selected');
  const outDir = values['pre-recording']
    ? path.join(PATHS.qaDir, 'pre-recording', values.scene)
    : path.join(PATHS.qaDir, values.scene ?? 'all');
  mkdirSync(outDir, { recursive: true });
  for (const f of readdirSync(outDir)) if (/\.(jpe?g|json)$/i.test(f) || f === 'review.html') rmSync(path.join(outDir, f));

  const common = ['--image-format=jpeg', '--jpeg-quality=85', `--scale=${values.scale}`];
  assertCliFlags(['frames', 'sequence', 'image-format', 'jpeg-quality', 'scale', 'public-dir']);
  const frames = picks.map((p) => p.frame);
  console.log(`qa-frames: ${frames.length} frames (${timeline.mode} mode) -> ${outDir}`);
  const started = Date.now();
  const produced = new Map(); // frame -> file path

  // Stills have their own lane (lib/heavy-lock.mjs, QA_LOCK_FILE): one batch at a time, but never behind Whisper or a
  // full render, which hold the heavy lock for half an hour.
  const releaseLock = acquireHeavyLock(`qa-frames ${VIDEO}${values.scene ? ` ${values.scene}` : ''}`, { file: QA_LOCK_FILE });
  // Bundle once, then render from the finished bundle (see bundleVideo in lib/remotion.mjs).
  const bundle = bundleVideo(values['no-bundle-cache'] ? { cache: false } : {});
  try {
    if (supportsFrameLists()) {
      const res = runRemotion(['render', bundle.dir, COMPOSITION, sequenceOutDir(outDir), '--sequence', `--frames=${frames.join(',')}`, ...common]);
      if (res.status !== 0) throw new Error(`remotion render failed (exit ${res.status})`);
      for (const f of readdirSync(outDir)) {
        const m = /(\d+)\.jpe?g$/i.exec(f);
        if (m) produced.set(Number(m[1]), path.join(outDir, f));
      }
    } else {
      // Fallback: one still per frame from the same bundle.
      for (const frame of frames) {
        const file = path.join(outDir, `element-${frame}.jpeg`);
        const res = runRemotion(['still', bundle.dir, COMPOSITION, file, `--frame=${frame}`, ...common]);
        if (res.status !== 0) throw new Error(`remotion still failed at frame ${frame}`);
        produced.set(frame, file);
      }
    }
  } finally {
    bundle.remove();
    releaseLock();
  }

  const pad = String(timeline.durationInFrames).length;
  const index = [];
  const missing = [];
  for (const { frame, labels } of picks) {
    const src = produced.get(frame);
    if (!src) {
      missing.push(frame);
      continue;
    }
    const name = `f${String(frame).padStart(pad, '0')}_${slug(labels[0].replace('/', '_'))}.jpeg`;
    renameSync(src, path.join(outDir, name));
    index.push({ file: name, frame, labels });
  }
  writeFileSync(path.join(outDir, 'index.json'), `${JSON.stringify(index, null, 1)}\n`);
  const width = Math.max(...index.map((x) => x.file.length));
  for (const x of index) console.log(`${x.file.padEnd(width)}  -> ${String(x.frame).padStart(pad)}  -> ${x.labels.join(', ')}`);
  console.log(`qa-frames: ${index.length} stills in ${((Date.now() - started) / 1000).toFixed(0)} s`);
  if (missing.length) throw new Error(`frames not produced: ${missing.join(', ')}`);
  if (values['pre-recording']) {
    const review = path.join(outDir, 'review.html');
    writeFileSync(review, preRecordingHtml(index));
    console.log(`qa-frames: pre-recording review -> ${review}`);
  }
  if (values.sheet) contactSheets(outDir);
}

if (isMainModule(import.meta.url)) {
  main().catch((err) => {
    console.error(`qa-frames: ${err.message}`);
    process.exit(1);
  });
}
