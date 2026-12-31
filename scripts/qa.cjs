/* Optional visual/flow QA, using locally installed Playwright and Chromium. */
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const http = require('http');
const assert = require('node:assert/strict');
const root=path.resolve(__dirname,'..');
const mime={'.html':'text/html; charset=utf-8','.css':'text/css','.js':'text/javascript','.svg':'image/svg+xml','.webp':'image/webp','.woff':'font/woff'};
const server=http.createServer((req,res)=>{
 let file=path.resolve(root, '.'+decodeURIComponent(new URL(req.url,'http://localhost').pathname));
 if(!file.startsWith(root + path.sep)&&file!==root){res.writeHead(403).end();return}
 if(file===root||fs.existsSync(file)&&fs.statSync(file).isDirectory())file=path.join(file,'index.html');
 if(!fs.existsSync(file)){res.writeHead(404).end('Not found');return}
 res.setHeader('Content-Type',mime[path.extname(file)]||'application/octet-stream');fs.createReadStream(file).pipe(res);
});
(async()=>{
 await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
 const base='http://127.0.0.1:'+server.address().port+'/';
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const errors=[],responses=[];
 try {
  const routes=['index.html','training.html','coaches.html','facilities.html','membership.html','gallery.html','about.html','trial.html'];
  const create=async(viewport)=>{
   const page=await browser.newPage({viewport,reducedMotion:'reduce'});
   page.on('pageerror',e=>errors.push(e.message));
   page.on('console',msg=>{if(msg.type()==='error')errors.push(msg.text())});
   page.on('response',r=>{if(r.status()>=400)responses.push(r.status()+' '+r.url())});
   return page;
  };
  for(const viewport of [{width:1440,height:900},{width:390,height:844},{width:360,height:780},{width:768,height:1024}]){
   const page=await create(viewport);
   for(const route of routes){
    await page.goto(base+route,{waitUntil:'networkidle'});
    assert.equal(await page.locator('h1').count(),1,route+' H1');
    assert.equal(await page.locator('main').count(),1);
    assert.equal(await page.locator('h1').isVisible(),true);
    await page.evaluate(async()=>{await document.fonts.ready;for(const img of document.images){img.loading='eager'}});
    await page.waitForFunction(()=>Array.from(document.images).every(i=>i.complete));
    const layout=await page.evaluate(()=>({width:document.documentElement.scrollWidth,inner:window.innerWidth,imgs:Array.from(document.images).filter(i=>!i.naturalWidth).map(i=>i.src),anchors:Array.from(document.querySelectorAll('a[href]')).filter(a=>a.getAttribute('href')?.startsWith('#') && !document.querySelector(a.getAttribute('href'))).map(a=>a.href)}));
    assert.ok(layout.width<=layout.inner+1,route+' overflows '+viewport.width+' by '+(layout.width-layout.inner));
    assert.deepEqual(layout.imgs,[],route+' images');
    assert.deepEqual(layout.anchors,[],route+' anchors');
    console.log('PASS route',viewport.width,route);
    if(process.env.QA_SCREENSHOT_DIR && ['index.html','membership.html','training.html','trial.html'].includes(route) && [1440,390].includes(viewport.width)) await page.screenshot({path:path.join(process.env.QA_SCREENSHOT_DIR,viewport.width+'-'+route.replace('.html','.png')),fullPage:route!=='index.html'});
   }
   if(viewport.width===1440||viewport.width===390){
    await page.goto(base+'training.html',{waitUntil:'networkidle'});
    await page.locator('[data-program-filter=Mobility]').click();
    assert.equal(await page.locator('[data-cat]:visible').count(),1);
    await page.locator('[data-program-filter=All]').click();
    assert.equal(await page.locator('[data-cat]:visible').count(),4);
    await page.locator('[data-day=Sunday]').click();
    await page.locator('#schedule-category').selectOption('Strength');
    assert.equal(await page.locator('.schedule-empty').isVisible(),true);
    await page.locator('#schedule-category').selectOption('Conditioning');
    assert.equal(await page.locator('.schedule-row').count(),1);
    await page.locator('.schedule-row a').click();
    assert.equal(await page.locator('#trial-program').inputValue(),'Conditioning');
    assert.equal(await page.locator('#trial-day').inputValue(),'Sunday');
    assert.equal(await page.locator('#trial-time').inputValue(),'Morning (6–10 AM)');
    await page.locator('#trial-form button[type=submit]').click();
    assert.equal(await page.locator('#trial-summary').isVisible(),false);
    await page.locator('#trial-name').fill('Sample Alex');
    await page.locator('#trial-experience').selectOption('New to training');
    await page.locator('#trial-plan').selectOption('All Access');
    await page.locator('#demo-agree').check();
    const before=page.url(),net=[];
    const monitor=req=>net.push(req.url());
    page.on('request',monitor);
    await page.locator('#trial-form button[type=submit]').click();
    await page.waitForTimeout(200);
    assert.equal(page.url(),before);
    assert.equal(net.length,0,'Form generated network requests');
    assert.equal(await page.locator('#trial-summary').isVisible(),true);
    assert.match(await page.locator('#summary-title').textContent(),/Sample Alex/);
    await page.locator('#edit-trial').click();
    assert.equal(await page.locator('#trial-form').isVisible(),true);
    assert.equal(await page.locator('#trial-name').inputValue(),'Sample Alex');
    page.off('request',monitor);
    await page.goto(base+'membership.html',{waitUntil:'networkidle'});
    const rates=page.locator('[data-monthly]');
    assert.deepEqual(await rates.allTextContents(),['1,499','2,499','4,999']);
    await page.locator('[data-billing=annual]').click();
    assert.deepEqual(await rates.allTextContents(),['1,199','1,999','3,999']);
    await page.locator('[data-billing=monthly]').click();
    assert.deepEqual(await rates.allTextContents(),['1,499','2,499','4,999']);
    await page.locator('details summary').first().click();
    assert.equal(await page.locator('details').first().getAttribute('open'),'');
    await page.locator('.plan-card.recommended a').click();
    assert.equal(await page.locator('#trial-plan').inputValue(),'All Access');
    await page.goto(base+'gallery.html',{waitUntil:'networkidle'});
    await page.locator('[data-gallery-filter=People]').click();
    assert.equal(await page.locator('.gallery-item:visible').count(),2);
    await page.locator('.gallery-item:visible').first().click();
    assert.equal(await page.locator('#lightbox').isVisible(),true);
    const title=await page.locator('#lightbox-title').textContent();
    await page.keyboard.press('ArrowRight');
    assert.notEqual(await page.locator('#lightbox-title').textContent(),title);
    await page.keyboard.press('Escape');
    assert.equal(await page.locator('#lightbox').isVisible(),false);
    if(viewport.width===390){
      await page.locator('.menu-toggle').click();
      assert.equal(await page.locator('#primary-nav').isVisible(),true);
      await page.keyboard.press('Escape');
      assert.equal(await page.locator('#primary-nav').isVisible(),false);
      await page.locator('.menu-toggle').click();
      await page.locator('#primary-nav a[href="facilities.html"]').click();
      assert.ok(page.url().endsWith('facilities.html'));
    }
    console.log('PASS all interactions',viewport.width);
   }
   await page.close();
  }
  assert.deepEqual(errors,[],'Browser errors');
  assert.deepEqual(responses,[],'Failed HTTP resources');
  const nojs=await browser.newPage({javaScriptEnabled:false,viewport:{width:390,height:844}});
  await nojs.goto(base+'trial.html');
  assert.equal(await nojs.locator('#trial-form button[type=submit]').isDisabled(),true);
  assert.equal(await nojs.locator('#trial-name').isDisabled(),true);
  await nojs.close();
  console.log('PASS no-JS form is disabled, no console errors or failed HTTP resources');
 }finally{await browser.close();server.close()}
})().catch(e=>{console.error(e);server.close();process.exitCode=1});
