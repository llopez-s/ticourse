import type { Supuesto } from '../../lib/supuesto';

// Un import() por id: cada supuesto es su propio trozo y no entra en el paquete
// principal. Los metadatos viven aparte (data/opo/supuestos/meta.ts).
const LOADERS: Record<string, () => Promise<{ default: Supuesto }>> = {
  op1s1: () => import('../opo/supuestos/op1s1'),
  op2s1: () => import('../opo/supuestos/op2s1'),
  op2s2: () => import('../opo/supuestos/op2s2'),
  op3s1: () => import('../opo/supuestos/op3s1'),
  op3s2: () => import('../opo/supuestos/op3s2'),
  op4s1: () => import('../opo/supuestos/op4s1'),
  op4s2: () => import('../opo/supuestos/op4s2'),
  op5s1: () => import('../opo/supuestos/op5s1'),
  op5s2: () => import('../opo/supuestos/op5s2'),
  op6s1: () => import('../opo/supuestos/op6s1'),
  op6s2: () => import('../opo/supuestos/op6s2'),
};

export const SUPUESTO_IDS: readonly string[] = Object.keys(LOADERS);

export async function loadSupuesto(id: string): Promise<Supuesto | undefined> {
  const load = Object.hasOwn(LOADERS, id) ? LOADERS[id] : undefined;
  return load ? (await load()).default : undefined;
}
