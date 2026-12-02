const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/';
const session=JSON.parse(await fs.readFile('/tmp/poki-browser-session.json','utf8'));
const p=(await taskSpace(session.taskSpaceId)).page(session.source);
await p.cdp('Page.bringToFront');
const frames=[],walk=n=>{frames.push(n.frame);for(const c of n.childFrames||[])walk(c)};
walk((await p.cdp('Page.getFrameTree')).frameTree);
const f=frames.find(f=>f.url.includes('.gdn.poki.com/')&&f.url.includes('/index.html'));
if(!f)throw Error('Source iframe missing');
const {executionContextId}=await p.cdp('Page.createIsolatedWorld',{frameId:f.id,worldName:'native-visible-controller'});
const evaluate=async expression=>{
  const r=await p.cdp('Runtime.evaluate',{contextId:executionContextId,expression,awaitPromise:true,returnByValue:true});
  if(r.exceptionDetails)throw Error(JSON.stringify(r.exceptionDetails));return r.result.value;
};
await evaluate('window.__pokiSourceInputGate?.restore()');
const hold=async(x,y,label)=>{
  await p.mouse.move(x,y,{label});await p.mouse.down();
  await evaluate('(async()=>{for(let i=0;i<6;i++)await new Promise(requestAnimationFrame)})()');
  await p.mouse.up();
};
await hold(672,216,'resume completed source transition');
await evaluate('(async()=>{for(let i=0;i<65;i++)await new Promise(requestAnimationFrame)})()');
await hold(241,50,'pause newly entered source stage');
const png=await evaluate(`(async()=>{
  for(let i=0;i<10;i++)await new Promise(requestAnimationFrame);
  const c=document.createElement('canvas');c.width=960;c.height=540;
  c.getContext('2d').drawImage(document.querySelector('canvas'),0,0,960,540);
  return c.toDataURL('image/png');
})()`);
const path=root+'poki-live/third-ninth/source-paused-current-'+Date.now()+'.png';
await fs.writeFile(path,Buffer.from(png.split(',')[1],'base64'));
await evaluate(await fs.readFile(root+'poki-source-input-gate.js','utf8'));
console.log(path);
