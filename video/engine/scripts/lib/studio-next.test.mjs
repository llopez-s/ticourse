import test from 'node:test';
import assert from 'node:assert/strict';
import { firstPending } from './studio-next.mjs';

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
