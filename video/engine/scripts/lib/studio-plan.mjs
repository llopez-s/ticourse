// Cheap checks before loading Blender, ASR or the voice model. Actual durations and
// pixels are checked again after synthesis and when reopening the editable.
import { readFileSync } from 'node:fs';
import { requireQuality as check } from './blender-quality.mjs';

const { actions, mixes } = JSON.parse(readFileSync(new URL('../../studio/library.json', import.meta.url), 'utf8'));
// Any other key is a typo: «emotion» would silently leave the take neutral.
const takeKeys = ['seed', 'spoken', 'tempo', 'breath', 'captionBreaks', 'emocion', 'reveal'];
// Norte's intonation examples, shared with studio/emociones.py. «neutra» is the original reference.
const emotions = Object.keys(JSON.parse(readFileSync(new URL('../../studio/emociones.json', import.meta.url), 'utf8')));
export const NEUTRAL = 'neutra';
const record = (x) => x !== null && typeof x === 'object' && !Array.isArray(x);
const text = (s) => typeof s === 'string' && Boolean(s.trim());
const within = (value, lo, hi) => Number.isFinite(value) && value >= lo && value <= hi;
const token = (s) =>
  s
    .toLowerCase()
    .normalize('NFD')
    .replace(/[^a-z0-9]/g, '');
const styles = ['normal', 'formula', 'steps', 'times', 'levers', 'closing', 'question', 'warning'];
// Version 2 fields of 2026-12-22. Python checks their limits; here, only their shape and their spoken words.
const modernFields = ['transition', 'shots', 'data', 'emphasis', 'enter', 'rowCues'];
const dataKinds = ['cifra', 'barras', 'linea'];
const syncTargets = new Set(['top', 'bottom', 'line', 'detail', 'conversion', 'step1', 'step2']);

export function checkMix(options = {}) {
  check(record(options) && Object.hasOwn(mixes, options.profile ?? 'claro'), 'Perfil de mezcla no válido');
  const profile = mixes[options.profile ?? 'claro'];
  const { musicDb = 0, fxGain = 1, musicEnergy = 0.4 } = options;
  check(Number.isFinite(musicDb) && within(profile.bedLufs + musicDb, -31, -21), 'Nivel musical fuera de rango');
  check(Number.isFinite(fxGain) && within(profile.fxGain * fxGain, 0.1, 1.25), 'Nivel de efectos fuera de rango');
  check(within(musicEnergy, 0, 1), 'Energía musical fuera de rango');
}

export function checkTake(id, cfg, display) {
  check(record(cfg), 'Ajuste de voz no válido · ' + id);
  for (const name of Object.keys(cfg))
    check(takeKeys.includes(name), 'Ajuste de toma desconocido · ' + id + ' · ' + name + '. Usa ' + takeKeys.join(', '));
  if (Object.hasOwn(cfg, 'emocion'))
    check(
      cfg.emocion === NEUTRAL || emotions.includes(cfg.emocion),
      'Emoción desconocida · ' + id + ' · ' + cfg.emocion + '. Usa ' + [NEUTRAL, ...emotions].join(', ')
    );
  if (Object.hasOwn(cfg, 'breath')) {
    check(Array.isArray(cfg.breath), 'Atenuaciones no válidas · ' + id);
    let last = 0;
    for (const span of cfg.breath) {
      check(Array.isArray(span) && span.length === 3 && span.every(Number.isFinite), 'Atenuación no válida · ' + id);
      const [a, b, db] = span;
      check(a >= last && b - a > 0.06 && b - a < 1 && db > 0 && db <= 12, 'Atenuación fuera de rango o solapada · ' + id);
      last = b;
    }
  }
  if (Object.hasOwn(cfg, 'captionBreaks')) {
    const parts = cfg.captionBreaks;
    check(
      Array.isArray(parts) && parts.length && parts.every(text) && parts.join(' ').replace(/\s+/g, ' ') === display,
      'La corrección cambia el guion · ' + id
    );
    for (const part of parts) {
      const lines = part.split('\n');
      check(
        lines.length <= 2 && lines.every((s) => s.trim() && s.trim() === s && [...s].length <= 42),
        'Salto de subtítulo no válido · ' + id
      );
    }
  }
}

function checkModel(id, component, model) {
  const params = component.options ?? {};
  check(Object.hasOwn(actions, model), 'Maqueta desconocida · ' + id);
  check(record(params) && Object.values(params).every(Number.isFinite), 'Parámetro de maqueta no numérico · ' + id);
  for (const name of Object.keys(params)) {
    check(
      ['scale', 'angle', 'elevation', 'width'].includes(name) ||
        (name === 'units' && ['network', 'switches', 'balanceo'].includes(model)),
      'Parámetro de maqueta desconocido · ' + id + ' · ' + name
    );
    if (['width', 'scale'].includes(name)) check(params[name] > 0, 'Tamaño no válido · ' + id);
    if (name === 'units')
      check(
        Number.isSafeInteger(params.units) && params.units > 0 && (model !== 'balanceo' || params.units >= 2 && params.units <= 4),
        'Número de unidades no válido · ' + id
      );
  }
  if (Object.hasOwn(component, 'scale'))
    check(Number.isFinite(component.scale) && component.scale > 0, 'Escala de montaje no válida · ' + id);
}

// Check only a literal division with one consistent unit and a percentage.
// Symbolic expressions and unit conversions still need an editorial calculation.
function checkPercentage(top, bottom, result, here) {
  if (!result) return;
  check(text(result), 'Resultado sin texto · ' + here);
  const target = /^(\d+(?:,(\d+))?)\s*%$/u.exec(result);
  if (!target) return;
  function sum(terms) {
    let unit,
      total = 0;
    for (const term of terms.split('+')) {
      const m = /^(\d+(?:[\s\u202f]\d{3})*(?:,\d+)?)\s*(\p{L}*)$/u.exec(term.trim());
      if (!m || (unit !== undefined && unit !== m[2])) return;
      unit = m[2];
      total += Number(m[1].replace(/\s/g, '').replace(',', '.'));
    }
    return { unit, total };
  }
  const a = sum(top),
    b = sum(bottom);
  if (!a || !b || a.unit !== b.unit) return;
  const scale = 10 ** (target[2]?.length ?? 0);
  const stated = Number(target[1].replace(',', '.'));
  check(
    b.total > 0 && Math.abs((100 * a.total) / b.total - stated) <= 0.5 / scale + 1e-10,
    'Porcentaje incoherente · ' + here
  );
}

function checkBoard(id, art, takes) {
  if (art.proposals != null || art.ask != null || art.prompt != null) {
    check(
      takes.some((t) => t.question) &&
        text(art.ask) &&
        text(art.prompt) &&
        Array.isArray(art.proposals) &&
        art.proposals.length === 2 &&
        art.proposals.every(text),
      'Se necesitan una pregunta y dos propuestas · ' + id
    );
  }
  if (art.after != null) {
    const a = art.after;
    check(
      takes.some((t) => t.question) && record(a) && [a.top, a.bottom, a.note, a.result].every(text),
      'Resolución incompleta · ' + id
    );
    if (a.equalPercent) {
      for (const row of [a.top, a.bottom]) {
        const operands = row.split('/');
        check(operands.length === 2 && operands.every(text), 'Falta una fracción · ' + id);
        checkPercentage(...operands, a.result, id);
      }
    }
  }
}

// The spoken words of the version 2 fields of a beat, once their shape is known to be right.
function modernWords(beat, version, here) {
  const used = modernFields.filter((name) => beat[name] != null);
  const extra = used[0] ?? (beat.layout === 'datos' ? 'La composición «datos»' : beat.style === 'cifra' ? 'El estilo «cifra»' : null);
  if (!extra) return [];
  check(version >= 2, extra + ' exige la versión 2 del diseño · ' + here);
  const { data } = beat,
    rowCues = beat.rowCues ?? {};
  const stage = beat.layout === 'datos',
    side = beat.style === 'cifra';
  if (stage || side || data != null) {
    check(data != null, 'Falta data en el paso · ' + here);
    check(record(data) && dataKinds.includes(data.kind), 'Dato desconocido · ' + (data.kind ?? 'sin kind') + '. Usa ' + dataKinds.join(', ') + ' · ' + here);
    check(
      stage || (side && (beat.layout ?? 'lateral') === 'lateral'),
      'data va en la composición «datos», o en lateral con el estilo «cifra» · ' + here
    );
    check(stage || data.kind === 'cifra', 'Solo la cifra cabe en lateral · usa la composición «datos» · ' + here);
  }
  const items = (list, name) => {
    check(Array.isArray(list) && list.every(record), name + ' es una lista de objetos · ' + here);
    return list.map((item) => item.word);
  };
  check(record(rowCues), 'rowCues lleva el número de cada fila y su palabra · ' + here);
  return [
    data?.word,
    ...items(data?.rows ?? [], 'data.rows'), // bars
    ...items(data?.items ?? [], 'data.items'), // milestones
    ...items(beat.emphasis ?? [], 'emphasis'),
    ...items(beat.shots ?? [], 'shots'),
    ...Object.values(rowCues),
  ];
}

// `version` is the design's: version 2 adds the diagram and figure styles. Its other fields (layout, keys, move, pins,
// rings, travel, still, second, nodes, edges, marks...) pass untouched; Python checks them in detail.
export function checkScene({ id, art, takes }, version = 1) {
  if (!art) return;
  check(record(art) && Array.isArray(art.beats ?? []), 'Estructura de planos no válida · ' + id);
  let current = art.model ?? 'network';
  checkModel(id, art, current);
  checkBoard(id, art, takes);
  const anchors = new Map();
  for (const take of takes) {
    for (const cue of take.cues) anchors.set(cue.id, take.display.split(/\s+/).slice(cue.displayIndex).map(token));
  }
  for (const beat of art.beats ?? []) {
    check(record(beat) && anchors.has(beat.at), 'El rótulo necesita una marca incluida en el montaje · ' + id);
    const here = id + ' · ' + beat.at;
    check(!Object.hasOwn(beat, 'reveal'), 'reveal va en design.takes[<toma>].reveal, no en un paso · ' + here);
    current = beat.model ?? current;
    checkModel(here, beat, current);
    check(!beat.options || beat.model, 'Indica la maqueta para aplicar sus parámetros · ' + here);
    const style = beat.style ?? 'normal';
    const spoken = modernWords(beat, version, here);
    const known = styles.includes(style) || (['diagram', 'cifra'].includes(style) && version >= 2);
    check(known && text(beat.big), 'Falta un rótulo o el estilo no es válido · ' + here);
    if (style === 'diagram')
      check(beat.layout === 'diagrama', 'Un diagrama usa la composición «diagrama» con el estilo «diagram» · ' + here);
    if (style === 'formula') {
      check([beat.detail, beat.top, beat.bottom].every(text), 'Fracción incompleta · ' + here);
      checkPercentage(beat.top, beat.bottom, beat.result, here);
    }
    if (['steps', 'times'].includes(style) && beat.rows)
      check(
        Array.isArray(beat.rows) &&
          within(beat.rows.length, 1, 3) &&
          beat.rows.every((row) => Array.isArray(row) && row.length === 2 && row.every(text)),
        'Pasos incompletos · ' + here
      );
    else if (['steps', 'times', 'levers'].includes(style)) check(text(beat.detail), 'Falta la explicación · ' + here);
    if (beat.comparison)
      check(
        Array.isArray(beat.comparison) &&
          beat.comparison.length === 2 &&
          beat.comparison.every((s) => typeof s === 'string'),
        'Comparación incompleta · ' + here
      );
    const sync = beat.sync ?? {},
      poses = beat.actionCues ?? {};
    check(
      record(sync) && record(poses) && Object.keys(sync).every((name) => syncTargets.has(name)),
      'Entrada no válida · ' + here
    );
    const words = anchors.get(beat.at);
    for (const word of [beat.word, beat.resultAt, ...Object.values(sync), ...Object.values(poses), ...spoken]) {
      if (word !== undefined)
        check(text(word) && token(word) && words.includes(token(word)), 'No se encuentra «' + word + '» desde ' + here);
    }
    if (beat.motion || beat.firstPose != null || Object.keys(poses).length) {
      check(Object.hasOwn(actions[current], beat.motion), 'Acción desconocida · ' + current + ' · ' + here);
      const [start, end] = actions[current][beat.motion];
      const first = beat.firstPose ?? start;
      check(
        Number.isInteger(first) &&
          within(first, start, end) &&
          Object.keys(poses).every((f) => /^[1-9]\d*$/.test(f) && within(Number(f), first, end)),
        'Pose fuera de la acción · ' + here
      );
    }
  }
}

// Variety is advice, not a gate: an explanatory scene with no 3D action, or that never changes composition in a
// version 2 design, reads as a static slide. Questions are left out, since their panel covers the scene.
export function varietyWarnings(scenes, version = 1) {
  const out = [];
  for (const scene of scenes) {
    const beats = scene.art?.beats ?? [];
    if (!beats.length || scene.takes.some((t) => t.question)) continue;
    if (!beats.some((b) => b.motion)) out.push('Variedad · escena sin acción 3D · ' + scene.id);
    if (version >= 2 && new Set(beats.map((b) => b.layout ?? 'lateral')).size < 2)
      out.push('Variedad · escena con una sola composición · ' + scene.id);
  }
  return out;
}

// How the montage resources are spread, version 2 only: one transition for every change of maquette, emphasis
// everywhere, or too much at once in a step. A step without a maquette (diagram or data) leaves none to replace.
const SAME_TRANSITIONS = 4;
const EMPHASIS_SHARE = 0.4;
const STEP_RESOURCES = 3;
const resources = ['shots', 'emphasis', 'travel', 'stamps', 'pins', 'rings'];
const withoutModel = (beat) => ['diagrama', 'datos'].includes(beat.layout);
function montageWarnings(scenes) {
  const out = [],
    changes = [];
  let steps = 0,
    stressed = 0;
  for (const { id, art } of scenes) {
    let model = art?.model ?? 'network',
      shown = null,
      layout = null;
    for (const beat of art?.beats ?? []) {
      model = beat.model ?? model;
      const next = withoutModel(beat) ? null : model,
        before = layout;
      layout = beat.layout ?? 'lateral';
      // Between two compositions, or in `doble`, there is no other transition to choose.
      if (shown && next && shown !== next && before === layout && layout !== 'doble') changes.push(beat.transition ?? 'fundido');
      shown = next;
      steps += 1;
      if (beat.emphasis?.length) stressed += 1;
      const used = resources.filter((name) => beat[name]?.length);
      if (used.length > STEP_RESOURCES) out.push('Variedad · paso recargado · ' + id + ' · ' + beat.at + ' · ' + used.join(', '));
    }
  }
  if (steps >= ENOUGH_STEPS && stressed / steps > EMPHASIS_SHARE)
    out.unshift('Variedad · demasiados énfasis · ' + stressed + ' de ' + steps + ' pasos');
  if (changes.length >= SAME_TRANSITIONS && new Set(changes).size === 1)
    out.unshift('Variedad · siempre la misma transición · ' + changes[0] + ' · ' + changes.length + ' cambios');
  return out;
}

// The same advice for the whole selection, version 2 only. NTP shows a new maquette every 23 s; the floor asked here
// is one per 100 spoken words (about 40 s). Diagrams, data and declared still steps do not count as steps without action.
// A later stage of the same action (another firstPose) is new movement, and what an answer shows counts as seen.
const WORDS_PER_MODEL = 100;
const MODEL_SHARE = 0.3;
const ACTION_SHARE = 0.8;
const ACTION_REPEATS = 2;
const ENOUGH_STEPS = 4;
export function episodeVariety(scenes, version = 1) {
  if (version < 2) return [];
  const models = new Map(),
    motions = new Map(),
    seen = new Set();
  const add = (map, name) => map.set(name, (map.get(name) ?? 0) + 1);
  const play = (model, { motion, firstPose }) => {
    const later = firstPose != null && firstPose !== actions[model]?.[motion]?.[0];
    add(motions, model + '.' + motion + (later ? ' desde ' + firstPose : ''));
  };
  let words = 0,
    steps = 0,
    moving = 0;
  for (const { art, takes } of scenes) {
    words += takes.flatMap((t) => t.display.split(/\s+/).filter(Boolean)).length;
    if (!art) continue;
    let model = art.model ?? 'network';
    for (const beat of art.beats ?? []) {
      model = beat.model ?? model;
      if (withoutModel(beat)) continue;
      seen.add(model);
      if (beat.second?.model) seen.add(beat.second.model);
      if (beat.motion) play(model, beat);
      if (beat.still) continue;
      steps += 1;
      add(models, model);
      if (beat.motion) moving += 1;
    }
    // The answer shows the maquette in use when the question comes in, unless `after` takes its place.
    const told = new Set();
    for (const { question, cues } of takes) {
      if (question && !art.after) {
        const before = (art.beats ?? []).filter((b) => b.model && told.has(b.at)).at(-1);
        const shown = before?.model ?? art.model ?? 'network';
        seen.add(shown);
        if (question.reveal?.motion) play(shown, question.reveal);
      }
      for (const cue of cues ?? []) told.add(cue.id);
    }
  }
  const montage = montageWarnings(scenes);
  if (!seen.size) return montage;
  const out = [],
    wanted = Math.ceil(words / WORDS_PER_MODEL);
  if (seen.size < wanted) out.push('Variedad · pocas maquetas · ' + seen.size + ' de ' + wanted);
  if (steps >= ENOUGH_STEPS) {
    for (const [name, n] of models)
      if (n > 2 && n / steps > MODEL_SHARE)
        out.push('Variedad · maqueta demasiado repetida · ' + name + ' · ' + n + ' de ' + steps + ' pasos');
    if (moving / steps < ACTION_SHARE) out.push('Variedad · pocos pasos con acción 3D · ' + moving + ' de ' + steps);
  }
  for (const [name, n] of motions)
    if (n > ACTION_REPEATS) out.push('Variedad · acción repetida · ' + name + ' · ' + n + ' veces');
  return [...out, ...montage];
}

// Generated locally by preparar. Source wording and identifiers stay together.
export function directionSheet(plan) {
  const clean = (val) =>
    String(val).replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('|', '\\|').replace(/\s+/g, ' ').trim();
  const list = [
    '# ' + clean(plan.title),
    '',
    'Desglose generado para ' + plan.scope + ' · ' + plan.manifest.track + ' · ' + plan.manifest.slug + '.',
    'Edita el diseño JSON. El comando de preparación vuelve a generar esta hoja.',
    '',
    'Guion SHA-256 · ' + plan.sourceHash,
    '',
    '## Antes de grabar',
    '',
    'Confirma la voz prevista y el estado del guion. Decide qué cambia en el plano, qué debe seguir visible y qué podrá resolver el alumno al final.',
    '',
    '| Maqueta | Acción y poses |',
    '| --- | --- |',
  ];
  for (const [name, clips] of Object.entries(actions))
    list.push(
      '| ' +
        name +
        ' | ' +
        Object.entries(clips)
          .map(([k, [a, b]]) => k + ' ' + a + '–' + b)
          .join(' · ') +
        ' |'
    );
  for (const scene of plan.scenes) {
    list.push('', '## ' + scene.id + ' · ' + clean(scene.title), '');
    if (!scene.art?.beats?.length) list.push('Falta dirigir el movimiento y los rótulos de esta escena.', '');
    for (const take of scene.takes) {
      list.push('### ' + take.id + ' · pausa de ' + take.pauseMs + ' ms', '', clean(take.display), '');
      if (take.display !== take.spoken) list.push('Lectura de Norte · ' + clean(take.spoken), '');
      if (take.emocion) list.push('Emoción de Norte · ' + clean(take.emocion), '');
      if (take.scriptedSpoken)
        list.push('Contrasta la pronunciación alternativa con el guion · ' + clean(take.scriptedSpoken), '');
      if (take.intercept) list.push('Mensaje de la simulación · ' + clean(take.intercept.text), '');
      if (take.exam) list.push('Para el examen · ' + clean(take.exam.text) + ' · ' + take.exam.holdSec + ' s', '');
      if (take.question) {
        const q = take.question;
        list.push('Decisión · ' + clean(q.q) + ' · ' + (q.countdownMs ?? 5000) / 1000 + ' s para responder.', '');
        for (const [i, answer] of q.options.entries())
          list.push('- ' + String.fromCharCode(65 + i) + '. ' + clean(answer));
        list.push('', 'Revelación · ' + q.revealAt + ' · ' + clean(q.why), '');
      }
      if (take.cues.length) {
        list.push('| Marca | Desde | Sonido | Acción o rótulo |', '| --- | --- | --- | --- |');
        for (const c of take.cues) {
          const words = take.display
            .split(/\s+/)
            .slice(c.displayIndex, c.displayIndex + 5)
            .join(' ');
          const beats = scene.art?.beats?.filter((b) => b.at === c.id) ?? [];
          const visual = beats.map((b) => [b.motion, b.word, b.big].filter(Boolean).join(' · ')).join(' / ');
          list.push(
            '| ' + [c.id, words || 'Fin de toma', plan.sfx[c.id] ?? '—', visual || '—'].map(clean).join(' | ') + ' |'
          );
        }
        list.push('');
      }
    }
  }
  if (plan.warnings.length) list.push('## Para revisar', '', ...plan.warnings.map((x) => '- ' + clean(x)), '');
  return list.join('\n');
}
