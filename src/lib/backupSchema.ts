// Strict, bounded JSON decoders shared by both layers of the progress export.
export type Check = (value: unknown) => boolean;
const object = (v: unknown): v is Record<string, unknown> =>
  v !== null && typeof v === 'object' && !Array.isArray(v);
export const text: Check = (v) => typeof v === 'string' && v.length > 0 && v.length <= 256;
export const day: Check = (v) => typeof v === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(v)
  && Number.isFinite(Date.parse(v)) && new Date(v).toISOString().slice(0, 10) === v;
export const stamp: Check = (v) => typeof v === 'string' && v.length <= 40 && Number.isFinite(Date.parse(v));
export const range = (min: number, max: number): Check =>
  (v) => typeof v === 'number' && Number.isFinite(v) && v >= min && v <= max;
export const count: Check = (v) => typeof v === 'number' && Number.isSafeInteger(v) && v >= 0;
export const flag: Check = (v) => typeof v === 'boolean';
export const list = (check: Check): Check => (v) => Array.isArray(v) && v.length <= 25000 && v.every(check);
export const map = (check: Check, key: Check = text): Check => (v) => object(v)
  && Object.keys(v).length <= 25000
  && Object.entries(v).every(([k, entry]) => key(k) && !Object.hasOwn(Object.prototype, k) && k !== 'prototype' && check(entry));
export const shape = (required: Record<string, Check>, optional: Record<string, Check> = {}): Check =>
  (v) => object(v)
    && Object.entries(required).every(([key, check]) => Object.hasOwn(v, key) && check(v[key]))
    && Object.entries(v).every(([key, entry]) =>
      Object.hasOwn(required, key) || (Object.hasOwn(optional, key) && optional[key](entry)));
