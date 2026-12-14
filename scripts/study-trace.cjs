// Opt-in local profiling only. Keep the CDP timeline in memory and emit
// aggregated timing and event names, never page text or complete traces.
const categories = 'devtools.timeline,blink.user_timing,toplevel,v8.execute';
async function startTrace(client,page) {
  // A read before the first ResizeObserver delivery may force synchronous layout.
  // Time the existing reads only, without asking the document to lay out again.
  const probeHeader=process.env.STUDY_HEADER!=='0';
  if(probeHeader) await page.addInitScript(()=>{
    const descriptor=Object.getOwnPropertyDescriptor(HTMLElement.prototype,'offsetHeight');
    window.headerReads=[];
    Object.defineProperty(HTMLElement.prototype,'offsetHeight',{...descriptor,get(){
      if(this.tagName!=='HEADER') return descriptor.get.call(this);
      const start=performance.now();
      const value=descriptor.get.call(this);
      window.headerReads.push([Math.round(start),Math.round(performance.now()-start)]);
      return value;
    }});
  });
  const events = [];
  client.on('Tracing.dataCollected', e => events.push(...e.value));
  await client.send('Tracing.start', {categories, transferMode:'ReportEvents'});
  return async (markTime, tasks) => {
    const done = new Promise(resolve=>client.once('Tracing.tracingComplete',resolve));
    await client.send('Tracing.end');
    const {dataLossOccurred}=await done;
    if(dataLossOccurred) throw Error('Incomplete Chromium trace');
    return {...attribute(events,markTime,tasks), headerReads:probeHeader ? await page.evaluate(()=>window.headerReads) : undefined};
  };
}

function attribute(events,markTime,tasks) {
  const mark=events.find(e=>e.name==='study-ready' && e.cat.includes('blink.user_timing'));
  if(!mark) throw Error('Missing ready mark');
  const origin=mark.ts-markTime*1000;
  const thread=events.filter(e=>e.pid===mark.pid && e.tid===mark.tid && e.ph==='X' && e.dur);
  const runs=thread.filter(e=>(e.name==='RunTask'||e.name==='ThreadControllerImpl::RunTask') && e.dur>=40000);
  const matched = tasks.map(([start,duration])=>{
    const candidates=runs.filter(e=>Math.abs((e.ts-origin)/1000-start)<5);
    const task=candidates.sort((a,b)=>Math.abs(a.dur/1000-duration)-Math.abs(b.dur/1000-duration))[0];
    if(!task || Math.abs(task.dur/1000-duration)>Math.max(12,duration*.3)) return null;
    const inside=thread.filter(e=>e!==task && e.ts>=task.ts && e.ts+e.dur<=task.ts+task.dur);
    return inside.filter(e=>e.dur>=3000 && !/SimpleWatcher|ThreadController|^RunTask$/.test(e.name)).sort((a,b)=>b.dur-a.dur).slice(0,5).map(e=>{
      const url=e.args?.data?.url || e.args?.data?.scriptName || '';
      const module=/\/assets\/([\w-]+)-[\w-]{8}\.js$/.exec(url)?.[1];
      return [e.name,Math.round(e.dur/1000),...(module?[module]:[])];
    });
  });
  const layouts=thread.filter(e=>e.name==='Layout' && e.dur>=50000)
    .map(e=>[Math.round((e.ts-origin)/1000),Math.round(e.dur/1000)]);
  return {matched,layouts};
}
module.exports={startTrace,attribute};
