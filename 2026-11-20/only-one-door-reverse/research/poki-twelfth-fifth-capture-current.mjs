// Native keys plus visible canvas pixels. No original game internals.
const fs=await import('node:fs/promises');
const options=JSON.parse(await fs.readFile('/tmp/poki16-lean-config.json','utf8'));
const p=(await taskSpace(options.taskSpaceId)).page(options.page);
await p.cdp('Page.bringToFront');
if(options.focusPoint){
  await p.mouse.move(options.focusPoint[0],options.focusPoint[1],{label:'focus visible source game'});
  await p.mouse.click(options.focusPoint[0],options.focusPoint[1],{label:'focus visible source game'});
}
else await p.click('loc=css:canvas',{label:'focus source game canvas'});
const keyNames={left:'ArrowLeft',right:'ArrowRight',jump:'ArrowUp'};
for(const k of [...Object.values(keyNames),'w','a','d'])await p.keyboard.up(k);
const tree=[];
const collect=n=>{tree.push(n.frame);for(const c of n.childFrames||[])collect(c);};
collect((await p.cdp('Page.getFrameTree')).frameTree);
const frame=tree.find(f=>f.url.includes('.gdn.poki.com/')&&f.url.includes('/index.html'));
if(!frame)throw Error('Visible game iframe missing');
const {executionContextId}=await p.cdp('Page.createIsolatedWorld',{
  frameId:frame.id,worldName:'native-visible-controller'
});
const evaluate=async expression=>{
  const r=await p.cdp('Runtime.evaluate',{contextId:executionContextId,
    awaitPromise:true,returnByValue:true,expression},{timeout:12000});
  if(r.exceptionDetails)throw Error(JSON.stringify(r.exceptionDetails));
  return r.result.value;
};
const action=await fs.readFile(options.action,'utf8');
if(options.resetDomKey)await evaluate(`(async()=>{
  const down=pressed=>window.dispatchEvent(new KeyboardEvent(pressed?'keydown':'keyup',
    {code:'KeyR',key:'r',keyCode:82,which:82,bubbles:true}));
  down(true);for(let i=0;i<4;i++)await new Promise(requestAnimationFrame);
  down(false);for(let i=0;i<30;i++)await new Promise(requestAnimationFrame);
})()`);
await evaluate(`(()=>{
  const options=${JSON.stringify(options)},source=document.querySelector('canvas'),
    small=document.createElement('canvas'),copy=document.createElement('canvas');
  small.width=320;small.height=180;copy.width=960;copy.height=540;
  const ctx=small.getContext('2d',{willReadFrequently:true}),full=copy.getContext('2d'),
    held=new Set(),records=[],images=[];
  let state='start',count=0,arrivalFrame=0,arrivalTime=0,pl=null,rowMasks=[],progress=[],
    lastPixels=null,stop=false,door=null;
  const begin=performance.now(),send=(key,down)=>{
      if(options.directDomKeys&&held.has(key)!==!!down){
        const code={left:'ArrowLeft',right:'ArrowRight',jump:'ArrowUp'}[key],
          num={left:37,right:39,jump:38}[key];
        window.dispatchEvent(new KeyboardEvent(down?'keydown':'keyup',
          {code,key:code,keyCode:num,which:num,bubbles:true}));
      }
      down?held.add(key):held.delete(key);
    },
    release=()=>{for(const key of [...held])send(key,false);},
    mark=s=>{state=s;arrivalFrame=count;arrivalTime=performance.now();},
    stateAge=()=>performance.now()-arrivalTime,
    steer=x=>{send('right',!!pl&&pl.x<x-4);send('left',!!pl&&pl.x>x+4);},
    capture=s=>{
      if(!lastPixels)return;
      full.imageSmoothingEnabled=false;full.drawImage(small,0,0,960,540);
      images.push({state:s,frame:count,png:copy.toDataURL('image/png')});
    };
  const advance=async()=>{
    const previous=[...held].sort().join(','),start=performance.now();
    while(!stop&&performance.now()-start<1000){
      const ready=await new Promise(resolve=>{
        const timer=setTimeout(()=>resolve(false),1500);
        requestAnimationFrame(()=>{clearTimeout(timer);resolve(true);});
      });
      if(!ready)return{held:[...held],stop,stalled:true,frame:count};
      count++;ctx.drawImage(source,0,0,320,180);
      lastPixels=ctx.getImageData(0,0,320,180);const d=lastPixels.data;
      let l=320,r=-1,t=180,b=-1;
      for(let y=0;y<180;y++)for(let x=0;x<320;x++){
        if((x<45&&y<30&&!options.allowTopLeftActor)||(x>=140&&x<=182&&y<12)||
          (x>245&&y<30&&!options.allowTopRightActor))continue;
        const n=(y*320+x)*4;
        if(d[n]<25&&d[n+1]<25&&d[n+2]<25){l=Math.min(l,x);r=Math.max(r,x);t=Math.min(t,y);b=Math.max(b,y);}
      }
      pl=r<0?null:{x:l*3,y:t*3,w:(r-l+1)*3,h:(b-t+1)*3};
      if(pl&&pl.w>850&&pl.h>400)continue;
      const terrain=(x,y)=>{
        const n=(y*320+x)*4,c=options.solidRgb;
        return d[n]===c[0]&&d[n+1]===c[1]&&d[n+2]===c[2];
      };
      rowMasks=options.rowMasks.map(y=>{
        const ranges=[];let start=null;
        for(let x=0;x<=320;x++){
          const yes=x<320&&terrain(x,Math.round(y/3));
          if(yes&&start===null)start=x;
          if(!yes&&start!==null){ranges.push([start*3,x*3]);start=null;}
        }return{y,ranges};
      });
      progress=[145,153,160,167,175].map(x=>d[(5*320+x)*4]<35);
      let dl=320,dr=-1,dt=180,db=-1;
      for(let y=Math.ceil(options.doorScanTop/3);y<Math.ceil(options.doorScanBottom/3);y++)
        for(let x=10;x<310;x++){const n=(y*320+x)*4;
          if(d[n]>180&&d[n]<220&&Math.abs(d[n]-d[n+1])<2&&Math.abs(d[n]-d[n+2])<2){
            dl=Math.min(dl,x);dr=Math.max(dr,x);dt=Math.min(dt,y);db=Math.max(db,y);
          }
        }
      door=dr<0?null:{x:dl*3,y:dt*3,w:(dr-dl+1)*3,h:(db-dt+1)*3};
      records.push({frame:count,at:performance.now()-begin,state,player:pl,input:[...held],rowMasks,progress,door});
      if(options.every&&count%options.every===0)capture('frame-'+count);
      ${action}
      if(performance.now()-begin>options.duration){release();capture('duration-end');stop=true;}
      if(stop||!options.directDomKeys&&[...held].sort().join(',')!==previous)return{held:[...held],stop,state,frame:count};
    }return{held:[...held],stop,state,frame:count};
  };
  window.__nativeVisibleController={advance,finish:()=>({state,records,images})};
})()`);
const pressed=new Set();
const setKey=async(name,down)=>{
  if(!options.domKeys)return await p.keyboard[down?'down':'up'](keyNames[name]);
  const code=keyNames[name],num={left:37,right:39,jump:38}[name];
  await evaluate(`window.dispatchEvent(new KeyboardEvent(${JSON.stringify(down?'keydown':'keyup')},
    {code:${JSON.stringify(code)},key:${JSON.stringify(code)},keyCode:${num},which:${num},bubbles:true}))`);
};
if(options.domKeys)for(const name of Object.keys(keyNames))await setKey(name,false);
if(options.resumePoint){
  await p.mouse.move(options.resumePoint[0],options.resumePoint[1],{label:'resume visible source game'});
  await p.mouse.click(options.resumePoint[0],options.resumePoint[1],{label:'resume visible source game'});
}
let actionError=null;
let refreshedAt=0;
try{
  for(let calls=0;calls<2000;calls++){
    const step=await evaluate('window.__nativeVisibleController.advance()');
    for(const [name,key]of Object.entries(keyNames))
      if(pressed.has(name)&&!step.held.includes(name)){await setKey(name,false);pressed.delete(name);}
    for(const [name,key]of Object.entries(keyNames))
      if(!pressed.has(name)&&step.held.includes(name)){await setKey(name,true);pressed.add(name);}
    if(options.keyHeartbeat&&step.frame-refreshedAt>=30&&!step.stop){
      for(const name of step.held){
        await setKey(name,false);
        await setKey(name,true);
      }
      refreshedAt=step.frame;
    }
    if(step.stop)break;
    if(step.stalled)throw Error('Source animation stopped');
  }
}catch(error){actionError=String(error);}
finally{for(const name of Object.keys(keyNames))await setKey(name,false);}
const result=await evaluate('window.__nativeVisibleController.finish()');
result.actionError=actionError;
result.captureOptions=options;
result.method=options.domKeys?'Ordinary window keyboard events, visible canvas sampling; no engine state.':
  'Native trusted browser keyboard input, visible canvas sampling; no engine state.';
await fs.mkdir(options.outputDirectory,{recursive:true});
for(const [i,image]of result.images.entries()){
  image.file=options.tag+'-'+i+'-'+image.state+'.png';
  await fs.writeFile(options.outputDirectory+image.file,Buffer.from(image.png.split(',')[1],'base64'));
  delete image.png;
}
await fs.writeFile(options.outputDirectory+options.tag+'.json',JSON.stringify(result,null,2));
await fs.writeFile(options.outputDirectory+options.tag+'-action.js',action);
console.log({tag:options.tag,state:result.state,frames:result.records.length,
  images:result.images.filter(i=>!i.state.startsWith('frame-')),
  last:{player:result.records.at(-1)?.player,progress:result.records.at(-1)?.progress}});
if(actionError)throw Error(actionError);
