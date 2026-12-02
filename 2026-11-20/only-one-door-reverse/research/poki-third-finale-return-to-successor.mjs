const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/';
const p=(await taskSpace(17)).page('p1');
await p.cdp('Page.bringToFront');
const frames=[],walk=n=>{frames.push(n.frame);for(const c of n.childFrames||[])walk(c)};
walk((await p.cdp('Page.getFrameTree')).frameTree);
const f=frames.find(f=>f.url.includes('.gdn.poki.com/')&&f.url.includes('/index.html'));
const {executionContextId}=await p.cdp('Page.createIsolatedWorld',{frameId:f.id,worldName:'native-visible-controller'});
const evaluate=async expression=>{
  const r=await p.cdp('Runtime.evaluate',{contextId:executionContextId,expression,returnByValue:true,awaitPromise:true});
  if(r.exceptionDetails)throw Error(JSON.stringify(r.exceptionDetails));return r.result.value;
};
await evaluate('window.__pokiSourceInputGate&&window.__pokiSourceInputGate.restore()');
for(const [x,y] of [[241,50],[577,216]]){
  await p.mouse.move(x,y,{label:'return to ordinary door map'});
  await p.mouse.down();
  await evaluate('(async()=>{for(let i=0;i<6;i++)await new Promise(requestAnimationFrame)})()');
  await p.mouse.up();
  await evaluate('(async()=>{for(let i=0;i<10;i++)await new Promise(requestAnimationFrame)})()');
}
await evaluate('(async()=>{for(let i=0;i<65;i++)await new Promise(requestAnimationFrame)})()');
await p.mouse.move(534,158,{label:'select next ordinary door'});
await p.mouse.down();
await evaluate('(async()=>{for(let i=0;i<6;i++)await new Promise(requestAnimationFrame)})()');
await p.mouse.up();
await evaluate(await fs.readFile(root+'poki-source-input-gate.js','utf8'));
for(const down of [true,false]){
  await evaluate('window.__pokiSourceInputGate.allow='+JSON.stringify({code:'Space',type:down?'keydown':'keyup'}));
  await p.cdp('Input.dispatchKeyEvent',{type:down?'keyDown':'keyUp',code:'Space',key:' ',windowsVirtualKeyCode:32,nativeVirtualKeyCode:32});
  await evaluate(`(async()=>{for(let i=0;i<${down?4:65};i++)await new Promise(requestAnimationFrame)})()`);
}
const png=await evaluate(`(async()=>{
  for(let i=0;i<3;i++)await new Promise(requestAnimationFrame);
  const c=document.createElement('canvas');c.width=960;c.height=540;
  c.getContext('2d').drawImage(document.querySelector('canvas'),0,0,960,540);
  return c.toDataURL('image/png');
})()`);
const path=root+'poki-live/third-finale/source-successor-restored-'+Date.now()+'.png';
await fs.writeFile(path,Buffer.from(png.split(',')[1],'base64'));
console.log(path);
