// Usage: node scripts/summarize-tasks.mjs <one JSONL file from measure-study.cjs>
import { readFileSync } from 'node:fs';
import { strict as assert } from 'node:assert';
const rows=readFileSync(process.argv[2],'utf8').split(/\r?\n/).filter(s=>s.startsWith('{')).map(s=>JSON.parse(s));
assert.ok(rows.length>0);
const sum=x=>x.reduce((n,v)=>n+v,0);
function median(values) {
  const x=values.slice().sort((a,b)=>a-b);
  return (x[Math.floor(x.length/2)]+x[Math.floor((x.length-1)/2)])/2;
}
const metrics=r=>{
  const before=r.tasks.filter(([start])=>start<r.ready);
  const duration=tasks=>sum(tasks.map(([,d])=>d));
  return [duration(r.tasks),duration(before),duration(r.tasks)-duration(before),
    sum(r.tasks.map(([,d])=>Math.max(0,d-50)))];
};
console.log('| Ruta | Versión | Cargas | Total | Antes | Después | Exceso | Tareas de 50–59 ms |');
console.log('|---|---|---:|---:|---:|---:|---:|---:|');
const traces=[];
for(const route of new Set(rows.map(r=>r.route))){
  const group=rows.filter(r=>r.route===route);
  assert.equal(group.length%2,0);
  group.forEach((r,i)=>{
    assert.equal(r.round,Math.floor(i/2)+1);
    assert.equal(r.version,(i%2)^((r.round-1)%2));
    if(r.trace) assert.equal(r.trace.matched.length,r.tasks.length);
  });
  const series=[0,1].map(v=>group.filter(r=>r.version===v));
  for (const [v,set] of series.entries()){
    const tasks=set.flatMap(r=>r.tasks);
    const values=metrics(set[0]).map((_,i)=>median(set.map(r=>metrics(r)[i])));
    console.log('| '+[route,v,set.length,...values,tasks.filter(([,d])=>d>=50&&d<60).length+'/'+tasks.length].join(' | ')+' |');
    if(!set[0].trace)continue;
    const counts={};
    for(const row of set) row.trace.matched.forEach((events,i)=>{
      const phase=row.tasks[i][0]<row.ready?'inicio':'uso';
      const [event,ms,module]=events?.[0]??[];
      const layout=events?.find(e=>e[0]==='Layout');
      const name=layout && layout[1]>=ms/2 ? 'Layout' : event ? event+(module?' '+module:'') : 'sin atribuir';
      const key=phase+' '+name;
      counts[key]=(counts[key]??0)+1;
    });
    const reads=set.flatMap(r=>r.trace.headerReads??[]);
    const probe=set.every(r=>Array.isArray(r.trace.headerReads));
    traces.push([route,v,counts,probe?reads.length:'—',probe?reads.filter(([,d])=>d>=50).length:'—',median(set.map(r=>sum(r.trace.layouts.map(([,d])=>d))))]);
  }
  const paired=series[0].map((r,i)=>metrics(r).map((v,j)=>metrics(series[1][i])[j]-v));
  console.log('| '+[route,'Δ por pareja',paired.length,...paired[0].map((_,i)=>median(paired.map(x=>x[i]))),''].join(' | ')+' |');
}
if(traces.length){
  console.log('\n| Ruta | Versión | Tareas por fase y evento | Lecturas de altura | Lecturas ≥50 ms | Maquetación ≥50 ms |');
  console.log('|---|---|---|---:|---:|---:|');
  for(const [route,v,counts,...rest] of traces) console.log('| '+[route,v,
    Object.entries(counts).sort().map(([name,n])=>name+' '+n).join(', '),...rest].join(' | ')+' |');
}
