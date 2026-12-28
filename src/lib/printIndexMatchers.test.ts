import { describe, expect, it } from 'vitest';
import { anchorKey, makeTest, selectAnchor, termMatchers } from './printIndexMatchers';

describe('printed index literal planning', () => {
  it('distinguishes acronyms and expansions from parenthesized qualifiers', () => {
    expect(termMatchers('ABC (Alpha Beta Circle)')).toEqual({
      singles: ['ABC', 'Alpha Beta Circle'], sets: [],
    });
    expect(termMatchers('Orbit (Atlas)', ['path'])).toEqual({
      singles: ['Orbit', 'path'], sets: [],
    });
    expect(termMatchers('ABC / XYZ')).toEqual({ singles: ['ABC', 'XYZ'], sets: [] });
    expect(termMatchers('moon → star', ['a', 'Moonlight'])).toEqual({
      singles: ['Moonlight'], sets: [['moon', 'star']],
    });
    expect(termMatchers('ABC (Alpha Beta Circle) map')).toEqual({
      singles: ['ABC map', 'Alpha Beta Circle', 'Alpha Beta Circle map'], sets: [],
    });
  });
  it('keeps literal matching, acronym case and Unicode word boundaries', () => {
    expect(makeTest('AB')('ab')).toBe(false);
    expect(makeTest('AB')(' AB.')).toBe(true);
    expect(makeTest('Moon+star')(' moon+STAR.')).toBe(true);
    expect(makeTest('Moon+star')(' moonXstar.')).toBe(false);
    expect(makeTest('key')('ékey')).toBe(false);
    expect(makeTest('key')('Key')).toBe(true);
    expect(makeTest('scale')('ſcale')).toBe(true);
  });
  it('selects the longest ASCII run, retaining the first tie and Unicode fold', () => {
    expect(selectAnchor('ab xyz cde')).toBe('xyz');
    expect(selectAnchor('Key ſcale')).toBe('scale');
    expect(selectAnchor('δέλτα')).toBe('');
    expect(anchorKey('KEY')).toBe('key');
  });
});
