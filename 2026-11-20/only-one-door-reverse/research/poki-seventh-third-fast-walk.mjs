const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/poki-live/third-seventh-door/';
const tag='poki3-seventh-door-third-native-r6-D';
const p=(await taskSpace(13)).page('p1');
await p.cdp('Page.bringToFront');
const frames=[];const collect=n=>{frames.push(n.frame);for(const c of n.childFrames||[])collect(c);};
collect((await p.cdp('Page.getFrameTree')).frameTree);
const frame=frames.find(f=>f.url.includes('.gdn.poki.com/')&&f.url.includes('/index.html'));
if(!frame)throw Error('Source iframe missing');
const {executionContextId}=await p.cdp('Page.createIsolatedWorld',{frameId:frame.id,worldName:'native-visible-controller'});
const evaluate=async expression=>{
  const r=await p.cdp('Runtime.evaluate',{contextId:executionContextId,expression,awaitPromise:true,returnByValue:true});
  if(r.exceptionDetails)throw Error(JSON.stringify(r.exceptionDetails));return r.result.value;
};
await evaluate(await fs.readFile('/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/poki-source-input-gate.js','utf8'));
await evaluate(`(async()=>{
  document.querySelector('canvas').focus();
  for(const code of ['ArrowLeft','ArrowRight','ArrowUp'])
    window.dispatchEvent(new KeyboardEvent('keyup',{code,key:code,bubbles:true}));
  window.dispatchEvent(new KeyboardEvent('keydown',{code:'KeyR',key:'r',keyCode:82,which:82,bubbles:true}));
  for(let i=0;i<2;i++)await new Promise(requestAnimationFrame);
  window.dispatchEvent(new KeyboardEvent('keyup',{code:'KeyR',key:'r',keyCode:82,which:82,bubbles:true}));
  for(let i=0;i<3;i++)await new Promise(requestAnimationFrame);
  window.__leanSourceAudit=[];
  window.__leanSourceListener=e=>__leanSourceAudit.push({type:e.type,code:e.code,trusted:e.isTrusted});
  window.addEventListener('keydown',__leanSourceListener,true);
  window.addEventListener('keyup',__leanSourceListener,true);
  const small=document.createElement('canvas');small.width=320;small.height=180;
  const ctx=small.getContext('2d',{willReadFrequently:true});
  let ready=0;
  for(let tries=0;tries<150&&ready<3;tries++){
    await new Promise(requestAnimationFrame);
    ctx.drawImage(document.querySelector('canvas'),0,0,320,180);
    const d=ctx.getImageData(0,0,320,180).data;
    ready=d[0]>100?ready+1:0;
  }
  if(ready<3)throw Error('Fresh visible source room did not appear');
})()`);
const send=async down=>{
  await evaluate('window.__pokiSourceInputGate.allow='+JSON.stringify({code:'KeyD',type:down?'keydown':'keyup'}));
  await p.cdp('Input.dispatchKeyEvent',{type:down?'keyDown':'keyUp',key:'d',code:'KeyD',
    windowsVirtualKeyCode:68,nativeVirtualKeyCode:68});
};
await send(true);
let result;
try{
  result=await evaluate(`(async()=>{
    const source=document.querySelector('canvas'),c=document.createElement('canvas');
    c.width=320;c.height=180;const ctx=c.getContext('2d',{willReadFrequently:true});
    const copy=document.createElement('canvas');copy.width=960;copy.height=540;
    const full=copy.getContext('2d'),records=[],images=[],start=performance.now();
    const capture=label=>{full.drawImage(source,0,0,960,540);images.push({label,png:copy.toDataURL('image/png')});};
    await new Promise(requestAnimationFrame);
    capture('entry');let lastCapture=0,terminal=0;
    while(performance.now()-start<5000){
      await new Promise(resolve=>setTimeout(resolve,100));
      await new Promise(requestAnimationFrame);
      ctx.drawImage(source,0,0,320,180);const d=ctx.getImageData(0,0,320,180).data;
      let l=320,r=-1,t=180,b=-1;
      for(let y=30;y<180;y++)for(let x=0;x<320;x++){
        const i=(y*320+x)*4;
        if(d[i]<25&&d[i+1]<25&&d[i+2]<25){l=Math.min(l,x);r=Math.max(r,x);t=Math.min(t,y);b=Math.max(b,y);}
      }
      const actor=r<0?null:{x:l*3,y:t*3,w:(r-l+1)*3,h:(b-t+1)*3};
      const at=performance.now()-start;
      const progress=[145,153,160,167,175].map(x=>{
        const i=(4*320+x)*4;return d[i]<35&&d[i+1]<35&&d[i+2]<35;
      });
      records.push({at,actor,progress});
      if(at-lastCapture>=450){capture('at-'+Math.round(at));lastCapture=at;}
      if(!actor||actor.w>24||actor.h>35){
        if(!terminal)terminal=at;
        if(at-terminal>700){capture('terminal');break;}
      }
    }
    return {records,images};
  })()`);
}finally{await send(false);}
result.audit=await evaluate(`(()=>{
  window.removeEventListener('keydown',__leanSourceListener,true);
  window.removeEventListener('keyup',__leanSourceListener,true);
  return __leanSourceAudit;
})()`);
result.method='Native held D; visible canvas sampled at 10Hz; ordinary DOM R reset.';
for(const [i,image]of result.images.entries()){
  image.file=tag+'-'+i+'-'+image.label+'.png';
  await fs.writeFile(root+image.file,Buffer.from(image.png.split(',')[1],'base64'));delete image.png;
}
await fs.writeFile(root+tag+'.json',JSON.stringify(result,null,2));
console.log({audit:result.audit,records:result.records,images:result.images});
console.log(await p.screenshot({path:root+tag+'-native-postcondition.png'}));
