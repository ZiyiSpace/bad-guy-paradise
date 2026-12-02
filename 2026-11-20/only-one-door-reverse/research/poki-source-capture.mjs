const fs=await import('node:fs/promises');
const p=(await taskSpace(17)).page('p1');
await p.cdp('Page.bringToFront');
const frames=[],walk=n=>{frames.push(n.frame);for(const c of n.childFrames||[])walk(c)};
walk((await p.cdp('Page.getFrameTree')).frameTree);
const f=frames.find(f=>f.url.includes('.gdn.poki.com/')&&f.url.includes('/index.html'));
if(!f)throw Error('Source iframe missing');
const {executionContextId}=await p.cdp('Page.createIsolatedWorld',{frameId:f.id,worldName:'native-visible-controller'});
const r=await p.cdp('Runtime.evaluate',{contextId:executionContextId,awaitPromise:true,returnByValue:true,
  expression:`(async()=>{
    for(let i=0;i<10;i++)await new Promise(requestAnimationFrame);
    const c=document.createElement('canvas');c.width=960;c.height=540;
    c.getContext('2d').drawImage(document.querySelector('canvas'),0,0,960,540);
    return c.toDataURL('image/png');
  })()`});
if(r.exceptionDetails)throw Error(JSON.stringify(r.exceptionDetails));
const path='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/poki-live/third-ninth/source-current-'+Date.now()+'.png';
await fs.writeFile(path,Buffer.from(r.result.value.split(',')[1],'base64'));
console.log(path);
