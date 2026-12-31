// Plan a local production from the same parsed tokens as the recording sheet.
import { existsSync, readFileSync, readdirSync, lstatSync } from 'node:fs';
import { join, basename, resolve, relative, sep } from 'node:path';
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { adversaryConfig, adversaryVoiceErrors } from './adversary.mjs';
import { checkScene, checkMix, checkTake, episodeVariety, NEUTRAL, varietyWarnings } from './studio-plan.mjs';
import { voiceFor } from './studio-voice.mjs';
import { requireQuality as check } from './blender-quality.mjs';

export const read = (file) => JSON.parse(readFileSync(file, 'utf8').replace(/^\uFEFF/, ''));
export const safe = (s) =>
  typeof s === 'string' && /^[a-z0-9][a-z0-9_-]{0,64}$/i.test(s) && !/^(?:con|nul|prn|aux|com\d|lpt\d)$/i.test(s);
const own = (o, k) => Object.hasOwn(o, k);
export const fingerprint = (input) => createHash('sha256').update(JSON.stringify(input)).digest('hex');

export function partialDestination(work, { scene, take }) {
  if (!scene && !take) return undefined;
  check((!scene || safe(scene)) && (!take || safe(take)), 'Selección de trabajo no válida');
  return join(work, 'parciales', take ? 'tomas' : 'escenas', take || scene);
}

export function inventoryStatus(text, slug) {
  const source = text
    .split(/export const VIDEO_INVENTORY[^=]*=/)
    .at(1)
    ?.trim()
    .replace(/;\s*$/, '');
  if (!source) return undefined;
  const rows = JSON.parse(source);
  const hits = rows.filter((row) => row?.id === slug);
  return hits.length === 1 ? hits[0].status : undefined;
}

// Never write through an output junction or replace an approved study delivery.
export function checkDestination(studio, work) {
  const relativePath = relative(studio, work);
  check(
    relativePath && !relativePath.startsWith('..') && resolve(studio, relativePath) === resolve(work),
    'La salida local debe pertenecer al estudio'
  );
  const components = relativePath.split(sep);
  const dirs = [join(studio, '../..'), join(studio, '..'), studio, join(studio, 'cache')];
  let path = studio;
  for (const component of components) {
    check(safe(component), 'Carpeta de salida inválida');
    path = join(path, component);
    dirs.push(path);
  }
  dirs.push(
    join(work, '../cache'),
    join(work, 'entrega'),
    join(work, 'entrega/blender'),
    join(work, 'logs'),
    join(work, 'borrador'),
    join(work, '../comun')
  );
  for (const dir of new Set(dirs)) {
    if (!existsSync(dir)) continue;
    check(!lstatSync(dir).isSymbolicLink() && lstatSync(dir).isDirectory(), 'Directorio de trabajo no válido · ' + dir);
    for (const marker of ['approved', 'aprobado', 'publicado', 'publicada', 'recorded']) {
      check(!existsSync(join(dir, marker)), 'Producción protegida · ' + dir);
    }
  }
}

// Read each distinct inventory blob once, even across hundreds of checkout refs.
// Older branches without an inventory cannot contradict the two required snapshots.
export function protectedSnapshots(refs, file, slug, batch) {
  if (!refs.length) return [];
  const order = batch(
    '--batch-check',
    refs.map((ref) => ref + ':' + file)
  )
    .trimEnd()
    .split(/\r?\n/);
  check(order.length === refs.length, 'No se han podido comprobar todos los inventarios');
  const first = new Map();
  for (const [index, line] of order.entries()) {
    if (line.endsWith(' missing')) continue;
    const match = /^([0-9a-f]{40,64}) blob \d+$/.exec(line);
    check(match, 'No se pudo leer el inventario de ' + refs[index]);
    if (!first.has(match[1])) first.set(match[1], refs[index]);
  }
  if (!first.size) return [];
  const found = batch('--batch', [...first.keys()]).split(/^([0-9a-f]{40,64}) blob [0-9]+\r?\n/m);
  check(found.length === 1 + 2 * first.size, 'Lectura incompleta de inventarios');
  const blocked = [];
  for (let i = 1; i < found.length; i += 2) {
    const ref = first.get(found[i]);
    check(ref, 'Inventario inesperado en Git');
    const status = inventoryStatus(found[i + 1], slug);
    if (status && status !== 'scripted') blocked.push(ref + ' · ' + status);
  }
  return blocked;
}

const recordingFile = /\.(?:wav|flac|mp3|mov|mp4|m4a|m4v|aiff?|opus|ogg|webm|mkv|zip)$/i;
// Synthetic audio left in `out/` for someone to listen to. It is never a recording nor a delivery.
const listening = /^escucha-[a-z0-9-]+\.(?:wav|mp3)$/;

// The owner can ask to correct a video already uploaded. Name the exact delivery it replaces and keep
// an intact copy first. A recording, an approval mark or a video already on origin/main stay protected.
export function replaceable(root, slug, id) {
  check(/^[\w-]{11}$/.test(id), 'Identificador de YouTube no válido');
  const rows = read(join(root, 'src/data/security/produced-videos.json')).filter((row) => row.id === slug);
  check(rows.length === 1 && rows[0].youtube === id, 'Ese no es el vídeo registrado de ' + slug + ' · ' + id);
  const copy = join(root, 'video', slug, 'out/estudio/anteriores', id, 'entrega', slug + '.mp4');
  check(existsSync(copy), 'Guarda antes la entrega que se sustituye · ' + copy);
  const digest = createHash('sha256').update(readFileSync(copy)).digest('hex');
  check(digest === rows[0].production.renderedHash, 'La copia guardada no es el vídeo subido · ' + copy);
  return true;
}

// Look beyond this checkout. Only write under an ignored, dedicated namespace.
export function preflight(root, slug, { probe, list = readdirSync, batch, replacing } = {}) {
  function git(...args) {
    return execFileSync('git', ['-c', 'core.commitGraph=false', ...args], {
      cwd: root,
      encoding: 'utf8',
      windowsHide: true,
    });
  }
  probe ??= git;
  batch ??= (mode, lines) =>
    execFileSync('git', ['-c', 'core.commitGraph=false', 'cat-file', mode], {
      cwd: root,
      windowsHide: true,
      encoding: 'utf8',
      input: lines.join('\n') + '\n',
      maxBuffer: 24 * 1024 * 1024,
    });
  check(safe(slug), 'Identificador de vídeo no válido');
  const inventory = 'src/data/security/video-inventory.ts';
  const upstream = probe('rev-parse', 'origin/main').trim();
  const redo = replacing !== undefined && replaceable(root, slug, replacing);
  const hazards = [];
  for (const [source, raw] of [
    ['copia', readFileSync(join(root, inventory), 'utf8')],
    ['origin/main', probe('show', upstream + ':' + inventory)],
  ]) {
    const status = inventoryStatus(raw, slug);
    if (status !== 'scripted' && !(redo && source === 'copia' && status === 'integrated'))
      hazards.push(source + ' · ' + (status ?? 'sin inventariar'));
  }
  const refs = probe('for-each-ref', '--format=%(refname)', 'refs/heads', 'refs/remotes')
    .trim()
    .split(/\r?\n/)
    .filter(Boolean);
  const snapshots = protectedSnapshots(refs, inventory, slug, batch);
  hazards.push(...(redo ? snapshots.filter((ref) => !ref.endsWith(' · integrated')) : snapshots));
  hazards.push(
    ...refs.filter((ref) => ref.includes(slug) && /(?:voz|grabaci[oó]n|recording|entrega|aprobado|publicado)/i.test(ref))
  );
  const trees = probe('worktree', 'list', '--porcelain', '-z')
    .split('\0')
    .filter((x) => x.startsWith('worktree '))
    .map((x) => x.slice(9));
  for (const tree of new Set([root, ...trees].map((path) => resolve(path)))) {
    const dir = join(tree, 'video');
    if (!existsSync(dir)) continue;
    const alternate = join(tree, inventory);
    if (resolve(tree) !== resolve(root) && existsSync(alternate)) {
      const status = inventoryStatus(readFileSync(alternate, 'utf8'), slug);
      if (status && status !== 'scripted' && !(redo && status === 'integrated')) hazards.push(tree + ' · ' + status);
    }
    const episode = join(dir, slug);
    if (existsSync(episode) && list(episode).some((name) => recordingFile.test(name))) {
      hazards.push('grabación en ' + episode);
    }
    const recordings = list(dir).filter(
      (name) => name.toLowerCase().includes(slug) && /\.(wav|mp3|mov|flac|mp4|m4a|ogg|zip)$/i.test(name)
    );
    if (recordings.length) hazards.push('grabación o entrega en ' + dir);
    for (const rel of ['tts', 'public/voice', 'out', 'recording', 'recordings']) {
      const folder = join(episode, rel);
      const found =
        existsSync(folder) &&
        list(folder).find((name) => {
          if (rel !== 'out') return !name.startsWith('.');
          if (listening.test(name)) return false;
          if (redo && /^(?:youtube-upload\.json|.+-youtube\.(?:jpg|png))$/.test(name)) return false;
          return (
            name !== 'estudio' &&
            (recordingFile.test(name) || /(?:\.blend|youtube|aprobado|approved|recording|blender|entrega)/i.test(name))
          );
        });
      if (found) hazards.push(join(folder, found));
    }
    for (const sub of ['piloto', 'episodio']) {
      const area = join(episode, 'out/estudio', sub);
      if (['approved', 'aprobado', 'publicado', 'publicada', 'recorded'].some((name) => existsSync(join(area, name))))
        hazards.push(area);
    }
    for (const rel of [
      'video.json',
      'aprobado',
      'approved',
      'out/estudio/aprobado',
      'out/estudio/approved',
      'out/estudio/publicado',
      'out/estudio/recording',
      'youtube-upload.json',
    ]) {
      const path = join(episode, rel);
      if (!existsSync(path)) continue;
      if (rel !== 'video.json' || ['approved', 'recorded', 'published', 'youtubeId'].some((key) => read(path)[key]))
        hazards.push(path);
    }
    if (!redo && existsSync(join(tree, 'public/videos', slug + '-poster.png'))) hazards.push('póster público');
  }
  check(!hazards.length, 'Producción protegida. Revisa antes de continuar · ' + hazards.join(', '));
  const dest = 'video/' + slug + '/out/estudio';
  check(probe('check-ignore', '--', dest + '/probe.wav').trim(), 'Destino de producción sin excluir de Git');
  for (const rel of ['video/' + slug, 'video/' + slug + '/out', dest]) {
    const path = join(root, rel);
    check(!existsSync(path) || !lstatSync(path).isSymbolicLink(), 'La salida no admite enlaces · ' + path);
  }
  return { upstream, trees: trees.length, refs: refs.length };
}

export function selectSources(story, narration, ids) {
  if (!ids) return { storyboard: story, narration };
  check(Array.isArray(ids) && ids.length > 0, 'Define las tomas del piloto');
  const segments = narration.segments.filter((s) => ids.includes(s.id));
  check(segments.map((s) => s.id).join('|') === ids.join('|'), 'Tomas repetidas, desconocidas o desordenadas');
  const scenes = story.scenes
    .filter((s) => segments.some((t) => t.scene === s.id))
    .map((s) => {
      const included = segments.filter((t) => t.scene === s.id);
      const marks = new Set(included.flatMap((t) => [...t.text.matchAll(/\{([^}]+)\}/g)].map((m) => m[1])));
      for (const { question: q } of included)
        if (q) {
          check(marks.has(q.revealAt) && (!q.trapAt || marks.has(q.trapAt)), 'Pregunta incompleta en ' + s.id);
        }
      return { ...s, requiredCues: s.requiredCues.filter((id) => marks.has(id)) };
    });
  return { storyboard: { ...story, scenes }, narration: { ...narration, segments } };
}

export function plan({ manifest, sources, script, design, scope, scene, take }) {
  check(
    ['opo', 'gcti', 'secplus'].includes(manifest.track) && safe(manifest.slug) && safe(manifest.output),
    'Pista o nombre inválido'
  );
  check([1, 2, 3].includes(design.version) && design.slug === manifest.slug, 'El plan de planos no corresponde al guion');
  check(
    !design.music || (basename(design.music) === design.music && /^[^\\/:]+\.(mp3|flac|wav)$/i.test(design.music)),
    'Música no válida'
  );
  const sceneIds = new Set(sources.storyboard.scenes.map((s) => s.id));
  check(['piloto', 'episodio'].includes(scope), 'Alcance de producción desconocido');
  checkMix(design.mix);
  for (const [id, art] of Object.entries(design.scenes ?? {})) {
    check(sceneIds.has(id) && art && typeof art === 'object', 'Plano sin guion · ' + id);
  }
  const selection = scope === 'piloto' ? design.pilot : null;
  if (scope === 'piloto') check(selection?.length, 'Define pilot en el diseño del episodio');
  const { storyboard, narration } = selectSources(sources.storyboard, sources.narration, selection);
  const rows = new Map(script.segments.map((t) => [t.id, t]));
  const scenes = storyboard.scenes.map((s) => {
    check(safe(s.id), 'Escena no válida');
    const art = design.scenes?.[s.id];
    const takes = narration.segments
      .filter((t) => t.scene === s.id)
      .map((t) => {
        const { parsed, pauseMs, question, exam, think, intercept } = rows.get(t.id);
        const q = question ?? t.question;
        const card = exam ?? t.exam;
        const tag = q ? (q.tag ?? 'Pregunta tipo test · ejemplo') : undefined;
        check(safe(t.id) && (!q || (q.countdownMs ?? 5000) >= 5000), 'Toma o pausa de examen no válida · ' + t.id);
        const override = design.takes?.[t.id] ?? {};
        const seed = override.seed ?? parseInt(fingerprint([manifest.slug, t.id]).slice(0, 8), 16);
        check(Number.isSafeInteger(seed) && seed >= 0, 'Semilla inválida · ' + t.id);
        // What the answer shows (version 2) is directed per take, here; the narration's stays as a fallback.
        const reveal = own(override, 'reveal') ? override.reveal : design.version >= 2 ? t.question?.reveal : undefined;
        if (own(override, 'reveal')) {
          check(design.version >= 2, 'reveal exige la versión 2 del diseño · ' + t.id);
          check(q, 'reveal solo va en la toma de una pregunta · ' + t.id);
          check(reveal !== null && typeof reveal === 'object' && !Array.isArray(reveal), 'reveal no válido · ' + t.id);
        }
        return {
          id: t.id,
          display: parsed.display,
          spoken: override.spoken ?? parsed.spoken,
          scriptedSpoken: override.spoken && override.spoken !== parsed.spoken ? parsed.spoken : undefined,
          directions: parsed.directions,
          tokens: parsed.displayTokens,
          cues: parsed.cues,
          pauseMs,
          seed,
          question: q ? { ...q, tag, trapAt: q.trapAt ?? q.revealAt, ...(reveal ? { reveal } : {}) } : undefined,
          exam: card ? { ...card, holdSec: card.holdSec ?? 5 } : undefined,
          think: think ?? t.think,
          intercept: intercept ?? t.intercept,
          breath: override.breath ?? [],
          tempo: override.tempo,
          captionBreaks: override.captionBreaks,
          // Left out when neutral, so the request and the take log of a video without emotions do not change.
          emocion: override.emocion === NEUTRAL ? undefined : override.emocion,
          acento: override.acento,
        };
      });
    return { id: s.id, title: s.title, chapter: s.chapter, takes, art };
  });
  check(!scene || scenes.some((s) => s.id === scene), 'Escena ausente del montaje');
  check(
    !take || scenes.some((s) => (!scene || s.id === scene) && s.takes.some((t) => t.id === take)),
    'Toma ausente del montaje'
  );
  for (const s of scenes) {
    const marks = new Set(s.takes.flatMap((t) => t.cues.map((c) => c.id)));
    check(
      s.takes.length && s.takes.every((t) => !t.exam?.at || marks.has(t.exam.at)),
      'Faltan tomas o tarjeta en ' + s.id
    );
    checkScene(s, design.version);
  }
  let adversaryVoice;
  if (narration.adversaryVoice && scenes.some((s) => s.takes.some((t) => t.intercept))) {
    const errors = adversaryVoiceErrors(narration.adversaryVoice);
    check(!errors.length, errors.join(' · '));
    adversaryVoice = adversaryConfig(narration.adversaryVoice);
  }
  const ids = scenes.flatMap((s) => s.takes.map((t) => t.id));
  const voice = voiceFor(manifest);
  for (const [id, cfg] of Object.entries(design.takes ?? {})) {
    checkTake(id, cfg, rows.get(id)?.parsed?.display);
    check(
      [undefined, NEUTRAL, ...voice.emotions].includes(cfg.emocion),
      `${voice.name} no tiene ejemplo de ${cfg.emocion} · ${id}. Tiene ${voice.emotions.join(', ')}. Para el resto deja su lectura de siempre`
    );
    check(
      !own(cfg, 'tempo') || (Number.isFinite(cfg.tempo) && cfg.tempo >= 0.858 && cfg.tempo <= 1),
      'Tempo no válido · ' + id
    );
    check(
      rows.has(id) && (!own(cfg, 'spoken') || (typeof cfg.spoken === 'string' && cfg.spoken.trim())),
      'Ajuste de voz no válido · ' + id
    );
  }
  return {
    version: 1,
    designVersion: design.version,
    autoSfx: design.autoSfx !== false,
    manifest,
    scope,
    ids,
    scenes,
    scene,
    take,
    adversaryVoice,
    music: design.music ?? manifest.music ?? 'Go On Going - Stayloose.mp3',
    mix: design.mix ?? {},
    title: design.title ?? storyboard.title,
    sfx: narration.sfx ?? {},
    sourceHash: fingerprint([sources.storyboard, sources.narration, sources.lexicon, manifest]),
    warnings: [
      ...script.warnings,
      ...scenes.flatMap((s) =>
        s.takes.filter((t) => t.scriptedSpoken).map((t) => 'Verificar lectura alternativa · ' + t.id)
      ),
      ...scenes
        .filter((s) => !s.art?.beats?.length && !s.takes.some((t) => t.question))
        .map((s) => 'Diseño automático pendiente de dirección visual · ' + s.id),
      ...varietyWarnings(scenes, design.version ?? 1),
      ...episodeVariety(scenes, design.version ?? 1),
    ],
    release: false,
  };
}
