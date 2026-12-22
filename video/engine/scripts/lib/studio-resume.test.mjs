import assert from 'node:assert/strict';
import { existsSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { test } from 'node:test';
import { detour, parsePhase, pausedMessage, resumed } from './studio-resume.mjs';

const phases = ['validar', 'voz', 'alinear', 'pases', 'producir', 'revisar', 'estado', 'pausa', 'reanudar', 'doctor'];

test('a phase alone, nothing, and reanudar mean what they always did', () => {
  assert.deepEqual(parsePhase([], phases), { phase: 'producir', resume: false });
  assert.deepEqual(parsePhase(['voz'], phases), { phase: 'voz', resume: false });
  assert.deepEqual(parsePhase(['reanudar'], phases), { phase: 'reanudar', resume: true });
});

test('after a pause another phase can go first, only when it is asked for', () => {
  assert.deepEqual(parsePhase(['reanudar', 'voz'], phases), { phase: 'voz', resume: true });
  const wrong = ['voz alinear', 'reanudar pausa', 'reanudar validar', 'reanudar otra', 'otra', 'reanudar voz x'];
  for (const text of wrong) assert.equal(parsePhase(text.split(' '), phases), null, text);
});

test('another phase keeps the design and the cache profile of the paused request, not its limits', () => {
  const profile = { designFile: 'plan.json', threads: 2, batch: 2, sharedLibrary: true, compact: false };
  const old = { phase: 'pases', scene: 's12', take: 's12-01', anchors: true, ...profile };
  assert.equal(resumed(old, 'reanudar'), old);
  assert.deepEqual(resumed(old, 'voz'), profile);
  assert.match(pausedMessage(old, 'voz'), /en pausa · pases.*«reanudar».*«reanudar voz»/);
});

test('without a stored request the way out is said, and it works', () => {
  assert.throws(() => resumed(undefined, 'reanudar'), /ninguna orden guardada.*«reanudar <fase>»/);
  assert.equal(resumed(undefined, 'voz').designFile, undefined);
  assert.doesNotMatch(pausedMessage(undefined, 'voz'), /«reanudar»/);
});

function folder(t, request) {
  const work = mkdtempSync(join(tmpdir(), 'desvio-'));
  t.after(() => rmSync(work, { recursive: true, force: true }));
  const file = (name) => join(work, name);
  writeFileSync(file('pausa'), '{}');
  writeFileSync(file('solicitud.json'), JSON.stringify(request));
  return { way: detour(work), file, job: () => JSON.parse(readFileSync(file('solicitud.json'), 'utf8')) };
}
const paused = { phase: 'pases', scene: 's12', anchors: true };

test('a detour gives the paused request back whole when it ends, even after a failed attempt', (t) => {
  const { way, file, job } = folder(t, paused);
  way.begin('voz');
  assert.equal(existsSync(file('pausa')), false);
  writeFileSync(file('solicitud.json'), '{"phase":"voz"}');
  // The detour stops too: its own pause must not replace the first request.
  writeFileSync(file('pausa'), '{}');
  way.begin('alinear');
  writeFileSync(file('solicitud.json'), '{"phase":"alinear"}');
  assert.match(way.end('alinear'), /pendiente.*pases.*«reanudar»/);
  assert.deepEqual(job(), paused);
  assert.equal(existsSync(file('pausa')), true);
  assert.equal(existsSync(file('solicitud-pausada.json')), false);
});

test('resuming, repeating the same phase or producing it all leaves nothing pending', (t) => {
  for (const phase of ['pases', 'producir']) {
    const { way, file } = folder(t, paused);
    way.begin(phase);
    assert.equal(way.end(phase), null);
    assert.equal(existsSync(file('pausa')), false);
  }
  const { way, file } = folder(t, paused);
  way.begin('reanudar');
  assert.equal(way.end('pases'), null);
  assert.equal(existsSync(file('solicitud-pausada.json')), false);
});
