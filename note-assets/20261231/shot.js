const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:670},deviceScaleFactor:1.5});
for(const n of ['01_numbers','02_check12','04_level','06_words']){await p.goto('file://'+process.cwd()+'/src/'+n+'.html');await p.waitForTimeout(400);await p.screenshot({path:n+'.png',fullPage:true});}
await b.close();})();
