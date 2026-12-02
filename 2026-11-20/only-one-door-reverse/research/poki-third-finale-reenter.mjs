const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/';
const p=(await taskSpace(17)).page('p1');
await p.cdp('Page.bringToFront');
await p.mouse.move(454,171,{label:'select measured horn door'});
await p.mouse.down();
await p.evaluate(async()=>{for(let i=0;i<6;i++)await new Promise(requestAnimationFrame)});
await p.mouse.up();
const frames=[];
const walk=n=>{frames.push(n.frame);for(const c of n.childFrames||[])walk(c)};
walk((await p.cdp('Page.getFrameTree')).frameTree);
const f=frames.find(f=>f.url.includes('.gdn.poki.com/')&&f.url.includes('/index.html'));
const {executionContextId}=await p.cdp('Page.createIsolatedWorld',{frameId:f.id,worldName:'native-visible-controller'});
const evaluate=async expression=>{
  const r=await p.cdp('Runtime.evaluate',{contextId:executionContextId,expression,returnByValue:true,awaitPromise:true});
  if(r.exceptionDetails)throw Error(JSON.stringify(r.exceptionDetails));return r.result.value;
};
await evaluate(await fs.readFile(root+'poki-source-input-gate.js','utf8'));
for(const down of [true,false]){
  await evaluate('window.__pokiSourceInputGate.allow='+JSON.stringify({code:'Space',type:down?'keydown':'keyup'}));
  await p.cdp('Input.dispatchKeyEvent',{type:down?'keyDown':'keyUp',code:'Space',key:' ',windowsVirtualKeyCode:32,nativeVirtualKeyCode:32});
  await evaluate(`(async()=>{for(let i=0;i<${down?4:65};i++)await new Promise(requestAnimationFrame)})()`);
}
console.log(await p.screenshot({path:'/tmp/poki-finale-reentered.png'}));
