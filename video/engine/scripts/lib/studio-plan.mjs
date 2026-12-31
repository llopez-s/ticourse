// Cheap checks before loading Blender, ASR or the voice model. Actual durations and
// pixels are checked again after synthesis and when reopening the editable.
import { readFileSync } from 'node:fs';
import { isDeepStrictEqual } from 'node:util';
import { requireQuality as check } from './blender-quality.mjs';

const { actions, mixes, anchors: anchorsOf } = JSON.parse(readFileSync(new URL('../../studio/library.json', import.meta.url), 'utf8'));
// Any other key is a typo: «emotion» would silently leave the take neutral.
const takeKeys = ['seed', 'spoken', 'tempo', 'breath', 'captionBreaks', 'emocion', 'acento', 'reveal'];
// The intonation examples every voice has, shared with studio/emociones.py. «neutra» is the original reference.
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
// Version 2 fields of 2026-12-22.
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
  // Only someone who has heard the take can overrule the «c/z» check of studio/acento.py.
  if (Object.hasOwn(cfg, 'acento')) check(cfg.acento === 'escuchado', 'El acento solo admite «escuchado» · ' + id);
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

// The limits that studio/transitions.py, shots.py, datos.py, emphasis.py and diagram.py always refuse, whatever the
// voice lasts and the labels measure, so a design does not fail after the synthesis. Same messages as there.
// What depends on real times or on measured text stays in Python.
const transitionKinds = ['fundido', 'empuje', 'relevo', 'cortina'];
const wide = ['amplia', 'amplia-izquierda']; // version 3 (studio/acabado.py)
const compositions = ['lateral', 'protagonista', 'doble', 'diagrama', 'datos', ...wide];
const modelStages = ['lateral', 'protagonista', ...wide];
const frontStyles = ['normal', 'warning', 'closing'];
const tones = ['cyan', 'amber', 'coral'];
const nodeIcons = ['packet', 'envelope', 'document', 'folder', 'key', 'bell', 'person', 'shield'];
const arrangements = ['linea', 'extremos', 'pila', 'estrella'];
const marksOfEmphasis = ['subraya', 'tacha', 'marca', 'recuadra'];
const entrances = ['sube', 'lado', 'escalonada'];
const dataFields = {
  cifra: ['kind', 'from', 'to', 'unit', 'word', 'decimals', 'note'],
  barras: ['kind', 'unit', 'rows', 'max', 'decimals'],
  linea: ['kind', 'items'],
};
// Measures of studio/datos.py, in pixels: the widest scale of the bars before taking away their labels, the shortest bar,
// the way of a timeline and the gap between two of its stops, less the one that rounding may add.
const BAR_SCALE = 1652;
const BAR_MIN = 6;
const LINE_WAY = 1320;
const STOP_GAP = 51;
const undirected = ['detail', 'motion', 'second', 'comparison', 'conversion', 'focus', 'rows', 'label', 'pins', 'rings'];

// Python skips an empty field, so [], {} and '' count as absent.
const filled = (x) => (Array.isArray(x) ? x.length > 0 : record(x) ? Object.keys(x).length > 0 : Boolean(x));
const unknown = (item, allowed) => Object.keys(item).filter((name) => !allowed.includes(name)).sort();

function checkTransition(beat, here, { changed, before, last }) {
  if (!filled(beat.transition)) return;
  check(transitionKinds.includes(beat.transition), 'Transición desconocida · ' + beat.transition + '. Usa ' + transitionKinds.join(', ') + ' · ' + here);
  const stage = beat.layout ?? 'lateral';
  check(
    changed && modelStages.includes(stage) && [stage, undefined].includes(before),
    'Transición sin cambio de maqueta en la misma composición · ' + here
  );
  const shot = before !== undefined && beat.transition !== 'fundido' && last?.shots?.at(-1);
  check(!shot || shot.whole, 'El plano anterior no vuelve al conjunto · transición · ' + here);
}

function checkShots(beat, model, here, place, { changed, before: shown, opening }) {
  const { shots } = beat;
  if (!filled(shots)) return;
  check(shots.length <= 3, 'Como mucho 3 planos por paso · ' + here);
  const odd = ['pins', 'still', 'comparison', 'conversion', 'second'].find((name) => filled(beat[name]));
  check(!odd, 'Un paso con shots no lleva ' + odd + ' · ' + here);
  check(modelStages.includes(beat.layout ?? 'lateral'), 'Los planos van en lateral o en protagonista · ' + here);
  let before;
  for (const shot of shots) {
    const { anchor, zoom, whole, word } = shot;
    const extra = unknown(shot, ['anchor', 'zoom', 'whole', 'word']);
    check(!extra.length, 'Campo de plano desconocido · ' + extra.join(', ') + ' · ' + here);
    check(text(word), 'Falta la palabra del plano · ' + here);
    check(
      Object.hasOwn(shot, 'whole') ? whole === true && !Object.hasOwn(shot, 'anchor') : Object.hasOwn(shot, 'anchor'),
      'Un plano va a un ancla (anchor) o al conjunto (whole) · ' + here
    );
    if (whole) {
      check(zoom == null, 'El conjunto no lleva zoom · ' + here);
      check(before?.anchor, 'El conjunto va después de un acercamiento · ' + here);
    } else {
      check((anchorsOf[model] ?? []).includes(anchor), 'Ancla desconocida · ' + anchor + ' · ' + here);
      check(within(zoom, 1.2, 2.2), 'El zoom de un plano va de 1,2 a 2,2 · ' + anchor + ' · ' + here);
    }
    const at = place(word);
    // A new model fades in on the first word of its step, unless a transition has already brought it
    // or the scene opens with it: its picture starts a little before the voice.
    check(
      before || !changed || shown === null || at > opening || !['fundido', undefined, null, ''].includes(beat.transition),
      'El plano empieza antes de que la maqueta esté quieta · ' + word + ' abre el paso · ' + here
    );
    check(!before || at > place(before.word), 'Dos planos sin tiempo entre ellos · cada uno necesita 18 fotogramas · ' + word + ' · ' + here);
    before = shot;
  }
}

function checkData(beat, here, place) {
  const { data } = beat;
  if (data == null) return;
  const places = (value) => {
    let n = 0;
    while (n < 20 && Number(value.toFixed(n)) !== value) n += 1;
    return n;
  };
  const number = (value, what) => {
    check(Number.isFinite(value), 'Número no válido · ' + what + ' = ' + JSON.stringify(value) + '. Escríbelo sin comillas ni espacios y con punto decimal: 0.95, 8760 · ' + here);
    check(Math.abs(value) < 1e12, 'Número demasiado grande · ' + what + ' · ' + here);
  };
  const decimals = (values) => {
    const own = data.decimals ?? null;
    check(own === null || (Number.isInteger(own) && within(own, 0, 3)), 'decimals va de 0 a 3 · ' + here);
    for (const value of values)
      check(
        places(value) <= (own ?? 3),
        String(value).replace('.', ',') + ' necesita ' + places(value) + ' decimales y ' + (own === null ? 'el máximo es 3' : 'decimals dice ' + own) + ' · ' + here
      );
  };
  const fields = (item, allowed, what) => {
    const [odd] = unknown(item, allowed);
    check(!odd, 'Campo desconocido en ' + what + ' · ' + odd + '. Usa ' + allowed.join(', ') + ' · ' + here);
  };
  const entry = (item, what) => {
    check(text(item.word), 'Falta la palabra de entrada (word) · ' + what + ' · ' + here);
    place(item.word);
  };
  const members = (list, name, kind) =>
    check(Array.isArray(list) && within(list.length, 2, 5), 'Un dato «' + data.kind + '» lleva de 2 a 5 ' + kind + ' en ' + name + ' · ' + here);

  fields(data, dataFields[data.kind], 'data');
  if (data.kind === 'cifra') {
    const from = data.from === undefined ? 0 : data.from;
    number(from, 'from');
    number(data.to, 'to');
    decimals([from, data.to]);
    check(from !== data.to, 'La cifra empieza y acaba en el mismo valor · ' + here);
    check(text(data.unit), 'Falta la unidad de la cifra (unit) · ' + here);
    check(data.note == null || text(data.note), 'note es una línea de texto · ' + here);
    check(beat.layout === 'datos' || !beat.detail || !data.note, 'Debajo de la cifra va una sola línea · usa detail o note · ' + here);
    entry(data, 'cifra');
  } else if (data.kind === 'barras') {
    const { rows, max } = data;
    members(rows, 'rows', 'barras');
    check(text(data.unit), 'Falta la unidad de las barras (unit) · ' + here);
    for (const row of rows) {
      fields(row, ['label', 'value', 'word', 'color'], 'una barra');
      check(text(row.label), 'Falta el rótulo de una barra (label) · ' + here);
      const name = 'barra «' + row.label + '»';
      number(row.value, 'value de la ' + name);
      check(row.value >= 0, 'El valor de una barra no puede ser negativo · ' + name + ' · ' + here);
      check(row.color === undefined || tones.includes(row.color), 'Color de barra desconocido · ' + row.color + '. Usa ' + tones.join(', ') + ' · ' + here);
      entry(row, name);
    }
    decimals(rows.map((row) => row.value));
    const top = rows.reduce((a, b) => (b.value > a.value ? b : a));
    if (max != null) {
      number(max, 'max');
      check(max >= top.value, 'max es menor que la barra «' + top.label + '» · ' + here);
    }
    const scale = max ?? top.value;
    check(scale > 0, 'Todas las barras valen cero · esa comparación necesita otra imagen · ' + here);
    for (const { label, value } of rows)
      check(
        (BAR_SCALE * value) / scale >= BAR_MIN,
        'La barra «' + label + '» mide menos de ' + BAR_MIN + ' px · esa comparación necesita otra imagen · ' + here
      );
  } else {
    const { items } = data;
    members(items, 'items', 'hitos');
    for (const item of items) {
      fields(item, ['label', 'when', 'word', 'at'], 'un hito');
      check(text(item.label), 'Falta el rótulo de un hito (label) · ' + here);
      check(text(item.when), 'Falta cuándo ocurre (when) · hito «' + item.label + '» · ' + here);
      entry(item, 'hito «' + item.label + '»');
    }
    const scaled = items.filter((item) => item.at != null);
    check([0, items.length].includes(scaled.length), 'Pon at en todos los hitos o en ninguno · ' + here);
    for (const item of scaled) number(item.at, 'at del hito «' + item.label + '»');
    check(scaled.every((item, i) => !i || item.at > scaled[i - 1].at), 'Los hitos van en orden, con at de menor a mayor · ' + here);
    for (const [i, item] of scaled.entries())
      check(
        !i || (LINE_WAY * (item.at - scaled[i - 1].at)) / (scaled.at(-1).at - scaled[0].at) >= STOP_GAP,
        'Los hitos «' + scaled[i - 1]?.label + '» y «' + item.label + '» quedan demasiado juntos · quita at para repartirlos por igual o divide la línea en dos pasos · ' + here
      );
    for (const [i, item] of items.entries())
      check(
        !i || place(item.word) > place(items[i - 1].word),
        'El punto se queda sin tiempo para llegar · de «' + items[i - 1]?.label + '» a «' + item.label + '» · ' + here
      );
  }
}

// The labels that Board.explain writes in a step and an emphasis may go over. The figures of a counter are left out.
function labelsOf(beat, { art, title, exam }) {
  const { big, detail, data, layout = 'lateral', style } = beat;
  const own = ['steps', 'times'].includes(style) && filled(beat.rows) ? beat.rows.flat() : [big, detail];
  // A long eyebrow breaks at its dot and loses it, so an emphasis goes over one of its halves.
  if (wide.includes(layout)) return [...(beat.label ?? art.label ?? title?.toUpperCase() ?? '').split('·').map((s) => s.trim()), big, detail];
  if (layout !== 'lateral') return [big, layout !== 'datos' && layout !== 'diagrama' && detail, beat.second?.label];
  return [
    ...(exam ? ['PARA EL EXAMEN · ' + exam.objective?.toUpperCase(), exam.text, exam.objective] : [beat.label ?? art.label ?? title?.toUpperCase()]),
    ...[...own, beat.top, beat.bottom, beat.result && '= ' + beat.result, data?.unit, data?.note],
    ...(['steps', 'times', 'levers'].includes(style) ? [beat.title ?? (style === 'levers' ? 'Dos palancas' : 'El ciclo de servicio'), '1', '2', '3'] : []),
  ];
}

const spaced = (s) => s.trim().split(/\s+/).join(' ');

// As emphasis.whole_words: next to the words only punctuation, up to the next space.
function wholeWords(words, label) {
  for (let i = label.indexOf(words); i >= 0; i = label.indexOf(words, i + 1)) {
    const around = label.slice(0, i).split(' ').at(-1) + label.slice(i + words.length).split(' ')[0];
    if (!/[\p{L}\p{N}]/u.test(around)) return true;
  }
  return false;
}

function checkEmphasis(beat, here, place, scene) {
  const { emphasis, enter, rows, still } = beat,
    rowCues = beat.rowCues ?? {};
  if (filled(emphasis)) {
    check(emphasis.length <= 2, 'Como mucho 2 énfasis por paso · ' + here);
    const labels = [...labelsOf(beat, scene), ...scene.added.flat()].filter(text).map(spaced);
    for (const mark of emphasis) {
      check(text(mark.text), 'Un énfasis necesita su texto · ' + here);
      const odd = unknown(mark, ['text', 'as', 'word']);
      check(!odd.length, 'Campo de énfasis desconocido · ' + odd.join(', ') + ' · ' + mark.text + ' · ' + here);
      check(marksOfEmphasis.includes(mark.as), 'Énfasis desconocido · ' + mark.as + ' · usa ' + marksOfEmphasis.join(', ') + ' · ' + here);
      check(text(mark.word), 'Falta la palabra · énfasis ' + mark.text + ' · ' + here);
      place(mark.word);
      const words = spaced(mark.text);
      check(labels.some((label) => label.includes(words)), 'El texto del énfasis no está en los rótulos del paso · ' + words + ' · ' + here);
      check(labels.some((label) => wholeWords(words, label)), 'El énfasis corta una palabra · ' + words + ' · ' + here);
    }
  }
  if (enter) {
    check(entrances.includes(enter), 'Entrada desconocida · ' + enter + ' · usa ' + entrances.join(', ') + ' · ' + here);
    check(!filled(still), 'Un paso con still no mueve sus rótulos · quita enter · ' + here);
  }
  if (!filled(rowCues)) return;
  check(['steps', 'times'].includes(beat.style), 'rowCues solo vale con el estilo steps o times · ' + here);
  const cued = Object.keys(rowCues); // whole numbers come in ascending order
  for (const row of cued) {
    check(['1', '2', '3'].includes(row), 'Fila desconocida · ' + row + ' · usa de 1 a 3 · ' + here);
    check(text(rowCues[row]), 'Falta la palabra · fila ' + row + ' · ' + here);
    place(rowCues[row]);
  }
  for (const [i, row] of cued.entries())
    check(!i || place(rowCues[row]) >= place(rowCues[cued[i - 1]]), 'La fila ' + row + ' entra antes que la ' + cued[i - 1] + ' · ' + here);
  const count = filled(rows) ? rows.length : scene.added.length + 1; // without rows, each step of the style adds its own
  check(Number(cued.at(-1)) <= count, 'La fila ' + cued.at(-1) + ' no existe · el paso muestra ' + count + ' · ' + here);
  for (let row = Number(cued[0]); row <= count; row += 1)
    check(cued.includes(String(row)), 'Falta la palabra de la fila ' + row + ' · entraría antes que la anterior · ' + here);
}

function checkDiagram(beat, here, place) {
  const { arrange } = beat,
    [nodes, edges, marks] = ['nodes', 'edges', 'marks'].map((name) => {
      const list = beat[name] ?? [];
      check(Array.isArray(list) && list.every(record), name + ' es una lista de objetos · ' + here);
      return list;
    });
  const entry = (item, what) => {
    check(text(item.word), 'Falta la palabra de entrada · ' + what + ' · ' + here);
    return place(item.word);
  };
  check(arrangements.includes(arrange), 'Disposición desconocida · ' + arrange + '. Usa ' + arrangements.join(', ') + ' · ' + here);
  check(within(nodes.length, 2, 5), 'Un diagrama admite de 2 a 5 nodos · ' + here);
  check(arrange !== 'extremos' || nodes.length === 2, 'La disposición «extremos» lleva exactamente 2 nodos · ' + here);
  const ids = nodes.map((node) => node.id);
  check(ids.every((id) => typeof id === 'string' && id) && new Set(ids).size === ids.length, 'Nodos sin identificador único · ' + here);
  const entered = nodes.map((node) => {
    check(text(node.label), 'Un nodo necesita una etiqueta · nodo ' + node.id + ' · ' + here);
    check(tones.includes(node.color), 'Color de nodo desconocido · ' + node.color + ' · ' + here);
    check(node.icon == null || nodeIcons.includes(node.icon), 'Icono de nodo desconocido · ' + node.icon + ' · ' + here);
    return entry(node, 'nodo ' + node.id);
  });
  const arrows = edges.map((edge) => {
    const name = edge.from + ' → ' + edge.to;
    for (const end of [edge.from, edge.to]) check(ids.includes(end), 'Nodo desconocido · ' + end + ' · ' + here);
    check(edge.from !== edge.to, 'Una flecha necesita dos nodos distintos · ' + name + ' · ' + here);
    const at = entry(edge, 'flecha ' + name);
    const [i, j] = [ids.indexOf(edge.from), ids.indexOf(edge.to)].sort((a, b) => a - b);
    check(at >= Math.max(entered[i], entered[j]), 'La flecha entra antes que sus nodos · ' + name + ' · ' + here);
    // The smallest node (160 × 70 px) is wider than the shift of a paired arrow (22 px), so it is always in the way.
    // In a star the first node is the centre, 1 and 2 are its sides, and 3 and 4 stand above and below.
    const through = arrange === 'estrella' ? (i === 1 && j === 2) || (i === 3 && j === 4) : j - i > 1;
    check(!through, 'La flecha cruza otro nodo · ' + name + ' · ' + here);
    return at;
  });
  for (const mark of marks) {
    const k = typeof mark.edge === 'string' ? edges.findLastIndex((edge) => edge.id === mark.edge) : mark.edge;
    check(Number.isInteger(k) && k >= 0 && k < edges.length, 'Flecha desconocida · ' + mark.edge + ' · ' + here);
    check(['top', 'bottom'].includes(mark.side), 'Lado de marca desconocido · ' + mark.side + '. Usa top o bottom · ' + here);
    check(text(mark.text), 'Una marca necesita texto · ' + here);
    check(entry(mark, 'marca ' + mark.text) >= arrows[k], 'La marca entra antes que su flecha · ' + mark.text + ' · ' + here);
  }
}

function checkLayout(beat, here, { exam, version }) {
  const { layout = 'lateral', style = 'normal', detail, second } = beat;
  check(compositions.includes(layout), 'Composición desconocida · ' + layout + '. Usa ' + compositions.join(', ') + ' · ' + here);
  check(version >= 3 || !wide.includes(layout), 'La composición «' + layout + '» exige la versión 3 del diseño · ' + here);
  if (layout === 'lateral') return;
  check(!exam, 'Tarjeta de examen solo en lateral · ' + here);
  if (layout === 'diagrama' || layout === 'datos') return;
  const odd = ['comparison', 'conversion'].find((name) => filled(beat[name]));
  check(frontStyles.includes(style) && !odd, 'Estilo solo en lateral · ' + (odd ?? style) + ' · ' + here);
  if (layout !== 'doble') return;
  check(filled(second), 'Falta la segunda maqueta · doble · ' + here);
  check(detail && second.label, 'Falta el rótulo de cada maqueta · doble · ' + here);
}

// Every step with its place in time: the take, and the word that opens it. An exam card is one more step if no beat
// has its mark. Python sorts them this way too, and its
// frames grow with every word, so what comes before or after does not depend on the voice.
function inTime(beats, takes, anchors) {
  const cards = takes
    .map((t) => t.exam?.at)
    .filter((at) => anchors.has(at) && !beats.some((beat) => beat.at === at))
    .map((at) => ({ at, card: true }));
  const steps = [...beats, ...cards].map((beat) => {
    const { take, index, words } = anchors.get(beat.at);
    const opening = text(beat.word) ? Math.max(words.indexOf(token(beat.word)), 0) : 0;
    return { beat, take, words, opening, at: index + opening };
  });
  return steps.sort((a, b) => a.take - b.take || a.at - b.at);
}

// Composition of what is on screen before a step, or undefined if a pause, a question or a card without mark may come between.
// A scene opens with its own lateral step, unless the first one starts on its first word.
function shownBefore(steps, i, takes) {
  const { take, at } = steps[i],
    last = steps[i - 1];
  if (!last && !take && !at) return null;
  if (takes.slice(last?.take ?? 0, take + 1).some((t) => t.question || t.think || t.intercept || (t.exam && !t.exam.at))) return;
  return last ? (last.beat.layout ?? 'lateral') : 'lateral';
}

function checkModern(step, model, here, scene) {
  const { beat, words, opening } = step;
  const place = (word) => {
    const i = token(word) ? words.indexOf(token(word)) : -1;
    check(i >= 0, 'No se encuentra «' + word + '» desde ' + here);
    check(i >= opening, 'Palabra fuera del paso · «' + word + '» se dice antes de que empiece · ' + here);
    check(i < scene.end, 'Palabra fuera del paso · «' + word + '» se dice cuando ya ha empezado el siguiente · ' + here);
    return i;
  };
  checkData(beat, here, place);
  checkEmphasis(beat, here, place, scene);
  checkShots(beat, model, here, place, { ...scene, opening });
  checkTransition(beat, here, scene);
  checkLayout(beat, here, scene);
  const stage = beat.layout === 'datos';
  if (!stage && beat.layout !== 'diagrama') return;
  if (stage) check([undefined, 'normal'].includes(beat.style), 'Un paso de datos no lleva estilo · ' + here);
  else checkDiagram(beat, here, place);
  const odd = [...undirected, ...(stage ? ['travel', 'stamps', 'model'] : [])].find((name) => filled(beat[name]));
  check(!odd, 'Un ' + (stage ? 'paso de datos' : 'diagrama') + ' no lleva ' + odd + ' · ' + here);
  check(!filled(beat.stamps), 'Un diagrama no admite sellos · ' + here);
}

// `version` is the design's: version 2 adds the diagram and figure styles. Its other fields (keys, move, pins, rings,
// travel, still...) pass untouched; Python checks them in detail. Steps are read in order of time, as Python does.
export function checkScene({ id, title, art, takes }, version = 1) {
  if (!art) return;
  check(record(art) && Array.isArray(art.beats ?? []), 'Estructura de planos no válida · ' + id);
  let current = art.model ?? 'network';
  checkModel(id, art, current);
  checkBoard(id, art, takes);
  const anchors = new Map();
  for (const [k, take] of takes.entries()) {
    const words = take.display.split(/\s+/).map(token);
    for (const { id: cue, displayIndex: index } of take.cues) anchors.set(cue, { take: k, index, words: words.slice(index) });
  }
  for (const beat of art.beats ?? [])
    check(record(beat) && anchors.has(beat.at), 'El rótulo necesita una marca incluida en el montaje · ' + id);
  const steps = inTime(art.beats ?? [], takes, anchors);
  let options = art.options ?? {};
  for (const [i, step] of steps.entries()) {
    const { beat, words } = step,
      last = steps[i - 1],
      next = steps[i + 1],
      previous = [current, options];
    if (version >= 2) check(last?.take !== step.take || last.at < step.at, 'Dos pasos empiezan en la misma palabra · ' + id + ' · ' + beat.at);
    if (beat.card) continue;
    const here = id + ' · ' + beat.at;
    check(!Object.hasOwn(beat, 'reveal'), 'reveal va en design.takes[<toma>].reveal, no en un paso · ' + here);
    current = beat.model ?? current;
    if (beat.model) options = beat.options ?? {};
    checkModel(here, beat, current);
    check(!beat.options || beat.model, 'Indica la maqueta para aplicar sus parámetros · ' + here);
    const style = beat.style ?? 'normal';
    const spoken = modernWords(beat, version, here);
    const known = styles.includes(style) || (['diagram', 'cifra'].includes(style) && version >= 2);
    check(known, 'El estilo no es válido · ' + style + ' · ' + here);
    check(text(beat.big), 'Falta el titular big del paso · ' + beat.at + ' · ' + id);
    if (version >= 2 && (style === 'diagram' || beat.layout === 'diagrama'))
      check(style === 'diagram' && beat.layout === 'diagrama', 'Un diagrama usa la composición «diagrama» con el estilo «diagram» · ' + here);
    if (version >= 2) {
      const same = ['steps', 'times'].includes(style) && !filled(beat.rows) ? steps.slice(0, i).filter((s) => s.beat.style === style) : [];
      checkModern(step, current, here, {
        version,
        art,
        title,
        exam: takes.find((t) => t.exam?.at === beat.at)?.exam,
        added: same.map((s) => [s.beat.big, s.beat.detail]), // rows that the steps before leave on screen
        changed: !isDeepStrictEqual(previous, [current, options]),
        before: shownBefore(steps, i, takes),
        last: last?.beat,
        end: next?.take === step.take ? step.opening + next.at - step.at : Infinity,
      });
    }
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
      // Python looks for each word without its accents, and the first one wins: «cuando» hides a later «cuándo».
      const told = Object.keys(poses).map(Number).sort((x, y) => x - y).map((f) => [poses[f], words.indexOf(token(poses[f]))]);
      const back = told.findIndex(([, at], k) => k && at <= told[k - 1][1]);
      check(
        back < 0,
        back < 0 || `«${told[back][0]}» no se dice después de «${told[back - 1][0]}» · ${here}. Se buscan sin tildes y cuenta la primera`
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
  return version < 2 ? [] : varietyFigures(scenes).warnings;
}

/** The same counts for the quality sheet, so that nobody copies them by hand. */
export function varietyFigures(scenes) {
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
  const montage = montageWarnings(scenes),
    wanted = Math.ceil(words / WORDS_PER_MODEL),
    figures = { models: seen.size, wanted, steps, moving };
  if (!seen.size) return { ...figures, warnings: montage };
  const out = [];
  if (seen.size < wanted) out.push('Variedad · pocas maquetas · ' + seen.size + ' de ' + wanted);
  if (steps >= ENOUGH_STEPS) {
    for (const [name, n] of models)
      if (n > 2 && n / steps > MODEL_SHARE)
        out.push('Variedad · maqueta demasiado repetida · ' + name + ' · ' + n + ' de ' + steps + ' pasos');
    if (moving / steps < ACTION_SHARE) out.push('Variedad · pocos pasos con acción 3D · ' + moving + ' de ' + steps);
  }
  for (const [name, n] of motions)
    if (n > ACTION_REPEATS) out.push('Variedad · acción repetida · ' + name + ' · ' + n + ' veces');
  return { ...figures, warnings: [...out, ...montage] };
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
      if (take.display !== take.spoken) list.push('Lectura de la voz · ' + clean(take.spoken), '');
      if (take.emocion) list.push('Emoción de la voz · ' + clean(take.emocion), '');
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
