const fs=require('node:fs'),path=require('node:path');
const {pathToFileURL}=require('node:url');
const assert=require('node:assert/strict');
async function bank(dir){
 const assets=path.resolve(dir,'assets');
 const result=new Map();
 for(const f of fs.readdirSync(assets).filter(s=>/^quiz-/.test(s))){
  const {default:quiz}=await import(pathToFileURL(path.resolve(assets,f)));
  for(const q of quiz)result.set(q.id,q);
 }
 return result;
}
(async()=>{
 const baseline=await bank(process.argv[2]);
 const current=await bank(process.argv[3]||'dist');
 assert.equal(baseline.size,current.size);
 let changed=0, general=0;
 for(const [id,q] of current){
   const {choiceExplanations:a,...before}=baseline.get(id);
   const {choiceExplanations:b,...after}=q;
   if(before.explain!==after.explain){
     general++;
     assert.match(before.explain,/(primera|segunda|tercera|cuarta|última) opción/i);
     assert.doesNotMatch(after.explain,/(primera|segunda|tercera|cuarta|última) opción/i);
     assert.ok(after.explain.trim());
     before.explain=after.explain;
   }
   assert.deepEqual(after,before,id);
   if(JSON.stringify(a)!==JSON.stringify(b)){
     changed++;
     assert.equal(b.length,q.choices.length,id);
     assert.equal(new Set(b).size,b.length,id);
     assert.ok(b.every(text=>text.trim()&&!/does not meet the specific requirement/i.test(text)),id);
   }
 }
 console.log(current.size,'unchanged keys and question bodies.',changed,'updated sets of explanations.',general,'position references revised.');
})();
