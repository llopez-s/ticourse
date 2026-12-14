import { readFileSync } from 'node:fs';
const rows = process.argv.slice(2).flatMap(name => readFileSync(name, 'utf8')
  .split(/\r?\n/).filter(line=>line.startsWith('{')).map(line=>JSON.parse(line)));

function stats(values) {
  const x = values.slice().sort((a,b)=>a-b);
  const q = f => x[Math.ceil(x.length*f)-1];
  const median = (x[Math.floor(x.length/2)] + q(.5)) / 2;
  return [median,q(.75),x[0]+'–'+x.at(-1),q(.75)-q(.25)].join('/');
}

const replay = rows.some(r => r.wait !== undefined);
if (replay) {
  if (rows.length % 8) throw Error('Incomplete four-round search replay');
  for (let i=0; i<rows.length; i++) {
    const row = rows[i];
    const round = Math.floor(i/2);
    const expectedWait = [0,3].includes(round%4) ? 'text' : 'results';
    if (row.route !== 'search' || row.round !== round+1 || row.wait !== expectedWait ||
        row.version !== (round+i)%2 || typeof row.committed !== 'boolean')
      throw Error('Unexpected search replay order or missing observation at row '+(i+1));
  }
  console.log('Consulta completa tras la primera interacción en '+rows.filter(r=>r.committed).length+' de '+rows.length+' cargas.\n');
}
const label = r => replay ? r.route+' ('+r.wait+')' : r.route;

console.log('| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |');
console.log('|---|---|---:|---:|---:|---:|---|---|---|---|');
for (const route of new Set(rows.map(label))) {
  for (const version of [0,1]) {
    const group = rows.filter(r=>label(r)===route && r.version===version);
    const first = group[0];
    if (!first || group.some(x=>x.transferred!==first.transferred || x.decoded!==first.decoded))
      throw Error('Inconsistent builds for '+route);
    const statsFor = key => stats(group.map(x=>x[key]));
    console.log('| '+[route,version?'Nueva':'Base',group.length,first.transferred,first.decoded,first.requests,
      statsFor('ready'),statsFor('cost'),statsFor('subsequent'),
      stats(group.map(x=>x.tasks.reduce((n,[,ms])=>n+ms,0)))].join(' | ')+' |');
  }
}
