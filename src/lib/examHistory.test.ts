import { expect, it } from 'vitest';
import { returnDistance } from './examHistory';

it('restores a multi-entry Back or Forward without a new history entry', () => {
  expect(returnDistance({ browser: 4 }, { browser: 1 })).toBe(3);
  expect(returnDistance({ browser: 1 }, { browser: 3 })).toBe(-2);
});

it('prefers native offsets across manually edited hash entries', () => {
  expect(returnDistance({ browser: 4, router: 1 }, { browser: 1, router: 0 })).toBe(3);
  expect(returnDistance({ browser: 4, router: 1 }, { browser: 5 })).toBe(-1);
});

it('supports older browsers and never reloads or guesses an unknown direction', () => {
  expect(returnDistance({ router: 1 }, { router: 0 })).toBe(1);
  expect(returnDistance({ router: 0 }, { router: 1 })).toBe(-1);
  expect(returnDistance({ browser: -1 }, { browser: 1 })).toBeNull();
  expect(returnDistance({ browser: 3 }, { router: 1 })).toBeNull();
  expect(returnDistance({ router: 3 }, { router: 3 })).toBeNull();
  expect(returnDistance({ router: 1.5 }, { router: 0 })).toBeNull();
});
