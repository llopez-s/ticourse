#!/usr/bin/env node
// Upload of a finished studio episode, the same steps for all of them. Kept apart from blender.mjs, which never
// touches the network. Only --subir, --estado and --publicar do.
import { closeSync, existsSync, fstatSync, openSync, readFileSync, readSync, statSync, writeFileSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { parseArgs } from 'node:util';
import { ENGINE_DIR, REPO_ROOT, videoPaths } from './lib/paths.mjs';
import { trackNotice } from './lib/profiles.mjs';
import { read } from './lib/studio.mjs';
import { studioTools } from './lib/studio-tools.mjs';
import { voiceName } from './lib/studio-voice.mjs';
import { readSheet, refreshSheet, uploadProblems, uploadSheet, verifiedDelivery } from './lib/studio-delivery.mjs';
import { HASHTAGS, TAGS_MAX_CHARS, THUMB_MAX_BYTES, TITLE_MAX, tagsLength, youtubeTags, youtubeTitle } from './youtube-meta.mjs';
import { PLAYLIST_TITLES, assertChannel, myChannel, parseClientSecret, refreshAccessToken } from './lib/youtube-api.mjs';
import { runUpload } from './lib/youtube-upload.mjs';

const usage = `npm run video:subir -- --video <slug> <una opción>
  --preparar        crea o pone al día out/ficha-subida.md y la miniatura (sin red)
  --comprobar       revisa la entrega y enseña lo que se enviaría (sin red)
  --subir           sube en privado y declara la voz sintética (solo con encargo)
  --estado          lee en YouTube cómo está el vídeo
  --publicar <id>   lo hace público (solo si la propietaria lo ha pedido para ese vídeo)`;
const API = 'https://www.googleapis.com/youtube/v3/';
const flag = { type: 'boolean' };

async function main() {
  const { values: opt } = parseArgs({
    options: { video: { type: 'string' }, preparar: flag, comprobar: flag, subir: flag, estado: flag, publicar: { type: 'string' } },
  });
  const mode = ['preparar', 'comprobar', 'subir', 'estado', 'publicar'].filter((m) => opt[m] !== undefined);
  if (!opt.video || mode.length !== 1) throw new Error(usage);
  const slug = opt.video;
  const { manifest, outDir } = videoPaths(slug);
  const sheet = path.join(outDir, 'ficha-subida.md');
  const thumb = path.join(outDir, `${slug}-youtube.jpg`);
  const stateFile = path.join(outDir, 'youtube-upload.json');
  const state = existsSync(stateFile) ? read(stateFile) : {};
  const saveState = (s) => writeFileSync(stateFile, `${JSON.stringify(s, null, 2)}\n`);

  if (opt.estado || opt.publicar) {
    if (!state.videoId) throw new Error('este vídeo no consta como subido');
    if (opt.publicar && opt.publicar !== state.videoId) throw new Error(`el identificador subido es ${state.videoId}`);
    const token = await signIn();
    const video = await onYoutube(token, state.videoId);
    if (opt.publicar) {
      const status = await setStatus(token, video, { privacyStatus: 'public', containsSyntheticMedia: true });
      if (status.privacyStatus !== 'public') throw new Error('YouTube no lo ha hecho público');
      saveState({ ...state, privacy: 'public', disclosureConfirmed: status.containsSyntheticMedia === true });
    }
    return report(token, state);
  }

  const { control, files, sha, script, questions } = verifiedDelivery(path.join(outDir, 'estudio/episodio'), slug);
  const { chapters, seconds } = control.media;
  if (opt.preparar) {
    const text = existsSync(sheet)
      ? readFileSync(sheet, 'utf8')
      : uploadSheet({
          title: script.title,
          youtubeTitle: youtubeTitle(manifest.youtubeTitle ?? script.title, manifest.track),
          chapters,
          questions,
          music: script.music,
          notice: script.notice ?? trackNotice(manifest.track, manifest.profile, manifest.simulationLabel),
          hashtags: HASHTAGS[manifest.track],
          tags: youtubeTags({ exam: [] }, manifest.track, [], manifest.tags ?? []),
          playlist: PLAYLIST_TITLES[manifest.track],
          voice: voiceName(control.media.voice),
        });
    const version = ` (SHA-256 ${sha.slice(0, 8)}…${sha.slice(-8)} de la entrega revisada), miniatura y subtítulos de la ejecución ${control.run}.`;
    writeFileSync(sheet, refreshSheet(text, chapters, version));
    const resize = [
      'import sys',
      'from PIL import Image',
      "Image.open(sys.argv[1]).convert('RGB').resize((1280, 720), Image.LANCZOS).save(sys.argv[2], quality=90, optimize=True)",
    ].join('\n');
    const made = spawnSync(studioTools(ENGINE_DIR, REPO_ROOT).python, ['-c', resize, files.poster, thumb], { encoding: 'utf8', windowsHide: true });
    if (made.status !== 0) throw new Error(`miniatura: ${made.stderr || made.error}`);
    console.log(`Ficha · ${sheet}\nMiniatura · ${thumb}\nEscribe el resumen si falta y sigue con --comprobar.`);
    return;
  }

  if (!existsSync(sheet) || !existsSync(thumb)) throw new Error('empieza por --preparar');
  const meta = { ...readSheet(readFileSync(sheet, 'utf8')), track: manifest.track };
  const problems = uploadProblems(meta, chapters, seconds, { titleMax: TITLE_MAX, tagsMax: TAGS_MAX_CHARS, tagsLength });
  if (statSync(thumb).size > THUMB_MAX_BYTES) problems.push('miniatura de más de 2 MB');
  if (state.videoId && state.sha256 !== sha)
    problems.push(`ya hay otra versión subida (${state.videoId}): sigue «Corregir un vídeo ya subido» de produccion-blender.md`);
  if (problems.length) throw new Error('no está listo para subir\n- ' + problems.join('\n- '));
  if (opt.comprobar) {
    console.log(JSON.stringify({ meta, sha256: sha, privacy: 'private', state }, null, 2));
    console.log('Listo para subir en privado.');
    return;
  }

  const token = await signIn();
  const fd = openSync(files.video, 'r');
  let final;
  try {
    final = await runUpload({
      fetch,
      token,
      meta,
      files: {
        size: fstatSync(fd).size,
        readChunk: (start, end) => {
          const buf = Buffer.alloc(end - start + 1);
          readSync(fd, buf, 0, buf.length, start);
          return buf;
        },
        poster: { bytes: readFileSync(thumb), file: thumb },
        vtt: readFileSync(files.vtt, 'utf8'),
      },
      state: { ...state, sha256: sha },
      saveState,
      privacy: 'private',
      sleep: (ms) => new Promise((r) => setTimeout(r, ms)),
    });
  } finally {
    closeSync(fd);
  }
  if (!final.disclosureConfirmed) {
    // The rest of the status goes back as it is: this never changes the visibility.
    const status = await setStatus(token, await onYoutube(token, final.videoId), { containsSyntheticMedia: true });
    if (status.containsSyntheticMedia === true) saveState({ ...final, disclosureConfirmed: true });
    else console.warn('AVISO: la voz sintética no ha quedado declarada. Repite --subir o márcalo en Studio.');
  }
  console.log(`\nhttps://youtu.be/${final.videoId}\nStudio: https://studio.youtube.com/video/${final.videoId}/edit`);
}

async function signIn() {
  const folder = process.env.YOUTUBE_CREDENTIALS_DIR || path.join(ENGINE_DIR, 'youtube');
  const client = parseClientSecret(readFileSync(path.join(folder, 'client_secret.json'), 'utf8'));
  const token = await refreshAccessToken({ fetch, client, refreshToken: read(path.join(folder, 'token.json')).refresh_token });
  assertChannel(await myChannel({ fetch, token }));
  return token;
}

async function call(token, route, init = {}) {
  const res = await fetch(API + route, { ...init, headers: { Authorization: `Bearer ${token}`, ...init.headers } });
  const body = await res.json();
  if (!res.ok) throw new Error(`YouTube ${res.status}: ${body.error?.message}`);
  return body;
}

async function onYoutube(token, id) {
  const video = (await call(token, `videos?part=snippet,status,contentDetails,processingDetails&id=${id}`)).items?.[0];
  if (!video) throw new Error('YouTube aún no devuelve el vídeo. Espera un poco y repite la orden');
  return video;
}

async function setStatus(token, video, changes) {
  const status = { ...video.status, ...changes };
  for (const k of ['uploadStatus', 'failureReason', 'rejectionReason', 'publishAt']) delete status[k];
  const body = await call(token, 'videos?part=status', {
    method: 'PUT',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ id: video.id, status }),
  });
  return body.status;
}

async function report(token, { videoId, playlist }) {
  const { snippet, status, contentDetails, processingDetails } = await onYoutube(token, videoId);
  const captions = (await call(token, `captions?part=snippet&videoId=${videoId}`)).items ?? [];
  const listed = playlist ? (await call(token, `playlistItems?part=snippet&playlistId=${playlist}&videoId=${videoId}`)).items : [];
  console.log(
    JSON.stringify(
      {
        título: snippet.title,
        visibilidad: status.privacyStatus,
        vozSintética: status.containsSyntheticMedia === true,
        duración: contentDetails.duration,
        definición: contentDetails.definition,
        proceso: processingDetails?.processingStatus,
        subtítulos: captions.map((c) => `${c.snippet.language} · ${c.snippet.trackKind} · ${c.snippet.status}`),
        enLista: listed?.length > 0,
      },
      null,
      2
    )
  );
}

main().catch((e) => {
  console.error('Subida detenida. ' + e.message);
  process.exitCode = 1;
});
