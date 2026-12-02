const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research';
const session=JSON.parse(await fs.readFile('/tmp/poki-browser-session.json','utf8'));
const p=(await taskSpace(session.taskSpaceId)).page(session.source);
await p.cdp('Page.bringToFront');
const frames=[];
const walk=n=>{frames.push(n.frame);for(const child of n.childFrames||[])walk(child);};
walk((await p.cdp('Page.getFrameTree')).frameTree);
const frame=frames.find(f=>f.url.includes('.gdn.poki.com/')&&f.url.includes('/index.html'));
if(!frame)throw Error('Source iframe missing');
const world=await p.cdp('Page.createIsolatedWorld',{frameId:frame.id,worldName:'native-visible-controller'});
const r=await p.cdp('Runtime.evaluate',{contextId:world.executionContextId,returnByValue:true,awaitPromise:true,
  expression:`(async()=>{
    for(let i=0;i<3;i++)await new Promise(requestAnimationFrame);
    const source=document.querySelector('canvas'),c=document.createElement('canvas');
    c.width=960;c.height=540;
    const ctx=c.getContext('2d',{willReadFrequently:true});
    ctx.drawImage(source,0,0,960,540);
    const d=ctx.getImageData(0,0,960,540).data,counts={};
    for(let i=0;i<d.length;i+=4){
      const key=[d[i],d[i+1],d[i+2]].join(',');counts[key]=(counts[key]||0)+1;
    }
    return {png:c.toDataURL('image/png'),colors:Object.entries(counts).sort((a,b)=>b[1]-a[1]).slice(0,8)};
  })()`});
if(r.exceptionDetails)throw Error(JSON.stringify(r.exceptionDetails));
const dir=root+'/poki-live/third-finale';
await fs.mkdir(dir,{recursive:true});
await fs.writeFile(dir+'/source-entry.png',Buffer.from(r.result.value.png.split(',')[1],'base64'));
console.log({file:dir+'/source-entry.png',colors:r.result.value.colors});
