const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/';
const session=JSON.parse(await fs.readFile('/tmp/poki-browser-session.json','utf8'));
const p=(await taskSpace(session.taskSpaceId)).page(session.source);
await p.cdp('Page.bringToFront');
const frames=[],walk=n=>{frames.push(n.frame);for(const c of n.childFrames||[])walk(c);};
walk((await p.cdp('Page.getFrameTree')).frameTree);
const f=frames.find(f=>f.url.includes('.gdn.poki.com/')&&f.url.includes('/index.html'));
const {executionContextId}=await p.cdp('Page.createIsolatedWorld',{frameId:f.id,worldName:'native-visible-controller'});
const evaluate=async expression=>{
  const r=await p.cdp('Runtime.evaluate',{contextId:executionContextId,expression,awaitPromise:true,returnByValue:true});
  if(r.exceptionDetails)throw Error(JSON.stringify(r.exceptionDetails));return r.result.value;
};
await evaluate(`window.__stairAudit=[];window.__stairListener=e=>__stairAudit.push({type:e.type,code:e.code,trusted:e.isTrusted});window.addEventListener('keydown',__stairListener,true);window.addEventListener('keyup',__stairListener,true);`);
const held=new Set(),keyCodes={ArrowRight:39,ArrowLeft:37,Space:32};
const send=async(key,down)=>{
  if(held.has(key)===down)return;
  await evaluate('window.__pokiSourceInputGate.allow='+JSON.stringify({code:key,type:down?'keydown':'keyup'}));
  await p.cdp('Input.dispatchKeyEvent',{type:down?'keyDown':'keyUp',key:key==='Space'?' ':key,code:key,
    windowsVirtualKeyCode:keyCodes[key],nativeVirtualKeyCode:keyCodes[key]});
  if(down)held.add(key);else held.delete(key);
};
const read=async label=>{
  for(let i=0;i<8;i++){
    const row=await evaluate(`(async()=>{await new Promise(requestAnimationFrame);return __probe.read(${JSON.stringify(label)})})()`);
    if(!row.invalidFrame)return row;
  }
  throw Error('Canvas did not provide a valid rendered frame');
};
let outcome='timeout';
const rows=[];let entry=await read('pulse-entry');
if(!entry.actor||entry.actor.w>30||entry.actor.y<390||entry.worldX<860||entry.worldX>905)
  throw Error('Stair pulses must start at the observed lower run-up');
try{
  if(entry.worldX>894){
    await send('ArrowLeft',true);
    await read('run-up-left-nudge');
    await send('ArrowLeft',false);
    await evaluate(`(async()=>{for(let j=0;j<10;j++)await new Promise(requestAnimationFrame)})()`);
    entry=await read('corrected-pulse-entry');
  }
  await send('ArrowRight',true);
  if(entry.worldX<885){
    for(let i=0;i<30;i++){
      const q=await read('run-up-correction');
      if(q.worldX>=889)break;
      if(q.actor?.w>40)throw Error('Run-up correction failed');
    }
  }
  for(let i=0;i<110;i++){
    await send('Space',true);
    const a=await read(i%8===0?'pulse-down-'+i:null);rows.push(a);
    await send('Space',false);
    const b=await read(i%8===0?'pulse-up-'+i:null);rows.push(b);
    if([a,b].some(r=>r.actor?.w>40&&!r.invalidFrame)){outcome='dead';break;}
    if(b.worldX>=1330){outcome='top';break;}
  }
}finally{
  for(const key of [...held])await send(key,false);
}
if(outcome==='top')await evaluate(`(async()=>{for(let i=0;i<24;i++)await new Promise(requestAnimationFrame)})()`);
const final=await read('pulse-final');
if(outcome==='top'&&(!final.actor||final.actor.w>24||final.actor.h<23||final.actor.y<293||final.actor.y>297))
  outcome='failed-after-stop';
const result=await evaluate(`(()=>{window.removeEventListener('keydown',__stairListener,true);window.removeEventListener('keyup',__stairListener,true);return {audit:__stairAudit,images:__probe.images}})()`);
Object.assign(result,{entry,rows,final,outcome,method:'Trusted native Right and repeated Space; visible canvas pixels only.'});
const tag='poki3-finale-stairs-space-pulses-'+Date.now(),dir=root+'poki-live/third-finale/';
for(const [i,image]of result.images.entries()){
  image.file=tag+'-'+i+'-'+image.label+'.png';
  await fs.writeFile(dir+image.file,Buffer.from(image.png.split(',')[1],'base64'));delete image.png;
}
await fs.writeFile(dir+tag+'.json',JSON.stringify(result,null,2));
console.log({outcome,entry,final,nativeKeys:result.audit.length,
  trustedKeys:result.audit.filter(e=>e.trusted).length});
console.log(await p.screenshot({path:dir+tag+'-postcondition.png'}));
return result;
