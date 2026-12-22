const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:670},deviceScaleFactor:1.5});
for(const n of ['01_pouch','02_paper','03_yokyo','06_phone','07_night','08_sheet']){await p.goto('file://'+process.cwd()+'/src/'+n+'.html');await p.waitForTimeout(400);await p.screenshot({path:n+'.png',fullPage:true});}
await b.close();})();
