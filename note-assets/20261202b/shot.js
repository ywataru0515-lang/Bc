const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:670},deviceScaleFactor:1.5});
for(const n of ['02_data','03_flow','04_shop','05_words','06_last10']){await p.goto('file://'+process.cwd()+'/src/'+n+'.html');await p.waitForTimeout(300);await p.screenshot({path:n+'.png',fullPage:true});}
await b.close();})();
