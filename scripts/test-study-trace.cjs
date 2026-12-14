const {test}=require('node:test');
const assert=require('node:assert/strict');
const {attribute}=require('./study-trace.cjs');

const mark={name:'study-ready',pid:7,tid:2,ts:1200000,cat:'blink.user_timing'};
const event=(name,ms,duration,tid=2)=>({name,ts:1000000+ms*1000,dur:duration*1000,ph:'X',pid:7,tid});

test('aligns performance timestamps, retaining anonymous duration summaries on the marked thread',()=>{
  const trace=[
    mark,event('ThreadControllerImpl::RunTask',12,82),
    {...event('FunctionCall',13,81),args:{data:{url:'http://localhost/assets/main-xYz12345.js'}}},
    event('Layout',14,63),event('Layout',12,80,3),
    event('RunTask',104,71),event('v8.evaluateModule',110,55),
    event('Layout',230,99),
  ];
  assert.deepEqual(attribute(trace,200,[[12,83],[104,71],[900,72]]),{
    matched:[[['FunctionCall',81,'main'],['Layout',63]],[['v8.evaluateModule',55]],null],
    layouts:[[14,63],[230,99]],
  });
});

test('rejects missing clock anchor and leaves uncertain matches unattributed',()=>{
  assert.throws(()=>attribute([],100,[]),/Missing ready/);
  const trace=[mark,event('RunTask',12,102),event('Layout',12,45)];
  assert.deepEqual(attribute(trace,200,[[12,52],[22,102]]),{matched:[null,null],layouts:[]});
});

test('never exports trace arguments, full URLs or arbitrary page data',()=>{
  const trace=[mark,event('RunTask',50,80),
    {...event('FunctionCall',55,70),args:{data:{url:'https://example.org/doc?example=1',payload:'synthetic'}}}];
  assert.deepEqual(attribute(trace,200,[[50,80]]).matched,[[['FunctionCall',70]]]);
});
