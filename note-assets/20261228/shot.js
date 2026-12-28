const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:670},deviceScaleFactor:1.5});
for(const n of ['01_melt','02_table','03_cols','04_cut','06_card']){await p.goto('file://'+process.cwd()+'/src/'+n+'.html');await p.waitForTimeout(400);await p.screenshot({path:n+'.png',fullPage:true});}
await b.close();})();
