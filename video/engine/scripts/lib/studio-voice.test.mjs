import test from 'node:test';
import assert from 'node:assert/strict';
import { VOICES, voiceCredit, voiceFor, voiceName } from './studio-voice.mjs';

test('new episodes get the usual voice and the ones already made keep theirs', () => {
  assert.equal(voiceFor({ slug: 'mpls-sara-arcedo' }).key, 'locutor');
  for (const slug of ['hora-arcedo', 'dns-arcedo', 'remoto-arcedo']) assert.equal(voiceFor({ slug }).key, 'norte');
});

test('video.json can choose the voice, also against the usual one', () => {
  assert.equal(voiceFor({ slug: 'mpls-sara-arcedo', narrator: 'norte' }).id, 'qwc-norte-plaza');
  assert.equal(voiceFor({ slug: 'remoto-arcedo', narrator: 'locutor' }).id, 'qwc-locutor-radio');
  assert.throws(() => voiceFor({ slug: 'x', narrator: 'sarah' }), /Voz desconocida · sarah\. Usa norte, locutor/);
});

test('every voice of the registry can be verified and named, and no episode has two', () => {
  const voices = Object.values(VOICES.voices);
  assert.ok(Object.hasOwn(VOICES.voices, VOICES.usual));
  for (const v of voices) {
    assert.ok(v.id && v.name && v.phrase && v.emotions.length);
    for (const file of ['referencia.wav', 'referencia.npy']) assert.match(v.sha256[file], /^[0-9a-f]{64}$/);
  }
  assert.equal(new Set(voices.map((v) => v.id)).size, voices.length);
  const made = voices.flatMap((v) => v.made ?? []);
  assert.equal(new Set(made).size, made.length);
});

test('names and credits come from the voice that speaks', () => {
  assert.equal(voiceName('qwc-norte-plaza'), 'Norte');
  assert.equal(voiceName('Norte'), 'Norte');
  // Published transcripts already carry this sentence.
  assert.equal(voiceCredit('Norte'), 'Locución sintética en español de España con la voz Norte, creada con Qwen3-TTS de Qwen Team.');
});
