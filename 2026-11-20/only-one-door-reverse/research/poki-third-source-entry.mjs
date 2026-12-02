const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research';
const p=(await taskSpace(13)).page('p1'),frames=[];
await p.cdp('Page.bringToFront');
const collect=n=>{frames.push(n.frame);for(const c of n.childFrames||[])collect(c);};
collect((await p.cdp('Page.getFrameTree')).frameTree);
const frame=frames.find(f=>f.url.includes('.gdn.poki.com/')&&f.url.includes('/index.html'));
const {executionContextId}=await p.cdp('Page.createIsolatedWorld',{
  frameId:frame.id,worldName:'native-visible-controller'
});
const evaluate=async expression=>{
  const r=await p.cdp('Runtime.evaluate',{contextId:executionContextId,
    returnByValue:true,awaitPromise:true,expression});
  if(r.exceptionDetails)throw Error(JSON.stringify(r.exceptionDetails));
  return r.result.value;
};
const image=await evaluate(`(async()=>{
  for(let i=0;i<8;i++)await new Promise(requestAnimationFrame);
  const canvas=document.createElement('canvas');canvas.width=960;canvas.height=540;
  const ctx=canvas.getContext('2d',{willReadFrequently:true});
  ctx.drawImage(document.querySelector('canvas'),0,0,960,540);
  const pixels=ctx.getImageData(0,0,960,540).data;
  const at=(x,y)=>Array.from(pixels.slice((y*960+x)*4,(y*960+x)*4+3));
  const background=at(200,200),solid=at(10,200);
  const rows=[72,108,144,180,216,252,288,324,360,396,408,432].map(y=>{
    const ranges=[];let start=null;
    for(let x=0;x<=960;x++){
      const color=x<960?at(x,y):null;
      const yes=color&&color.every((v,i)=>v===solid[i]);
      if(yes&&start===null)start=x;
      if(!yes&&start!==null){ranges.push([start,x]);start=null;}
    }
    return {y,ranges};
  });
  return {png:canvas.toDataURL('image/png'),background,solid,rows};
})()`);
if(image.background.every((v,i)=>v===image.solid[i])){
  throw Error('Visible source canvas did not contain distinct background and terrain');
}
const out=root+'/poki-live/third-first';
await fs.mkdir(out,{recursive:true});
await fs.writeFile(out+'/source-entry.png',Buffer.from(image.png.split(',')[1],'base64'));
delete image.png;
await fs.writeFile(out+'/source-entry-pixels.json',JSON.stringify(image,null,2));
const gate=await fs.readFile(root+'/poki-source-input-gate.js','utf8');
await evaluate(gate);
console.log(image);
