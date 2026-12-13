const {chromium}=require('playwright');
const {buildSync}=require('esbuild');
const fs=require('node:fs');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CH});
 try {
 const p=await browser.newPage({viewport:{width:390,height:844}});
 const c=await p.context().newCDPSession(p);
 await c.send('Emulation.setCPUThrottlingRate',{rate:2});
 const body=buildSync({entryPoints:['src/lib/courseSearch.ts'],bundle:true,format:'iife',globalName:'engine',write:false}).outputFiles[0].text;
 await p.addScriptTag({content:body});
 const {default:scope}=await import(require('node:url').pathToFileURL(require('node:path').resolve('dist/assets',fs.readdirSync('dist/assets').find(f=>f.includes('course-search-opo-')))));
 console.table(await p.evaluate(scope=>{
 const out=[];
 for(let i=0;i<9;i++){
 const search=engine.createCourseSearch(scope);
 const t=performance.now();
 const results=search('DNS');
 const b=performance.now();
 search('DNS');const end=performance.now();
 out.push({cold:Math.round(b-t),warm:Math.round(end-b),hits:results.length,fields:scope.rows.reduce((n,r)=>n+r.fields.length,0)});
 }
 return out;
 },scope));
 } finally {await browser.close()}
})();
