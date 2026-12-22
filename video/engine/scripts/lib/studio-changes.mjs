// Compare the accepted media of an isolated trial, independently of cache counters.
import { isDeepStrictEqual as same } from 'node:util';
import { createReadStream, existsSync, readFileSync, writeFileSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { spawnSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { acquireHeavyLock } from './heavy-lock.mjs';
import { read, safe } from './studio.mjs';
import { requireQuality as check } from './blender-quality.mjs';

// An unchanged master can refer to an older full decode. A cache hit must prove this reuse.
export function proof(control, run, stats) {
  const item = stats.find((t) => t.task === 'revision' && typeof t.cached === 'boolean');
  check(
    control?.technical === 'verificado' && safe(control.run) && item && (item.cached || control.run === run),
    'No hay comprobación válida de la entrega para esta ejecución'
  );
  return { proofRun: control.run, proofReused: item.cached };
}

export function correction(spec) {
  const match = /^(subtitulos|musica|rotulo|voz)(?::([^=]+))?=(.+)$/u.exec(spec);
  check(match, 'Indica tipo[:id]=diseno.json');
  const [, type, id, file] = match;
  check(type === 'rotulo' || type === 'voz' ? safe(id) : !id, 'Usa rotulo:escena, voz:toma, subtitulos o musica');
  return { type, id, file: resolve(file) };
}

function changed(a, b) {
  const keys = Object.keys(a).sort();
  check(same(keys, Object.keys(b).sort()), 'La prueba debe conservar la selección de tomas y escenas');
  return keys.filter((k) => a[k] !== b[k]);
}

export function checkCorrection(before, after, { type, id }) {
  check(
    before.source === after.source && before.design !== after.design && same(before.models, after.models),
    'Cambió el guion o la maqueta, o se usó el mismo diseño'
  );
  const voices = changed(before.wav, after.wav);
  const pictures = changed(before.clips, after.clips);
  const stems = changed(before.stems, after.stems);
  const video = before.video !== after.video,
    audio = before.audio !== after.audio,
    captions = before.captions !== after.captions;
  const built = after.created;
  check(!built.some((t) => /^(?:region|completo|detalle|previo|modelo|pase)-/.test(t)), 'Se recalculó una maqueta o una pose');
  check(same(voices, type === 'voz' ? [id] : []), 'Han cambiado otras tomas o falta la nueva');
  for (const name of ['codigo-', 'voz-', 'asr-']) {
    const ids = built.filter((t) => t.startsWith(name)).map((t) => t.slice(name.length));
    check(
      ids.every((k) => voices.includes(k)),
      'Se ha regenerado una toma ajena al cambio · ' + name
    );
  }
  const affected = type === 'voz' ? before.owner[id] : type === 'rotulo' ? id : null;
  const rebuilt = built.filter((t) => /^(?:video|previa)-/.test(t)).map((t) => t.replace(/^(?:video|previa)-/, ''));
  check(
    rebuilt.every((scene) => scene === affected),
    'Se renderizó otra escena'
  );
  if (type !== 'voz') check(before.frames === after.frames, 'Cambió la duración');
  if (type === 'subtitulos') {
    check(captions && !audio && !video && !pictures.length && !stems.length, 'Deben cambiar solo los subtítulos');
  } else if (type === 'rotulo') {
    check(!captions && !audio && video && same(pictures, [id]) && !stems.length, 'El rótulo debe cambiar solo su escena');
  } else if (type === 'musica') {
    check(
      !captions && audio && !video && !pictures.length && same(stems, ['Mezcla', 'Musica']),
      'El cambio debe afectar solo a la música y la mezcla'
    );
  } else {
    check(
      type === 'voz' && audio && stems.includes('Voz') && pictures.every((k) => k === before.owner[id]),
      'La nueva voz debe oírse y conservar las otras escenas independientes'
    );
  }
  return { voices, pictures, stems, video, audio, captions };
}

function stream(ffmpeg, file, track) {
  const cmd = spawnSync(
    ffmpeg,
    [
      '-nostdin',
      '-v',
      'error',
      '-i',
      file,
      '-map',
      '0:' + track + ':0',
      '-c',
      'copy',
      '-f',
      'hash',
      '-hash',
      'sha256',
      '-',
    ],
    { encoding: 'utf8', windowsHide: true }
  );
  if (cmd.error) throw cmd.error;
  const digest = cmd.stdout?.trim().match(/^SHA256=([a-f0-9]{64})$/);
  check(cmd.status === 0 && digest, 'No se pudo identificar la pista ' + track);
  return digest[1];
}

export async function deliverySnapshot(home, video, ffmpeg, row) {
  const release = acquireHeavyLock('Lectura del ensayo · ' + video, { env: {} });
  try {
    const plan = read(join(home, 'plan.json'));
    const control = read(join(home, 'control.json'));
    const run = read(join(home, 'estado.json'));
    const root = join(home, 'entrega');
    const master = join(root, video + '.mp4');
    const digest = async (file) => {
      const hash = createHash('sha256');
      for await (const chunk of createReadStream(file)) hash.update(chunk);
      return hash.digest('hex');
    };
    check(
      run.state === 'complete' &&
        safe(row.run) &&
        row.run === run.run &&
        control.run === row.proofRun &&
        control.technical === 'verificado' &&
        row.master === control.media.renderedHash &&
        row.master === (await digest(master)),
      'Se necesita una entrega verificada del ensayo'
    );
    check(
      plan.phase === 'producir' && (await digest(plan.designFile)) === row.design,
      'El diseño original del ensayo ha cambiado'
    );
    const created = readFileSync(join(home, 'logs', row.run, 'tasks.jsonl'), 'utf8')
      .trim()
      .split('\n')
      .filter(Boolean)
      .map((line) => JSON.parse(line))
      .filter((x) => x.cached === false)
      .map((x) => x.task);
    const stems = {};
    for (const name of ['Voz', 'Musica', 'Efectos', 'Mezcla'])
      stems[name] = await digest(join(root, 'blender/media/audio', name + '.wav'));
    return {
      source: row.source,
      design: row.design,
      models: row.models,
      frames: row.frames,
      wav: row.wav,
      owner: Object.fromEntries(plan.scenes.flatMap((s) => s.takes.map((t) => [t.id, s.id]))),
      clips: Object.fromEntries(row.scenes.map((s) => [s.scene, s.hash])),
      video: stream(ffmpeg, master, 'v'),
      audio: stream(ffmpeg, master, 'a'),
      stems,
      captions: await digest(join(root, video + '-captions.srt')),
      created,
    };
  } finally {
    release();
  }
}

export async function testChanges({ trial, home, video, ffmpeg, changes, execute }) {
  const { phase, runs } = read(join(trial, 'mediciones.json'));
  check(
    phase === 'producir' && runs.length >= 2 && runs[0].master && !runs.at(-1).built,
    'Se necesita un ensayo completo en frío y caliente'
  );
  const first = runs[0],
    args = read(join(home, 'plan.json'));
  check(
    args.designFile &&
      createHash('sha256').update(readFileSync(args.designFile)).digest('hex') === first.design &&
      first.master === read(join(home, 'control.json')).media.renderedHash &&
      first.design &&
      first.scope === args.scope,
    'El ensayo no conserva el máster original'
  );
  const requests = changes.map(correction);
  check(
    requests.every((x) => existsSync(x.file) && read(x.file).slug === video),
    'Falta un diseño de prueba de este vídeo'
  );
  const fixed = [];
  if (first.requestedThreads) fixed.push('--threads', String(first.requestedThreads));
  if (first.requestedBatch) fixed.push('--batch', String(first.requestedBatch));
  for (const [key, flag] of [
    ['sharedLibrary', '--biblioteca'],
    ['fullFrame', '--sin-recorte'],
  ])
    if (first[key]) fixed.push(flag);
  fixed.push(first.compact ? '--compacto' : '--vse');
  const restore = () => {
    const row = execute([...fixed, '--design', args.designFile], true);
    check(
      !row.built && row.master === first.master && row.design === first.design && same(row.wav, first.wav),
      'No se recuperó la entrega inicial de la caché. Comprueba los cambios de versión'
    );
    return row;
  };
  const initial = restore();
  const before = await deliverySnapshot(home, video, ffmpeg, initial);
  for (const test of requests) {
    check(
      !test.id || Object.hasOwn(test.type === 'voz' ? before.wav : before.clips, test.id),
      'Identificador ajeno al ensayo'
    );
    const row = execute([...fixed, '--design', test.file]);
    let after, difference, back;
    try {
      after = await deliverySnapshot(home, video, ffmpeg, row);
      difference = checkCorrection(before, after, test);
    } finally {
      back = restore();
    }
    const output = join(trial, 'cambio-' + row.run + '.json');
    writeFileSync(
      output,
      JSON.stringify(
        { type: test.type, id: test.id, before, after, difference, initial, edit: row, restore: back },
        null,
        2
      ) + '\n',
      { flag: 'wx' }
    );
    console.log(
      test.type,
      '·',
      row.netSeconds,
      's sin cola ·',
      row.built,
      'nuevos ·',
      row.reused,
      'reutilizados · vuelta al original',
      back.netSeconds,
      's ·',
      output
    );
  }
}
