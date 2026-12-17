// An optional local comparison with the NTP master. None of these references
// enter a production archive, the published course or the Git repository.
import { existsSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join, relative, sep } from 'node:path';
import { requireQuality as check } from './blender-quality.mjs';

const read = (file) => JSON.parse(readFileSync(file, 'utf8').replace(/^\uFEFF/, ''));
const seconds = (frames) => Math.round((frames * 1000) / 30) / 1000;

export function comparisonPoints(tl, frames, score) {
  const points = [];
  const clamp = (f) => seconds(Math.max(0, Math.min(tl.durationInFrames - 1, f)));
  function add(label, ntp, frame, guide, beat) {
    const point = { label, ntp, local: clamp(frame), guide };
    // Playback starts at the first word. The static proof needs all of the formula.
    if (beat?.n && Number.isFinite(beat.until) && beat.last >= frame && beat.last < beat.until) {
      point.settled = clamp(Math.min(beat.until - 1, beat.last + 24));
    }
    points.push(point);
  }
  add(
    'Apertura',
    0,
    0,
    'Escucha el énfasis de la primera frase. Comprueba qué problema plantea la imagen y qué cambia al empezar la historia.'
  );
  const moves = frames.moves || [];
  const move = moves.find(([at]) => at >= (tl.scenes[1]?.from ?? 60)) || moves[0];
  if (move)
    add(
      'Acción',
      108.3,
      move[0] + Math.min(7, Math.floor((move[1] - move[0]) / 2)),
      'Sigue el objeto que se mueve. Fíjate en el instante en que la voz nombra la acción y en lo que permanece visible.'
    );
  const beats = score.scenes
    .flatMap((scene, i) =>
      scene.beats.map((beat) => ({
        at: tl.scenes[i].from + beat.a,
        n: Object.keys(beat.starts || {}).length,
        last: tl.scenes[i].from + Math.max(...Object.values(beat.starts || {})),
        until: tl.scenes[i].from + beat.b,
      }))
    )
    .sort((a, b) => b.n - a.n);
  const dense = beats[0];
  const cards = score.scenes.flatMap((scene, i) => (scene.exam ?? []).map((c) => tl.scenes[i].from + c.a));
  const detail = cards.find((f) => f > 30) ?? (dense?.n ? dense.at : tl.scenes[1]?.from);
  if (detail != null)
    add(
      'Explicación',
      128.53,
      detail,
      'Identifica las cantidades y sus unidades. Comprueba que se pueden relacionar sin tener que volver atrás.',
      beats.find((b) => b.at === detail)
    );
  if (dense?.n >= 3 && dense.at !== detail) {
    add(
      'Cifras',
      149.833,
      dense.at,
      'Comprueba la lectura en voz alta de cifras, unidades y porcentajes, y el tiempo para seguir el cálculo.',
      dense
    );
  }
  for (const [i, q] of tl.questions.entries()) {
    add(
      tl.questions.length === 1 ? 'Pregunta' : 'Pregunta ' + (i + 1),
      i === 0 ? 165.93 : 248.43,
      q.from - 12,
      'Lee todas las opciones. Cuenta cinco segundos desde el final de la pregunta y comprueba cuándo aparecen la solución y el distractor.'
    );
  }
  const tail = Math.max(0, tl.durationInFrames - 345);
  const lastCard = cards.findLast((frame) => frame >= tail && frame + 8 < tl.durationInFrames);
  add(
    'Cierre',
    283.9,
    lastCard != null ? lastCard + 7 : tail,
    'Compara la última frase con la primera. Escucha el timbre, las pausas y la salida de la música.'
  );
  return points;
}

export async function pairedTakes(selected, records, dir, hash) {
  const ids = Object.keys(selected);
  if (!ids.length || ids.length !== Object.keys(records).length) return false;
  for (const id of ids) {
    const pair = records[id];
    if (
      !/^[a-zA-Z0-9_-]+$/.test(id) ||
      !Array.isArray(pair) ||
      pair.length !== 2 ||
      !pair.some((r) => r.source === selected[id].sha256) ||
      pair[0].letter !== 'A' ||
      pair[1].letter !== 'B' ||
      !pair.every((r) => Number.isFinite(r.lufs)) ||
      Math.abs(pair[0].lufs - pair[1].lufs) > 0.04
    )
      return false;
    for (const { letter, sha256 } of pair) {
      const file = join(dir, id + '-' + letter + '.wav');
      if (!existsSync(file) || (await hash(file)) !== sha256) return false;
    }
  }
  return true;
}

export async function listeningSources({ evidence, frames, delivered, hash, local }) {
  const panel = evidence?.listening;
  if (!panel) return null;
  const dir = join(delivered, 'blender/media/audio');
  const voice = join(dir, 'Voz.wav'),
    mix = join(dir, 'Mezcla.wav');
  check(
    (await hash(voice)) === panel.voice && (await hash(mix)) === panel.mix,
    'Las pistas de escucha no corresponden a esta revisión'
  );
  check(
    panel.points?.length > 0 &&
      panel.points.every(
        ({ start, end, label }) =>
          Number.isInteger(start) &&
          Number.isInteger(end) &&
          start >= 0 &&
          end <= frames &&
          start < end &&
          typeof label === 'string' &&
          label.trim()
      ),
    'Pasaje fuera del montaje'
  );
  return { voice: local(voice), mix: local(mix), points: panel.points };
}

// Parts of each still span that no exempt span covers (stillness.py `_subtract`).
function outside(spans, exempt) {
  return spans.flatMap(([a, b]) =>
    exempt.reduce(
      (pieces, [x, y]) =>
        pieces.flatMap(([p, q]) =>
          y <= p || x >= q
            ? [[p, q]]
            : [...(x > p ? [[p, x]] : []), ...(y < q ? [[y, q]] : [])]
        ),
      [[a, b]]
    )
  );
}

// The stillness panel is a warning aid. Anything missing or odd just hides it; it never blocks a review.
export function stillnessPanel(frames, { logs, local, exists = existsSync }) {
  const s = frames?.stillness;
  const ok = (name, file) => typeof name === 'string' && name === 'quietud/' + file && exists(join(logs, name));
  if (!s?.summary || !ok(s.band, 'banda.png') || !Number.isFinite(s.duration) || s.duration <= 0) return null;
  const sheet = ok(s.sheet, 'hoja.jpg') ? local(join(logs, s.sheet)) : null;
  return {
    summary: s.summary,
    reference: s.reference,
    compositions: s.compositions,
    duration: s.duration,
    pending: Boolean(s.pending),
    informative: Boolean(s.informative),
    spans: s.spans ?? [],
    exempt: s.exempt ?? [],
    // Still time that counts, up to 10 s (longer spans are summary.overTen), as the band paints it in amber.
    quiet: outside(s.spans ?? [], s.exempt ?? []).filter(([a, b]) => b - a <= 10),
    band: local(join(logs, s.band)),
    sheet,
  };
}

export async function makeComparison({ root, home, folder, slug, timeline, review, hash }) {
  const delivered = join(home, 'entrega');
  const control = read(join(home, 'control.json'));
  check(control.media.renderedHash === review.sha256 && !review.preview, 'El máster de la comparación ha cambiado');
  if (control.evidence) {
    const board = join(delivered, 'blender');
    check(
      (await hash(join(board, 'guion.json'))) === control.evidence.script &&
        (await hash(join(board, 'montaje.json'))) === control.evidence.score,
      'Comprueba el guion y el montaje del editable antes de contrastarlo'
    );
  }
  const score = read(join(delivered, 'blender/montaje.json'));
  const title = read(join(delivered, 'blender/guion.json')).title;
  const points = comparisonPoints(timeline, control.frames, score);
  const local = (path) => relative(folder, path).split(sep).map(encodeURIComponent).join('/');
  function media(directory, name) {
    return {
      mp4: local(join(directory, name + '.mp4')),
      cc: readFileSync(join(directory, name + '-captions.vtt')).toString('base64'),
    };
  }
  let reference = null;
  const original = join(root, 'video/hora-arcedo/out');
  const record = join(original, 'blender/check/entrega.json');
  if (existsSync(record)) {
    try {
      const ledger = read(record);
      for (const file of ['hora-arcedo.mp4', 'hora-arcedo-captions.vtt'])
        check((await hash(join(original, file))) === ledger[file].sha256, 'Referencia distinta de la entrega');
      reference = media(original, 'hora-arcedo');
    } catch {
      /* Prefer the published link to a partial or changed copy. */
    }
  }
  const auditions = [];
  const homeTakes = join(home, 'logs', control.run, 'tomas.json');
  const audition = join(home, 'audicion');
  if (existsSync(audition) && existsSync(homeTakes)) {
    const selected = read(homeTakes);
    for (const dir of readdirSync(audition)) {
      if (!/^[a-f0-9]{12}$/.test(dir)) continue;
      try {
        const records = read(join(audition, dir, 'niveles.json'));
        const page = join(audition, dir, 'index.html');
        const ids = Object.keys(selected);
        if (!existsSync(page) || !(await pairedTakes(selected, records, join(audition, dir), hash))) continue;
        const matched = ids.filter((id) => records[id][0].source === records[id][1].source).length;
        auditions.push({ url: local(page), matched, total: ids.length });
      } catch {
        /* Ignore incomplete auditions. */
      }
    }
  }
  const data = {
    title,
    slug,
    scope: control.scope,
    points,
    reference,
    local: media(delivered, slug),
    auditions,
    listening: await listeningSources({
      evidence: control.evidence,
      frames: control.media.frames,
      delivered,
      hash,
      local,
    }),
    stillness: stillnessPanel(control.frames, { logs: join(home, 'logs', control.run), local }),
    frames: control.media.frames,
    seconds: control.media.seconds,
    lufs: control.media.lufs,
    dbtp: control.media.dbtp,
    cps: control.media.maxCps,
    digest: review.sha256,
    cues: review.cues,
    alerts: Object.keys(control.voiceAlerts),
  };
  const html = readFileSync(new URL('../../studio/compare.html', import.meta.url), 'utf8').replace('%%DATA%%', () =>
    JSON.stringify(data).replaceAll('<', '\\u003c')
  );
  const file = join(folder, 'comparar.html');
  writeFileSync(file, html);
  return { file, points: points.length, localReference: !!reference, passages: data.listening?.points.length || 0 };
}

// The navigation buttons include a little lead-in for playback. Hold the action near its mark,
// and let the other panels settle before inspecting the headings, figures and subtitles.
export function sampleSeconds(point, side, duration) {
  const offset = point.label === 'Acción' ? 0.1 : 2;
  const chosen =
    side === 'local' && Number.isFinite(point.settled) ? point.settled : Number((point[side] + offset).toFixed(3));
  return Math.min(Math.max(0, duration - 1 / 30), chosen);
}

async function capturePair(page, folder, index, size) {
  const item = await page.locator('#data').evaluate((el, i) => JSON.parse(el.textContent).points[i], index);
  const clips = page.locator('#pair video');
  const durations = await clips.evaluateAll((videos) => videos.map((v) => v.duration));
  const times = { ntp: sampleSeconds(item, 'ntp', durations[0]), local: sampleSeconds(item, 'local', durations[1]) };
  await clips.evaluateAll((videos, times) => {
    for (const v of videos) v.currentTime = times[v.closest('#pilot') ? 'local' : 'ntp'];
  }, times);
  await page.waitForFunction(
    (times) =>
      [...document.querySelectorAll('#pair video')].every(
        (v) =>
          v.readyState >= 2 &&
          v.paused &&
          !v.seeking &&
          Math.abs(v.currentTime - times[v.closest('#pilot') ? 'local' : 'ntp']) < 0.042
      ),
    times
  );
  const bounds = await clips.evaluateAll((videos) =>
    videos.map((v) => {
      const { width, top } = v.getBoundingClientRect();
      return { width, top };
    })
  );
  check(
    bounds.every((p) => Math.abs(p.width - size) < 1 && Math.abs(p.top - bounds[0].top) < 1),
    'La referencia y el piloto no están alineados a ' + size + ' px'
  );
  const file = 'par-' + size + '-' + String(index + 1).padStart(2, '0') + '.png';
  await page.locator('#pair').screenshot({ path: join(folder, file) });
  return { file, size, label: item.label, ...times };
}

export async function inspectComparison(page, comparison, folder, detail) {
  const count = comparison.localReference ? 2 : 1;
  const { pathToFileURL } = await import('node:url');
  await page.setViewportSize({ width: 1440, height: 960 });
  await page.goto(pathToFileURL(comparison.file).href);
  await page.waitForFunction((count) => {
    const clips = [...document.querySelectorAll('video')];
    return (
      clips.length === count &&
      clips.every((v) => v.readyState >= 2 && [...v.textTracks].some((t) => t.mode === 'showing' && t.cues?.length))
    );
  }, count);
  check((await page.locator('#tasks button').count()) === comparison.points, 'Faltan pasajes de comparación');
  const activate = async (index) => {
    await page.locator('#tasks button').nth(index).press('Enter');
    await page.waitForFunction((index) => {
      const point = JSON.parse(document.getElementById('data').textContent).points[index];
      return [...document.querySelectorAll('video')].every(
        (v) => v.paused && !v.seeking && Math.abs(v.currentTime - point[v.closest('#pilot') ? 'local' : 'ntp']) < 0.042
      );
    }, index);
  };
  if (comparison.passages) {
    const group = page.locator('#stems .listen-row');
    check((await group.count()) === comparison.passages, 'Faltan pasajes de audio');
    await page.waitForFunction(() => {
      const clips = [...document.querySelectorAll('#stems audio')];
      const data = JSON.parse(document.getElementById('data').textContent);
      return (
        clips.length === 3 && clips.every((a) => a.readyState >= 1 && Math.abs(a.duration - data.frames / 30) < 0.06)
      );
    });
    const first = group.first().locator('button');
    for (const index of [0, 1, 2]) {
      await first.nth(index).press('Enter');
      await page.waitForFunction((index) => {
        const clips = [...document.querySelectorAll('#stems audio')];
        const point = JSON.parse(document.getElementById('data').textContent).listening.points[0];
        return (
          clips.every((v, i) =>
            i === index
              ? !v.paused && !v.seeking && v.currentTime >= point.start / 30 && v.currentTime < point.end / 30
              : v.paused
          ) && [...document.querySelectorAll('video')].every((v) => v.paused)
        );
      }, index);
    }
    await first.nth(2).press('Enter');
    await page.waitForFunction(() => [...document.querySelectorAll('#stems audio')].every((a) => a.paused));
    await group.last().locator('button').first().press('Enter');
    await page.waitForFunction(() => !document.querySelector('#stems audio').paused);
    await activate(0);
    check(
      await page.locator('#stems audio').evaluateAll((clips) => clips.every((a) => a.paused)),
      'Sigue sonando una pista al cambiar de pasaje'
    );
  }
  await activate(Math.min(1, comparison.points - 1));
  check(
    await page
      .locator('video')
      .evaluateAll((videos) =>
        videos.every(
          (v) =>
            !v.controls &&
            v.nextElementSibling?.classList.contains('transport') &&
            v.getBoundingClientRect().bottom <= v.nextElementSibling.getBoundingClientRect().top + 0.5
        )
      ),
    'Los controles tapan la imagen'
  );
  const audio = page.locator('#audio');
  await audio.press('Home');
  await page.waitForFunction(() => [...document.querySelectorAll('video')].every((v) => v.muted && v.volume === 0));
  await audio.press('End');
  await page.waitForFunction(() => [...document.querySelectorAll('video')].every((v) => !v.muted && v.volume === 1));
  const buttons = page.locator('#pilot .transport button');
  await buttons.first().press('Enter');
  await page.waitForFunction(() => !document.querySelector('#pilot video').paused);
  await buttons.last().press('Enter');
  await page.waitForFunction(() => document.querySelector('#pilot video').paused);
  await activate(Math.min(1, comparison.points - 1));
  if (detail) await page.screenshot({ path: join(folder, 'comparacion.png'), fullPage: true });
  const samples = [];
  for (const size of [480, 800]) {
    if (detail && comparison.localReference)
      await page.setViewportSize({ width: size === 800 ? 1800 : 1120, height: 980 });
    await page.locator('button[data-size="' + size + '"]').press('Enter');
    const exact = await page
      .locator('video')
      .evaluateAll((clips, size) => clips.every((v) => Math.abs(v.getBoundingClientRect().width - size) < 1), size);
    check(exact, 'Ancho de comparación incorrecto · ' + size);
    if (detail && comparison.localReference) {
      for (let i = 0; i < comparison.points; i++) {
        await activate(i);
        samples.push(await capturePair(page, folder, i, size));
      }
    }
  }
  await page.setViewportSize({ width: 480, height: 950 });
  await activate(comparison.points - 1);
  check(
    await page.evaluate(
      () => document.documentElement.scrollWidth <= innerWidth && document.getElementById('error').hidden
    ),
    'No se puede consultar la comparación en móvil'
  );
  if (detail) await page.screenshot({ path: join(folder, 'comparacion-480.png'), fullPage: true });
  return {
    points: comparison.points,
    localReference: comparison.localReference,
    passages: comparison.passages,
    widths: [480, 800],
    samples,
  };
}
