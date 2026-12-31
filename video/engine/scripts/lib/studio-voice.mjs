// Which synthetic voice narrates a studio episode. The registry is shared with studio/voces.py.
import { readFileSync } from 'node:fs';
import { join } from 'node:path';

export const VOICES = JSON.parse(readFileSync(new URL('../../studio/voces.json', import.meta.url), 'utf8'));

/**
 * `narrator` in video.json decides. Without it, an episode already made with a voice keeps that voice, so redoing
 * it never changes who speaks, and any other episode gets the default one.
 */
export function voiceFor({ slug, narrator }, { voices, usual } = VOICES) {
  const key = narrator ?? Object.keys(voices).find((k) => voices[k].made?.includes(slug)) ?? usual;
  if (!Object.hasOwn(voices, key)) throw Error('Voz desconocida · ' + key + '. Usa ' + Object.keys(voices).join(', '));
  return { key, ...voices[key] };
}

/** A person's name for the identifier that takes and deliveries keep. */
export const voiceName = (id) => Object.values(VOICES.voices).find((v) => v.id === id)?.name ?? id;

export const voiceFolder = (engine, voice) => join(engine, 'voices', voice.id);

export const voiceCredit = (name) =>
  `Locución sintética en español de España con la voz ${name}, creada con Qwen3-TTS de Qwen Team.`;
