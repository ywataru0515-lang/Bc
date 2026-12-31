(async()=>{
const pm=document.querySelector('.ProseMirror');
let el=pm,v=null;
function srch(o,dep){if(!o||typeof o!=='object'||dep>6)return null;if(o.state&&o.state.doc&&o.dispatch)return o;for(const k of Object.keys(o)){if(k==='_owner'||k==='return')continue;try{const r=srch(o[k],dep+1);if(r)return r}catch(e){}}return null}
while(el&&!v){const k=Object.keys(el).find(k=>k.startsWith('__react'));if(k){let f=el[k];for(let i=0;i<40&&f&&!v;i++){v=srch(f.memoizedProps,0)||srch(f.memoizedState,0);f=f.return}}el=el.parentElement}
window.__pmv=v;
const files=["01_roles.png", "02_irai.png", "03_photo.jpg", "04_timeline.png", "05_shime.png", "06_screen.jpg"];window.__imgs={};
for(const f of files){
 const before=new Set();v.state.doc.descendants(n=>{if(n.type.name==='image')before.add(n.attrs.src)});
 const b=await fetch('https://ywataru0515-lang.github.io/Bc/note-assets/20270101/'+f).then(r=>r.blob());const file=new File([b],f,{type:b.type});
 const dt=new DataTransfer();dt.items.add(file);
 pm.dispatchEvent(new ClipboardEvent('paste',{clipboardData:dt,bubbles:true,cancelable:true}));
 let got=null;for(let i=0;i<60&&!got;i++){await new Promise(r=>setTimeout(r,1000));v.state.doc.descendants(n=>{if(n.type.name==='image'&&!before.has(n.attrs.src)&&/st-note/.test(n.attrs.src||''))got=n.toJSON()})}
 window.__imgs[f]=got;
}
return Object.fromEntries(Object.entries(window.__imgs).map(([k,x])=>[k,x&&x.attrs.src]));
})()