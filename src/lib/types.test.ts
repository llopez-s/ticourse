import { describe, expect, it } from 'vitest';
import type { Domain, TrackId } from './types';

describe('types', () => {
  it('accepts all tracks and the Security+ domains', () => {
    const tracks: TrackId[] = ['gcti', 'secplus', 'opo', 'actic'];
    const d: Domain = 'General Security Concepts';
    expect(tracks).toHaveLength(4);
    expect(d).toBe('General Security Concepts');
  });
});
