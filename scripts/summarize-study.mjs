import { readFileSync } from 'node:fs';
const rows = process.argv.slice(2).flatMap(name => readFileSync(name, 'utf8')
  .split(/\r?\n/).filter(line=>line.startsWith('{')).map(line=>JSON.parse(line)));

function stats(values) {
  const x = values.slice().sort((a,b)=>a-b);
  const q = f => x[Math.ceil(x.length*f)-1];
  const median = (x[Math.floor(x.length/2)] + q(.5)) / 2;
  return [median,q(.75),x[0]+'–'+x.at(-1),q(.75)-q(.25)].join('/');
}

console.log('| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |');
console.log('|---|---|---:|---:|---:|---:|---|---|---|---|');
for (const route of new Set(rows.map(r=>r.route))) {
  for (const version of [0,1]) {
    const group = rows.filter(r=>r.route===route && r.version===version);
    const first = group[0];
    if (!first || group.some(x=>x.transferred!==first.transferred || x.decoded!==first.decoded))
      throw Error('Inconsistent builds for '+route);
    const statsFor = key => stats(group.map(x=>x[key]));
    console.log('| '+[route,version?'Nueva':'Base',group.length,first.transferred,first.decoded,first.requests,
      statsFor('ready'),statsFor('cost'),statsFor('subsequent'),
      stats(group.map(x=>x.tasks.reduce((n,[,ms])=>n+ms,0)))].join(' | ')+' |');
  }
}
