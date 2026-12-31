import json
d=json.load(open('blocks.json'))
base='https://ywataru0515-lang.github.io/Bc/note-assets/20270101/'
js1='''(async()=>{
const pm=document.querySelector('.ProseMirror');
let el=pm,v=null;
function srch(o,dep){if(!o||typeof o!=='object'||dep>6)return null;if(o.state&&o.state.doc&&o.dispatch)return o;for(const k of Object.keys(o)){if(k==='_owner'||k==='return')continue;try{const r=srch(o[k],dep+1);if(r)return r}catch(e){}}return null}
while(el&&!v){const k=Object.keys(el).find(k=>k.startsWith('__react'));if(k){let f=el[k];for(let i=0;i<40&&f&&!v;i++){v=srch(f.memoizedProps,0)||srch(f.memoizedState,0);f=f.return}}el=el.parentElement}
window.__pmv=v;
const files=%s;window.__imgs={};
for(const f of files){
 const before=new Set();v.state.doc.descendants(n=>{if(n.type.name==='image')before.add(n.attrs.src)});
 const b=await fetch('%s'+f).then(r=>r.blob());const file=new File([b],f,{type:b.type});
 const dt=new DataTransfer();dt.items.add(file);
 pm.dispatchEvent(new ClipboardEvent('paste',{clipboardData:dt,bubbles:true,cancelable:true}));
 let got=null;for(let i=0;i<60&&!got;i++){await new Promise(r=>setTimeout(r,1000));v.state.doc.descendants(n=>{if(n.type.name==='image'&&!before.has(n.attrs.src)&&/st-note/.test(n.attrs.src||''))got=n.toJSON()})}
 window.__imgs[f]=got;
}
return Object.fromEntries(Object.entries(window.__imgs).map(([k,x])=>[k,x&&x.attrs.src]));
})()'''%(json.dumps([b['f'] for b in d['b'] if b['t']=='img']),base)
open('inject1.js','w').write(js1)
js2='''(()=>{
const v=window.__pmv,S=v.state.schema,B=%s;
const id=()=>crypto.randomUUID();
const inl=c=>c.map(x=>{const m=[];if(x[1]==='b')m.push({type:'strong'});if(x[1]==='a')m.push({type:'link',attrs:{href:x[2],target:'_blank',rel:'noopener'}});return m.length?{type:'text',text:x[0],marks:m}:{type:'text',text:x[0]}});
const P=c=>({type:'paragraph',attrs:{id:id()},content:c&&c.length?inl(c):undefined});
const out=[];
for(const b of B){
 if(b.t==='p')out.push(P(b.c));
 else if(b.t==='e')out.push({type:'paragraph',attrs:{id:id()}});
 else if(b.t==='h2')out.push({type:'heading',attrs:{level:2,id:id()},content:inl(b.c)});
 else if(b.t==='h3')out.push({type:'heading',attrs:{level:3,id:id()},content:inl(b.c)});
 else if(b.t==='ul')out.push({type:'bulletList',attrs:{id:id()},content:b.i.map(i=>({type:'listItem',attrs:{id:id()},content:[P(i)]}))});
 else if(b.t==='img'){const j=JSON.parse(JSON.stringify(window.__imgs[b.f]));j.attrs.id=id();j.content=b.cap?[{type:'text',text:b.cap}]:undefined;out.push(j)}
}
const clean=o=>{if(Array.isArray(o))return o.map(clean);if(o&&typeof o==='object'){const r={};for(const k in o){if(o[k]===undefined)continue;r[k]=clean(o[k])}if(r.attrs){const nt=S.nodes[r.type]||S.marks[r.type];if(nt){const spec=nt.spec.attrs||{};for(const k in r.attrs)if(!(k in spec))delete r.attrs[k]}}return r}return o};
const nodes=clean(out).map(j=>S.nodeFromJSON(j));
const tr=v.state.tr.replaceWith(0,v.state.doc.content.size,nodes);v.dispatch(tr);v.state.doc.check();
let im=0;v.state.doc.descendants(n=>{if(n.type.name==='image')im++});
return {blocks:v.state.doc.childCount,images:im,links:[...document.querySelectorAll('.ProseMirror a')].map(a=>a.href)};
})()'''%json.dumps(d['b'],ensure_ascii=False)
open('inject2.js','w').write(js2)
print(len(js1),len(js2))
