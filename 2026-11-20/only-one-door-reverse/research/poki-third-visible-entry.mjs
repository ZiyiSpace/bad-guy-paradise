// Capture only the displayed source canvas and its visible terrain pixels.
const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research';
const options=JSON.parse(await fs.readFile('/tmp/poki-third-entry.json','utf8'));
const p=(await taskSpace(13)).page('p1'),frames=[];
await p.cdp('Page.bringToFront');
const collect=n=>{frames.push(n.frame);for(const c of n.childFrames||[])collect(c);};
collect((await p.cdp('Page.getFrameTree')).frameTree);
const frame=frames.find(f=>f.url.includes('.gdn.poki.com/')&&f.url.includes('/index.html'));
if(!frame)throw Error('Visible game frame missing');
const {executionContextId}=await p.cdp('Page.createIsolatedWorld',{
  frameId:frame.id,worldName:'native-visible-controller'
});
const result=await p.cdp('Runtime.evaluate',{contextId:executionContextId,
  returnByValue:true,awaitPromise:true,expression:`(async()=>{
    for(let i=0;i<${options.frames||60};i++)await new Promise(requestAnimationFrame);
    const c=document.createElement('canvas');c.width=960;c.height=540;
    const ctx=c.getContext('2d',{willReadFrequently:true});
    ctx.drawImage(document.querySelector('canvas'),0,0,960,540);
    const pixels=ctx.getImageData(0,0,960,540).data;
    const at=(x,y)=>Array.from(pixels.slice((y*960+x)*4,(y*960+x)*4+3));
    const solid=${JSON.stringify(options.solidRgb || [171,125,80])},
      background=at(300,300);
    const rows=${JSON.stringify(options.rows || [18,36,72,96,108,120,144,162,180,198,216,234,252,264,288,306,312,324,360,384,396,408,432,468,504])}.map(y=>{
      let start=null;const ranges=[];
      for(let x=0;x<=960;x++){
        const color=x<960?at(x,y):null,yes=color&&color.every((v,i)=>v===solid[i]);
        if(yes&&start===null)start=x;
        if(!yes&&start!==null){ranges.push([start,x]);start=null;}
      }
      return {y,ranges};
    });
    return {png:c.toDataURL('image/png'),solid,background,rows};
  })()`});
if(result.exceptionDetails)throw Error(JSON.stringify(result.exceptionDetails));
const image=result.result.value,out=root+'/poki-live/'+options.directory;
await fs.mkdir(out,{recursive:true});
await fs.writeFile(out+'/'+options.tag+'.png',Buffer.from(image.png.split(',')[1],'base64'));
delete image.png;
await fs.writeFile(out+'/'+options.tag+'-pixels.json',JSON.stringify(image,null,2));
console.log({path:out+'/'+options.tag+'.png',...image});
