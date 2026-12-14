import { expect, it } from 'vitest';
import { spawnSync } from 'node:child_process';
import { mkdtempSync, rmSync, rmdirSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { tmpdir } from 'node:os';

function summarize(rows: unknown[]) {
  const dir = mkdtempSync(join(tmpdir(), 'study-pairs-'));
  const file = join(dir, 'rows.jsonl');
  try {
    writeFileSync(file, rows.map(row=>JSON.stringify(row)).join('\n'));
    return spawnSync(process.execPath, ['scripts/summarize-study.mjs', file], { encoding: 'utf8' });
  } finally {
    rmSync(file);
    rmdirSync(dir);
  }
}

const pairs = ['text','results','results','text'].flatMap((wait,i) =>
  (i%2 ? [1,0] : [0,1]).map(version=>({
    route:'search', round:i+1, version, wait, committed:true,
    transferred:350, decoded:100, requests:1, ready:10, cost:wait==='text'?40:75, subsequent:7, tasks:[],
  })));

it('reports historical and current waits separately and counts uncommitted observations', () => {
  const run = summarize([{...pairs[0],committed:false},...pairs.slice(1)]);
  expect(run.status).toBe(0);
  expect(run.stdout).toContain('7 de 8');
  expect(run.stdout).toMatch(/search \(text\) \| Base \| 2 .*40\/40\/40–40\/0/);
  expect(run.stdout).toMatch(/search \(results\) \| Nueva \| 2 .*75\/75\/75–75\/0/);
});

it('rejects incomplete or reordered comparison runs', () => {
  expect(summarize(pairs.slice(1)).stderr).toContain('Incomplete');
  expect(summarize([...pairs].reverse()).stderr).toContain('Unexpected');
});

it('keeps ordinary measurements compatible', () => {
  const run = summarize(pairs.slice(0,2).map(row=>({...row,wait:undefined})));
  expect(run.status).toBe(0);
  expect(run.stdout).toContain('| search | Base | 1 |');
});
