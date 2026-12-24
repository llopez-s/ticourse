#!/usr/bin/env node
// Real-time offline playback with the captions enabled. No account or browser profile is used.
import { freemem } from 'node:os';
import { setTimeout as delay } from 'node:timers/promises';
import { createRequire } from 'node:module';
import { makeReadings, inspectReadings } from './lib/studio-readings.mjs';
import { saveReview } from './lib/studio-sheet.mjs';
import { makeComparison, inspectComparison } from './lib/studio-compare.mjs';
import { parseArgs } from 'node:util';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';
import { createHash } from 'node:crypto';
import { createReadStream, existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { ENGINE_DIR, PATHS, REPO_ROOT } from './lib/paths.mjs';
import { acquireHeavyLock } from './lib/heavy-lock.mjs';
import { requireQuality as check } from './lib/blender-quality.mjs';
import { safe, read, preflight, checkDestination, partialDestination } from './lib/studio.mjs';

const { values } = parseArgs({
  options: {
    video: { type: 'string' },
    episodio: { type: 'boolean' },
    previa: { type: 'boolean' },
    detalle: { type: 'boolean' },
    ensayo: { type: 'string' },
    scene: { type: 'string' },
    browser: { type: 'string' },
    rehacer: { type: 'string' },
  },
});
const { manifest } = PATHS;
check(
  safe(values.video) && manifest.slug === values.video && (!values.ensayo || safe(values.ensayo)),
  'Falta --video <slug>'
);
const scope = values.episodio ? 'episodio' : 'piloto';
const work = join(PATHS.outDir, 'estudio', ...(values.ensayo ? ['ensayos', values.ensayo] : []), scope);
check(!values.scene || values.previa, 'Revisa una escena individual con --previa y --scene');
const home = partialDestination(work, values) ?? work;
const delivery = join(home, 'entrega');
const prefix = manifest.output;
let timeline;
const preview = values.previa;
const mp4 = preview ? join(home, 'previa.mp4') : join(delivery, prefix + '.mp4');
const folder = join(home, preview ? 'revision-previa' : 'revision');
const scriptPath = join(delivery, 'blender/timeline.json');

async function playerSource() {
  checkDestination(join(PATHS.outDir, 'estudio'), folder);
  if (preview) return join(folder, 'visionado.html');
  const control = read(join(home, 'control.json'));
  check(control.technical === 'verificado' && safe(control.study?.run), 'Usa producir antes de revisar el visor');
  const copy = join(home, 'logs', control.study.run, 'visor');
  checkDestination(join(PATHS.outDir, 'estudio'), copy);
  check((await hash(join(delivery, prefix + '-estudio.zip'))) === control.study.sha256, 'ZIP de estudio modificado');
  check((await hash(scriptPath)) === control.media.timelineHash, 'Montaje posterior al control');
  for (const suffix of ['.mp4', '.html', '-poster.png', '-captions.vtt', '-captions.srt', '-transcript.txt']) {
    const name = prefix + suffix;
    check(
      (await hash(join(copy, name))) === control.study.files[name] &&
        (await hash(join(delivery, name))) === control.study.files[name],
      'La copia de estudio ya no coincide · ' + name
    );
  }
  return join(copy, prefix + '.html');
}
const require = createRequire(join(ENGINE_DIR, '.cache/studio-browser/package.json'));
const { chromium } = require('playwright-core');

async function hash(file) {
  const sha = createHash('sha256');
  for await (const chunk of createReadStream(file)) sha.update(chunk);
  return sha.digest('hex');
}

function draft() {
  const vtt = readFileSync(join(delivery, prefix + '-captions.vtt')).toString('base64');
  return (
    '<!doctype html><html lang="es"><meta charset="utf-8"><title>Revisión</title>' +
    '<style>body{margin:0;background:#091425;color:white;font:18px Arial;text-align:center}' +
    'video{width:100%;display:block}#readCC{white-space:pre-line}</style>' +
    '<video id="film" playsinline src="../previa.mp4" preload="auto"><track id="subtitles" ' +
    'kind="captions" srclang="es-ES" src="data:text/vtt;charset=utf-8;base64,' +
    vtt +
    '"></video>' +
    '<div id="readCC"></div><script>const tr=document.querySelector("track").track; tr.mode="hidden";' +
    'tr.oncuechange=()=>document.getElementById("readCC").textContent=tr.activeCues?.[0]?.text||""</script></html>'
  );
}

async function sample(page, frame) {
  await page.evaluate(async (frame) => {
    const v = document.querySelector('#film');
    v.pause();
    const ready = new Promise((resolve, reject) => {
      const timer = setTimeout(() => reject(new Error('No se puede avanzar al fotograma ' + frame)), 15000);
      v.addEventListener(
        'seeked',
        () => {
          clearTimeout(timer);
          resolve();
        },
        { once: true }
      );
    });
    v.currentTime = (frame + 0.1) / 30;
    await ready;
    await new Promise((done) => requestAnimationFrame(() => requestAnimationFrame(done)));
  }, frame);
}

// Measure every cue in the actual player at each review width. Capture extra
// stills only with --detalle. This keeps the default independent of seek latency.
async function measureCaptions(page, width) {
  const values = await page.evaluate(async () => {
    await document.fonts.ready;
    const cc = document.getElementById('readCC'),
      original = cc.textContent;
    const cues = Array.from(document.querySelector('#subtitles').track.cues);
    const range = document.createRange();
    try {
      return cues.map((cue, i) => {
        cc.textContent = cue.text;
        range.selectNodeContents(cc);
        const rects = [...range.getClientRects()].filter((r) => r.width > 1);
        const lines = new Set(rects.map((r) => Math.round(r.top))).size;
        const bounds = cc.getBoundingClientRect();
        const clipped = rects.some(
          (r) =>
            r.left < bounds.left - 1 ||
            r.right > bounds.right + 1 ||
            r.top < bounds.top - 1 ||
            r.bottom > bounds.bottom + 1
        );
        return { cue: i + 1, lines, clipped };
      });
    } finally {
      cc.textContent = original;
    }
  });
  const errors = values.filter((x) => x.clipped || x.lines < 1 || x.lines > 2);
  check(
    values.length === timeline.captions.length && !errors.length,
    'Comprueba la lectura en ' + width + ' px · ' + JSON.stringify(errors)
  );
  return { cues: values.length, maxLines: Math.max(...values.map((x) => x.lines)) };
}

async function checkView(page, width, frames, layouts) {
  await page.setViewportSize({ width, height: width + 420 });
  layouts[width] = await measureCaptions(page, width);
  const records = [];
  for (const [label, frame] of Object.entries(frames)) {
    await sample(page, Math.max(0, Math.min(frame, timeline.durationInFrames - 1)));
    const info = await page.evaluate(() => {
      const cc = document.getElementById('readCC');
      const v = document.getElementById('film');
      const range = document.createRange();
      range.selectNodeContents(cc);
      const lines = new Set([...range.getClientRects()].filter((r) => r.width > 1).map((r) => Math.round(r.top))).size;
      const active = document.querySelector('#subtitles').track.activeCues?.[0]?.text || '';
      return {
        overflow: document.documentElement.scrollWidth > innerWidth || cc.scrollWidth > cc.clientWidth + 1,
        lines,
        expected: active,
        actual: cc.textContent,
        captions: cc.hidden,
        width: v.getBoundingClientRect().width,
      };
    });
    check(
      !info.overflow && !info.captions && info.lines <= 2 && info.expected === info.actual && info.width > width * 0.75,
      'Comprueba los subtítulos y la anchura en ' + width + ' · ' + label + ' · ' + JSON.stringify(info)
    );
    const path = join(folder, width + '-' + label + '.png');
    if (label.startsWith('cc-')) {
      const row = timeline.captions[Number(label.slice(3)) - 1];
      check(info.actual === row.text && info.lines > 0, 'Falta el texto de ' + label + ' en ' + width + ' px');
      if (!preview) await page.locator('figure').first().screenshot({ path });
      else await page.screenshot({ path });
    } else await page.screenshot({ path, fullPage: true });
    records.push({ label, frame, videoWidth: Math.round(info.width), lines: info.lines });
  }
  return records;
}

async function playback(page) {
  return page.evaluate(async () => {
    const video = document.getElementById('film');
    const track = document.querySelector('#subtitles').track;
    const cc = document.getElementById('readCC');
    const seen = new Set(),
      problems = [];
    let last = 0,
      events = 0;
    track.addEventListener('cuechange', () => {
      const cue = track.activeCues?.[0];
      if (!cue) return;
      seen.add(cue.startTime);
      if (cc.hidden || cc.textContent !== cue.text) problems.push(cue.startTime);
    });
    video.addEventListener('timeupdate', () => {
      if (video.currentTime < last - 0.01 || video.currentTime - last > 1.5) problems.push(video.currentTime);
      events++;
      last = video.currentTime;
    });
    const ended = new Promise((ok, fail) => {
      const timer = setTimeout(() => fail(new Error('Reproducción incompleta')), (video.duration + 65) * 1000);
      video.addEventListener(
        'ended',
        () => {
          clearTimeout(timer);
          ok();
        },
        { once: true }
      );
      video.addEventListener('error', () => fail(new Error('Error de vídeo')), { once: true });
    });
    video.muted = true;
    await video.play();
    await ended;
    const quality = video.getVideoPlaybackQuality();
    return {
      duration: video.duration,
      ended: video.ended,
      width: video.videoWidth,
      height: video.videoHeight,
      cues: seen.size,
      expected: track.cues.length,
      problems,
      events,
      frames: quality.totalVideoFrames,
      dropped: quality.droppedVideoFrames,
      mode: track.mode,
    };
  });
}

async function transport(page) {
  // Check the external controls as a keyboard user. Browser audio remains muted.
  const movie = page.locator('#film');
  const dock = page.locator('#dock');
  check(await dock.isVisible(), 'Falta la barra de reproducción. Vuelve a producir el visor.');
  check(
    await page.evaluate(() => {
      const v = document.getElementById('film');
      const bar = document.getElementById('dock');
      return (
        !v.controls &&
        v.getBoundingClientRect().bottom <= bar.getBoundingClientRect().top + 0.5 &&
        bar.scrollWidth <= bar.clientWidth + 1
      );
    }),
    'Los controles tapan la pregunta'
  );
  const position = page.locator('#position');
  await position.press('Home');
  await page.waitForFunction(() => document.querySelector('#film').currentTime < 0.1);
  await position.press('ArrowRight');
  await page.waitForFunction(() => {
    const v = document.querySelector('#film');
    return !v.seeking && Math.abs(v.currentTime - Math.min(5, v.duration - 1 / 30)) < 0.08;
  });
  const control = page.locator('#toggle');
  await control.press('Enter');
  await page.waitForFunction(() => !document.querySelector('#film').paused);
  await movie.press('Space');
  await page.waitForFunction(() => document.querySelector('#film').paused);
  await page.locator('#rate').selectOption('1.25');
  check(await movie.evaluate((v) => v.playbackRate === 1.25), 'Velocidad de reproducción incorrecta');
  await page.locator('#rate').selectOption('1');
  return true;
}

async function main() {
  const elapsed = (start) => Math.round(performance.now() - start) / 1000;
  const queued = performance.now();
  const release = acquireHeavyLock('Visionado local · ' + values.video, { env: {} });
  const began = performance.now();
  const queueSeconds = elapsed(queued);
  let browser;
  try {
    preflight(REPO_ROOT, values.video, { replacing: values.rehacer });
    check(existsSync(mp4), 'Falta el vídeo de estudio');
    timeline = read(scriptPath);
    // Do not open the decoder and extract another copy while Windows is paging.
    let told = false;
    const reserve = performance.now();
    while (process.platform === 'win32' && freemem() < 1536 * 1024 ** 2) {
      if (!told) console.log('Esperando 1.536 MiB libres para el visor local.');
      told = true;
      check(elapsed(reserve) < 300, 'Memoria ocupada. Repite revisar cuando haya 1.536 MiB disponibles.');
      await delay(3000);
    }
    const waitSeconds = elapsed(reserve);
    const player = await playerSource();
    mkdirSync(folder, { recursive: true });
    if (preview) writeFileSync(player, draft());
    const errors = [];
    browser = await chromium.launch({
      channel: values.browser || 'chrome',
      headless: true,
      args: [
        '--disable-background-networking',
        '--disable-component-update',
        '--mute-audio',
        '--renderer-process-limit=2',
      ],
    });
    const page = await browser.newPage({ viewport: { width: 800, height: 900 }, locale: 'es-ES' });
    await page.context().setOffline(true);
    await page.route(/^https?:/, (route) => {
      errors.push('Recurso en red');
      return route.abort();
    });
    page.on('pageerror', (err) => errors.push(err.message));
    await page.goto(pathToFileURL(player).href);
    await page.waitForFunction(
      () => document.querySelector('#film').readyState >= 1 && document.querySelector('#subtitles').track.cues?.length
    );
    const filmStart = performance.now();
    const metadata = await playback(page);
    const playbackSeconds = elapsed(filmStart);
    const report = {
      complete: false,
      playbackSeconds,
      queueSeconds,
      waitSeconds,
      offline: true,
      extracted: !preview,
      audioMuted: true,
      sha256: await hash(mp4),
      browser: browser.version(),
      preview: Boolean(preview),
      ...metadata,
      errors,
    };
    const persist = () => writeFileSync(join(folder, 'reproduccion.json'), JSON.stringify(report, null, 2) + '\n');
    persist();
    check(
      metadata.width === (preview ? 960 : 1920) && metadata.height === (preview ? 540 : 1080),
      'Resolución de reproducción incorrecta'
    );
    check(
      metadata.ended &&
        !metadata.problems.length &&
        !errors.length &&
        metadata.cues === timeline.captions.length &&
        metadata.expected === metadata.cues &&
        Math.abs(metadata.duration - timeline.durationInFrames / 30) < 0.04,
      'Revisión incompleta · ' + JSON.stringify(report)
    );
    const frames = {
      inicio: Math.min(63, timeline.durationInFrames - 1),
      centro: Math.floor(timeline.durationInFrames / 2),
      final: timeline.durationInFrames - 85,
    };
    for (const [i, q] of timeline.questions.entries()) {
      frames['pregunta-' + i] = q.count - 27;
      frames['pausa-' + i] = q.count + 100;
      frames['solucion-' + i] = timeline.cues[q.revealAt] + 36;
      if (q.trapAt) frames['distractor-' + i] = timeline.cues[q.trapAt] + 32;
    }
    if (values.detalle)
      timeline.captions.forEach(({ a, b }, i) => {
        frames['cc-' + String(i + 1).padStart(3, '0')] = Math.floor((a + b) / 2);
      });
    report.samples = {};
    report.layouts = {};
    for (const width of [800, 480]) report.samples[width] = await checkView(page, width, frames, report.layouts);
    report.maxLines = Math.max(...Object.values(report.layouts).map((x) => x.maxLines));
    report.detail = Boolean(values.detalle);
    report.widths = [800, 480];
    if (!preview) {
      report.controls = await transport(page);
      check((await page.locator('#chapterList button').count()) === timeline.scenes.length, 'Índice incompleto');
      const transcript = [...timeline.segments, ...(timeline.intercepts ?? [])].sort((a, b) => a.from - b.from);
      const lines = await page.locator('#speech button').allTextContents();
      check(
        lines.length === transcript.length && transcript.every((s, i) => lines[i].includes(s.text)),
        'Transcripción incompleta'
      );
      const caption = page.locator('#cc');
      await caption.focus();
      await page.keyboard.press('Space');
      check(await page.locator('#readCC').isHidden(), 'El teclado no oculta los subtítulos');
      await page.keyboard.press('Space');
      check(await caption.isChecked(), 'El teclado no recupera los subtítulos');
      await page.locator('#chapterList button').first().press('Enter');
      await page.waitForFunction(
        () => !document.querySelector('#film').paused && document.querySelector('#film').currentTime < 4
      );
      await page.locator('#film').evaluate((v) => v.pause());
      await page.locator('#goText').press('Enter');
      await page.locator('#speech button').first().press('Enter');
      await page.waitForFunction(() => !document.querySelector('#film').paused);
      report.keyboard = true;
      report.practiceCount = 0;
      for (const q of timeline.questions) {
        await page.locator('#practice').check();
        await sample(page, q.count - 18);
        const hidden = await page.locator('#speech button').evaluateAll(
          (buttons, idx) => buttons.slice(idx).every((b) => b.hidden),
          transcript.findIndex((t) => t.from >= timeline.cues[q.revealAt])
        );
        check(hidden, 'La transcripción muestra la solución antes de tiempo');
        await sample(page, q.count - 3);
        await page.locator('#film').evaluate((v) => v.play());
        await page.locator('#exercise').waitFor({ state: 'visible', timeout: 7000 });
        check(await page.locator('#film').evaluate((v) => v.paused), 'No se detuvo el ejercicio');
        check(
          await page.locator('#dock').evaluate((d) => d.inert),
          'Se puede adelantar la respuesta durante el ejercicio'
        );
        await page.locator('#answers button').nth(q.trap).press('Enter');
        check(
          await page
            .locator('#feedback')
            .textContent()
            .then((s) => s.includes(q.why)),
          'Falta la explicación'
        );
        await page.locator('#next').press('Enter');
        await page.waitForFunction(() => !document.querySelector('#film').paused);
        report.practiceCount++;
        await page.locator('#film').evaluate((v) => v.pause());
      }
    }
    if (!preview) {
      const output = await makeComparison({
        root: REPO_ROOT,
        home,
        folder,
        slug: prefix,
        timeline,
        review: report,
        hash,
      });
      report.comparison = await inspectComparison(page, output, folder, values.detalle);
      console.log('Comparación local · ' + output.file);
      if (values.detalle) {
        const readings = await makeReadings({
          home,
          folder,
          template: join(ENGINE_DIR, 'studio/readings.html'),
          report,
          timeline,
          hash,
        });
        report.readings = await inspectReadings(page, readings);
        console.log('Lectura por bloques · ' + readings.file);
      }
    }
    check(!errors.length, errors.join(', '));
    report.complete = true;
    report.reviewSeconds = elapsed(began);
    if (!preview) {
      const file = await saveReview({ root: REPO_ROOT, home, folder, review: report, hash });
      console.log(
        file
          ? 'Ficha privada · ' + file
          : 'Para preparar una ficha automática con este máster, ejecuta qa y vuelve a revisar.'
      );
    }
    persist();
    console.log(JSON.stringify({ ...report, samples: Object.values(report.samples).flat().length }));
  } finally {
    try {
      await browser?.close();
    } finally {
      release();
    }
  }
}
main().catch((e) => {
  console.error(e);
  process.exitCode = 1;
});
