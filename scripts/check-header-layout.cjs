// Run with Playwright on NODE_PATH. All profiles are synthetic and disposable.
const {chromium}=require('playwright');
const assert=require('node:assert/strict');

async function run(browser,base,track,width){
  const page=await browser.newPage({viewport:{width,height:844}});
  page.setDefaultTimeout(15000);
  try{
    await page.addInitScript(track=>{
      localStorage.setItem('intelforge-v1',JSON.stringify({version:4,state:{track}}));
      const height=Object.getOwnPropertyDescriptor(HTMLElement.prototype,'offsetHeight');
      let delivered=false;
      window.earlyReads=0;
      Object.defineProperty(HTMLElement.prototype,'offsetHeight',{...height,get(){
        if(this.tagName==='HEADER'&&!delivered)window.earlyReads++;
        return height.get.call(this);
      }});
      const Native=window.ResizeObserver;
      window.ResizeObserver=class extends Native{
        constructor(callback){
          super((entries,observer)=>{
            if(entries.some(entry=>entry.target.tagName==='HEADER'))delivered=true;
            callback(entries,observer);
          });
        }
      };
    },track);
    const security=track==='secplus';
    await page.goto(base+(security?'#/security/assessment/form-A':'#/exam'));
    const control=security?page.getByText('Comenzar evaluación',{exact:true}):page.getByRole('button',{name:/Sprint/});
    await control.waitFor();
    await page.waitForFunction(()=>!!document.querySelector('header')?.style.position);
    assert.equal(await page.evaluate(()=>window.earlyReads),0,'Header height read before first observer delivery');
    async function check(){
      await page.evaluate(()=>new Promise(done=>requestAnimationFrame(()=>requestAnimationFrame(()=>done()))));
      const result=await page.evaluate(()=>{
        const h=document.querySelector('header');
        return [getComputedStyle(h).position,h.offsetHeight<=innerHeight/4?'sticky':'static',
          document.documentElement.scrollWidth];
      });
      assert.equal(result[0],result[1],track+' '+width);
      assert.equal(result[2],width);
    }
    await check();
    await page.setViewportSize({width,height:240});
    await check();
    const text=await page.addStyleTag({content:'html{font-size:200%!important}'});
    await check();
    await page.setViewportSize({width,height:844});
    await check();
    await text.evaluate(el=>el.remove());
    await check();
    await control.evaluate(el=>el.scrollIntoView({block:'center',behavior:'instant'}));
    assert.ok(await control.evaluate(el=>{
      const r=el.getBoundingClientRect();
      return el.contains(document.elementFromPoint(r.left+r.width/2,r.top+r.height/2));
    }),track+' '+width+' primary action obscured');
    if(process.env.SHOTS&&track==='opo'&&[390,1366].includes(width))
      await page.screenshot({path:process.env.SHOTS+'/header-exam-'+width+'.png',animations:'disabled'});
    await control.press('Enter');
    await page.locator(security?'fieldset':'main button[aria-pressed]').first().waitFor();
    console.log(track,width,'ok');
  }finally{await page.context().close();}
}
(async()=>{
  const server=process.argv[2]?null:await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser=await chromium.launch({executablePath:process.env.CH});
  try{
    for(const width of [390,1366,320,360,768,1024,1920])
      for(const track of ['opo','gcti','secplus'])await run(browser,process.argv[2]||server.resolvedUrls.local[0],track,width);
  }finally{await browser.close();server?.httpServer.close();}
})();
