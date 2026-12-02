const fs=await import('node:fs/promises');
const arg=JSON.parse(await fs.readFile('/tmp/poki2-capture-next.json','utf8'));
const options={taskSpaceId:4,page:'p1',arrowKeys:true,solidRgb:[217,91,43],floorY:540,platformScanTop:39,scanObjects:false,stopOnPrompt:false,every:12,
 outputDirectory:'/tmp/poki-springs-raw/',...arg};
await fs.writeFile('/tmp/poki16-lean-config.json',JSON.stringify(options));
const t=await taskSpace(options.taskSpaceId);
console.log({taskSpaceId:t.spaceId,tabs:(await t.tabs()).map(x=>({label:x.label,url:x.url,active:x.active}))});
const visiblePage=await t.page(options.page).evaluate(()=>{
 const advertisementVisible=[...document.querySelectorAll('body *')].some(e=>{
  if(![...e.childNodes].some(n=>n.nodeType===3&&/正播放广告|准备中|短暂休息后|加载中/.test(n.textContent)))return false;
  const r=e.getBoundingClientRect();
  if(!r.width||!r.height||r.bottom<=0||r.top>=innerHeight)return false;
  for(let q=e;q;q=q.parentElement){
   const s=getComputedStyle(q);
   if(s.display==='none'||s.visibility!=='visible'||Number(s.opacity)<0.01)return false;
  }
  return true;
 });
 const target=document.elementFromPoint(625,460);
 return {advertisementVisible,gameObscured:target?.tagName!=='IFRAME'};
});
if(visiblePage.advertisementVisible){
  const snapshot=await t.page(options.page).snapshot();
  if(snapshot.includes('"Skip Ad"'))
    await t.page(options.page).click('loc=css:span:text-is("Skip Ad")',
      {label:'skip playing advertisement'});
  await pWaiting();
  visiblePage.gameObscured=await t.page(options.page).evaluate(()=>document.elementFromPoint(625,460)?.tagName!=='IFRAME');
}
if(visiblePage.gameObscured)throw Error('Visible page overlay covers the game; dismiss it before sending gameplay input.');
await import(options.captureModule || '/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/poki-live/sixteenth-door-raw/lean-visible-capture.mjs');
async function pWaiting(){
  await t.page(options.page).waitForFunction(()=>![...document.querySelectorAll('body *')].some(e=>{
    if(![...e.childNodes].some(n=>n.nodeType===3&&/正播放广告|准备中|短暂休息后|加载中/.test(n.textContent)))return false;
    const r=e.getBoundingClientRect();
    if(!r.width||!r.height||r.bottom<=0||r.top>=innerHeight)return false;
    for(let q=e;q;q=q.parentElement){
      const s=getComputedStyle(q);
      if(s.display==='none'||s.visibility!=='visible'||Number(s.opacity)<0.01)return false;
    }return true;
  }),undefined,{timeout:45000});
}
