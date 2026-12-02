const fs=await import('node:fs/promises');
const spaces=await listTaskSpaces(), entry=spaces.find(s=>s.id===4);
if(!entry||entry.ownership!=='agent')throw Error('Current task space not under agent control: '+JSON.stringify(entry));
const task=await taskSpace(4),p=task.page('p1');
console.log({space:task.spaceId,tabs:(await task.tabs()).map(t=>({label:t.label,url:t.url,active:t.active}))});
await p.cdp('Page.bringToFront');
const frames=[],collect=n=>{frames.push(n.frame);for(const c of n.childFrames||[])collect(c);};
collect((await p.cdp('Page.getFrameTree')).frameTree);
const f=frames.find(f=>f.url.includes('.gdn.poki.com/')&&f.url.includes('/index.html'));
if(!f)throw Error('Visible game frame unavailable');
const {executionContextId}=await p.cdp('Page.createIsolatedWorld',{frameId:f.id,worldName:'visible-only-current'});
const r=await p.cdp('Runtime.evaluate',{contextId:executionContextId,awaitPromise:true,returnByValue:true,expression:`(async()=>{
 await new Promise(resolve=>requestAnimationFrame(resolve));
 const c=document.querySelector('canvas'),r=c.getBoundingClientRect();
 return {width:c.width,height:c.height,rect:{x:r.x,y:r.y,w:r.width,h:r.height},png:c.toDataURL('image/png')};})()`});
if(r.exceptionDetails)throw Error(JSON.stringify(r.exceptionDetails));
const v=r.result.value;
await fs.writeFile('/tmp/poki-eighth-current.png',Buffer.from(v.png.split(',')[1],'base64'));
delete v.png;console.log(v);
