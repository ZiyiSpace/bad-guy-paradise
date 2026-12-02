const fs=await import('node:fs/promises'),p=(await taskSpace(13)).page('p1'),frames=[];
const collect=n=>{frames.push(n.frame);for(const c of n.childFrames||[])collect(c);};
collect((await p.cdp('Page.getFrameTree')).frameTree);
const f=frames.find(f=>f.url.includes('.gdn.poki.com/')&&f.url.includes('/index.html'));
const {executionContextId}=await p.cdp('Page.createIsolatedWorld',{
  frameId:f.id,worldName:'native-visible-controller'
});
await p.cdp('Page.bringToFront');
await p.cdp('Runtime.evaluate',{contextId:executionContextId,
  expression:'window.__pokiSourceInputGate?.restore()'});
await p.mouse.move(230,50,{label:'move onto source pause'});
await p.mouse.click(230,50,{label:'pause visible source game'});
await p.cdp('Runtime.evaluate',{contextId:executionContextId,awaitPromise:true,
  expression:'(async()=>{for(let i=0;i<8;i++)await new Promise(requestAnimationFrame)})()'});
await p.cdp('Runtime.evaluate',{contextId:executionContextId,
  expression:await fs.readFile('/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/poki-source-input-gate.js','utf8')});
console.log(await p.screenshot({path:'/tmp/poki13-source-paused-current.png'}));
