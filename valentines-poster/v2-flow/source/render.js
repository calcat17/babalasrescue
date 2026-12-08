const { chromium } = require('playwright');
(async()=>{ const b=await chromium.launch(); const p=await b.newPage({viewport:{width:2400,height:3200},deviceScaleFactor:Number(process.argv[3]||1)});
 await p.goto('file://'+process.cwd()+'/poster.html'); await p.waitForFunction(()=>document.body.dataset.ready==='1'); await p.waitForTimeout(500);
 await p.screenshot({path:process.argv[2],clip:{x:0,y:0,width:2400,height:3200}}); await b.close(); })();
