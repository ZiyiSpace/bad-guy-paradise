const fs=await import('node:fs/promises');
const session=JSON.parse(await fs.readFile('/tmp/poki-browser-session.json','utf8'));
const p=(await taskSpace(session.taskSpaceId)).page(session.source);
await p.cdp('Page.bringToFront');
const frames=[];const walk=n=>{frames.push(n.frame);for(const c of n.childFrames||[])walk(c);};
walk((await p.cdp('Page.getFrameTree')).frameTree);
const frame=frames.find(f=>f.url.includes('.gdn.poki.com/')&&f.url.includes('/index.html'));
if(!frame)throw Error('Source iframe missing');
const w=await p.cdp('Page.createIsolatedWorld',{frameId:frame.id,worldName:'native-visible-controller'});
await p.cdp('Runtime.evaluate',{contextId:w.executionContextId,
  expression:'window.__pokiSourceInputGate?.restore()'});
await p.mouse.click(291,48,{label:'restart the current source stage'});
await p.evaluate(async()=>{for(let i=0;i<60;i++)await new Promise(requestAnimationFrame);});
console.log(await p.screenshot({path:'/tmp/poki-visible-source-reset.png'}));
