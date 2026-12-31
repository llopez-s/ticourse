import test from 'node:test';
import assert from 'node:assert/strict';
import { byLesson, firstPending, shownLessons } from './studio-next.mjs';

const rows = [
  { slug: 'ya-hecho', track: 'secplus', status: 'integrated' },
  { slug: 'siguiente', track: 'opo', status: 'scripted' },
  { slug: 'voz', track: 'opo', status: 'recorded' },
  { slug: 'completo', track: 'opo', status: 'finished' },
  { slug: 'a-piloto', track: 'opo', status: 'scripted' },
  { slug: 'b-encargo', track: 'opo', status: 'scripted' },
  { slug: 'otro', track: 'gcti', status: 'scripted' },
];
test('siguiente respeta la pista, el trabajo iniciado y las reservas de otras ramas', () => {
  const checked = [];
  const opts = {
    started: (id) => id === 'a-piloto',
    verify: (id) => {
      checked.push(id);
      if (id === 'b-encargo') throw Error('Producción protegida. Revisa antes de continuar');
    },
  };
  const one = firstPending(rows, 'opo', opts);
  assert.equal(one.selected.slug, 'siguiente');
  assert.equal(one.omitted, 2);
  assert.deepEqual(checked, ['b-encargo', 'siguiente']);
  assert.equal(firstPending(rows, 'secplus', opts).selected, null);
  assert.equal(firstPending(rows, 'gcti', opts).selected.slug, 'otro');
  assert.equal(firstPending(rows, undefined, opts).selected.slug, 'otro');
  assert.throws(() => firstPending(rows, 'otra', opts), /Pista/);
});
test('un fallo de Git detiene la elección', () => {
  assert.throws(
    () =>
      firstPending(rows, undefined, {
        started: () => false,
        verify() {
          throw Error('Git no disponible');
        },
      }),
    /Git no disponible/
  );
});
test('el orden es el de las lecciones y antes van las primeras partes que faltan', () => {
  const list = [
    { slug: 'z-uno', track: 'opo', lesson: 'op2m1' },
    { slug: 'a-diez', track: 'opo', lesson: 'op2m10' },
    { slug: 'defensas', track: 'opo', lesson: 'op5m3', part: '2' },
    { slug: 'kerberos', track: 'opo', lesson: 'op5m3', part: '1' },
    { slug: 'ldap', track: 'opo', lesson: 'op5m1', gap: true },
    { slug: 'indice', track: 'gcti', lesson: 's6m1' },
  ];
  assert.deepEqual(
    [...list].sort(byLesson).map((r) => r.slug),
    ['indice', 'ldap', 'z-uno', 'a-diez', 'kerberos', 'defensas']
  );
});
test('solo cuentan las lecciones con un vídeo ya integrado', () => {
  const text =
    '// Generado\nexport const VIDEO_INVENTORY: VideoResource[] = ' +
    JSON.stringify([
      { id: 'a', lessonId: 'op1m1', status: 'integrated' },
      { id: 'b', lessonId: 'op1m2', status: 'scripted' },
    ]) +
    ';\n';
  assert.deepEqual([...shownLessons(text)], ['op1m1']);
});
