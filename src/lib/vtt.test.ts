import { describe, expect, it } from 'vitest';
import { parseVtt } from './vtt';

describe('parseVtt', () => {
  it('handles a BOM, CRLF, cue identifiers and settings without decoding entities', () => {
    const source =
      '\uFEFFWEBVTT\r\n\r\nidentifier\r\n00:00.000 --> 00:02.500 align:start\r\n' +
      '<v Voice> Primer </v>\r\nSegon &amp; literal\r\n\r\n00:01.000 --> 00:01.500\r\nOverlap';

    expect(parseVtt(source)).toEqual([
      { start: 0, end: 2.5, text: 'Primer \nSegon &amp; literal' },
      { start: 1, end: 1.5, text: 'Overlap' },
    ]);
  });

  it('preserves source order and returns fresh arrays and cue objects', () => {
    const source = 'WEBVTT\n\n0:2 --> 0:4\nLater\n\n0:1 --> 0:3\nEarlier';
    const first = parseVtt(source);
    const second = parseVtt(source);

    expect(first).toEqual([
      { start: 2, end: 4, text: 'Later' },
      { start: 1, end: 3, text: 'Earlier' },
    ]);
    expect(second).toEqual(first);
    expect(second).not.toBe(first);
    expect(second[0]).not.toBe(first[0]);
    expect(second[1]).not.toBe(first[1]);
    expect(Object.keys(first[0])).toEqual(['start', 'end', 'text']);
  });

  it('drops malformed, non-finite, non-increasing and empty cues', () => {
    const source = [
      'WEBVTT',
      '0:0-->0:1\nNo spaces',
      '0:2 --> 0:2\nEqual',
      '0:3 --> 0:2\nReverse',
      '0:bad --> 0:2\nInvalid',
      '0:0 --> 0:1e309\nInfinite',
      '0:0 --> 0:2\n<b> </b>',
      '0:0 --> 0:2',
    ].join('\n\n');

    expect(parseVtt(source)).toEqual([]);
  });

  it('only considers the first arrow line in a section', () => {
    const source =
      'WEBVTT\n\nNOTE text --> invalid\n0:1 --> 0:2\nShadowed\n\n' +
      '0:3 --> 0:4 align:start --> ignored\nFirst\n0:4 --> 0:5\nInline timing';

    expect(parseVtt(source)).toEqual([
      { start: 3, end: 4, text: 'First\n0:4 --> 0:5\nInline timing' },
    ]);
  });

  it('preserves historical Number conversions in timestamp parts', () => {
    const source = [
      'WEBVTT',
      ': --> 0:1\nEmpty components',
      '0:-1 --> 0:0\nNegative time',
      '0:1e2 --> 0:0x100\nScientific and hexadecimal',
      '1:2:3 --> 1:2:4\nThree parts',
      '1:60 --> 2:1\nNo seconds limit',
    ].join('\n\n');

    expect(parseVtt(source)).toEqual([
      { start: 0, end: 1, text: 'Empty components' },
      { start: -1, end: 0, text: 'Negative time' },
      { start: 100, end: 256, text: 'Scientific and hexadecimal' },
      { start: 3723, end: 3724, text: 'Three parts' },
      { start: 120, end: 121, text: 'No seconds limit' },
    ]);
  });

  it('returns no cues for an empty source, a header only or CR-only lines', () => {
    expect(parseVtt('')).toEqual([]);
    expect(parseVtt('WEBVTT\n\n')).toEqual([]);
    expect(parseVtt('   \n\t')).toEqual([]);
    expect(parseVtt('WEBVTT\r00:00.000 --> 00:01.000\rLine')).toEqual([]);
  });

  it('does not silently coerce invalid runtime input', () => {
    expect(() => Reflect.apply(parseVtt, undefined, [null])).toThrow(TypeError);
  });
});
