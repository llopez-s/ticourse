// Fresh, synthetic Chromium sessions. Run after building, with Playwright and axe-core on NODE_PATH.
const {chromium}=require('playwright');
const assert=require('node:assert/strict');

async function check(browser,base,width){
  const ctx=await browser.newContext({viewport:{width,height:760}});
  try{
    const page=await ctx.newPage();
    const key='alertopolis-labs-v1:supuesto/op1s1/practice/v1';
    const url=base+'#/supuesto/op1s1?mode=practice';
    const read=()=>page.evaluate(k=>localStorage.getItem(k),key);
    const seed=async raw=>{
      await page.evaluate(([k,v])=>v===null?localStorage.removeItem(k):localStorage.setItem(k,v),[key,raw]);
      await page.reload();
    };
    const press=(p,name)=>p.getByRole('button',{name,exact:true}).press('Enter');
    const input=p=>p.locator('input[id$="-num"]').first();
    await page.goto(url);
    await press(page,'Empezar');
    await input(page).fill('37');
    const draft=JSON.parse(await read());
    draft.current.draft.run.phaseIndex=999;
    for(const raw of ['{broken','{"version":99}',JSON.stringify(draft)]){
      await seed(raw);
      await page.getByText(/No se pudo abrir el cuaderno local/).waitFor();
      await press(page,'Empezar');
      await input(page).fill('38');
      assert.equal(await read(),raw);
      assert.equal(await input(page).inputValue(),'38');
    }
    await seed(null);
    await press(page,'Empezar');
    await input(page).fill('37');
    const old=await read();
    await page.evaluate(k=>{
      const write=Storage.prototype.setItem;
      Storage.prototype.setItem=function(name,value){
        if(name===k)throw new DOMException('Full','QuotaExceededError');
        write.call(this,name,value);
      };
      window.restore=()=>Storage.prototype.setItem=write;
    },key);
    await input(page).fill('40');
    await page.getByText(/No se está guardando tu progreso/).waitFor();
    assert.equal(await read(),old);
    await page.evaluate(()=>window.restore());
    await press(page,'Reintentar guardado');
    await page.getByText(/No se está guardando tu progreso/).waitFor({state:'hidden'});
    const next=await ctx.newPage();
    await next.goto(url);
    await press(next,'Continuar');
    assert.equal(await input(next).inputValue(),'40');
    await input(next).fill('42');
    const latest=await read();
    await input(page).fill('39');
    const warning=page.getByText(/El cuaderno cambió en otra pestaña/);
    await warning.waitFor();
    assert.equal(await read(),latest);
    assert.equal(await input(page).inputValue(),'39');
    await warning.evaluate(el=>el.scrollIntoView({block:'center',behavior:'instant'}));
    assert.ok(await warning.evaluate(el=>{
      const r=el.getBoundingClientRect();
      return el.contains(document.elementFromPoint(r.left+10,r.top+10));
    }));
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
    if([390,1366].includes(width)){
      if(process.env.SHOTS)await page.screenshot({path:process.env.SHOTS+'/case-conflict-'+width+'.png'});
      await page.addScriptTag({path:require.resolve('axe-core/axe.min.js')});
      assert.deepEqual(await page.evaluate(async()=> (await axe.run()).violations.map(v=>v.id)),[]);
    }
    for(const lab of ['lab1a','spl1a','opl1a']){
      const k='alertopolis-labs-v1:'+lab+'/guided/v1';
      await page.evaluate(name=>localStorage.setItem(name,'{bad'),k);
      await page.goto(base+'#/lab/'+lab);
      await page.getByText(/No se pudo abrir el cuaderno local/).waitFor();
      await press(page,'Nuevo intento');
      await press(page,'Empezar de nuevo');
      assert.equal(await page.evaluate(name=>localStorage.getItem(name),k),'{bad');
    }
    console.log(width,'ok');
  }finally{await ctx.close();}
}
(async()=>{
  const server=process.argv[2]?null:await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser=await chromium.launch({executablePath:process.env.CH});
  try{
    for(const width of [390,1366,320,360,768,1024,1920])
      await check(browser,process.argv[2]||server.resolvedUrls.local[0],width);
  }finally{await browser.close();server?.httpServer.close();}
})();
