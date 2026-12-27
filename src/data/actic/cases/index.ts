import type { Station } from './station';

export const loadStations: Record<string, () => Promise<Record<string, Station>>> = {
  ac1: async () => (await import('./area1')).area1,
  ac2: async () => (await import('./area2')).area2,
  ac3: async () => (await import('./area3')).area3,
  ac4: async () => (await import('./area4')).area4,
  ac5: async () => (await import('./area5')).area5,
};
