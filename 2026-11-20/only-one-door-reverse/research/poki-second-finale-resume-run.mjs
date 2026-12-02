const fs=await import('node:fs/promises'),p=(await taskSpace(13)).page('p1'),frames=[];
const collect=n=>{frames.push(n.frame);for(const c of n.childFrames||[])collect(c);};
collect((await p.cdp('Page.getFrameTree')).frameTree);
const f=frames.find(f=>f.url.includes('.gdn.poki.com/')&&f.url.includes('/index.html'));
const {executionContextId}=await p.cdp('Page.createIsolatedWorld',{
  frameId:f.id,worldName:'native-visible-controller'
});
await p.cdp('Runtime.evaluate',{contextId:executionContextId,
  expression:'window.__pokiSourceInputGate?.restore()'});
await p.mouse.move(672,216,{label:'move onto source resume'});
await p.mouse.click(672,216,{label:'resume paused source game'});
await p.cdp('Runtime.evaluate',{contextId:executionContextId,awaitPromise:true,
  expression:'(async()=>{for(let i=0;i<8;i++)await new Promise(requestAnimationFrame)})()'});
await p.cdp('Runtime.evaluate',{contextId:executionContextId,
  expression:await fs.readFile('/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/poki-source-input-gate.js','utf8')});
await new (Object.getPrototypeOf(async function(){}).constructor)('taskSpace',
  await fs.readFile('/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/poki-thirteenth-capture.mjs','utf8'))(taskSpace);
