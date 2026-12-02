// Visible canvas pixels and keyboard events only; no original engine state.
const fs = await import('node:fs/promises');
const options = JSON.parse(await fs.readFile('/tmp/poki16-lean-config.json', 'utf8'));
const t = await taskSpace(options.taskSpaceId ?? 11), p = t.page(options.page || 'p1');
await p.cdp('Page.bringToFront');
for (const key of ['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown', 'Space', 'a', 'd', 'w']) await p.keyboard.up(key);
const action = await fs.readFile(options.action, 'utf8');
const frames = [];
const collect = node => { frames.push(node.frame); for (const c of node.childFrames || []) collect(c); };
collect((await p.cdp('Page.getFrameTree')).frameTree);
const frame = frames.find(f => f.url.includes('.gdn.poki.com/') && f.url.includes('/index.html'));
if (!frame) throw Error('Game frame missing');
const { executionContextId } = await p.cdp('Page.createIsolatedWorld', {
  frameId: frame.id, worldName: 'sixteenth-lean-visible'
});
const response = await p.cdp('Runtime.evaluate', { contextId: executionContextId,
  awaitPromise: true, returnByValue: true, expression: `(async()=>{
let source=document.querySelector('canvas');
const sample=document.createElement('canvas'),copy=document.createElement('canvas');
sample.width=320;sample.height=180;copy.width=960;copy.height=540;
const small=sample.getContext('2d',{willReadFrequently:true}),ctx=copy.getContext('2d',{willReadFrequently:true});
const records=[],images=[],held=new Set(),options=${JSON.stringify(options)};
let pl=null,lastSeen=null,state='start',count=0,arrivalFrame=0,arrivalTime=0,stop=false,platforms=[],door=null,lastPixels=null,lowerPortal=null,actionError=null;
const keys={left:['KeyA','a',65],right:['KeyD','d',68],up:['ArrowUp','ArrowUp',38],down:['ArrowDown','ArrowDown',40],jump:['KeyW','w',87],retry:['KeyR','r',82],enter:['Space',' ',32]};
if(options.arrowKeys){keys.left=['ArrowLeft','ArrowLeft',37];keys.right=['ArrowRight','ArrowRight',39];keys.jump=['ArrowUp','ArrowUp',38];}
if(options.downKeyWASD)keys.down=['KeyS','s',83];
keys.releaseW=['KeyW','w',87];
keys.releaseS=['KeyS','s',83];
const send=(name,down)=>{if(held.has(name)===down)return;down?held.add(name):held.delete(name);const [code,key,keyCode]=keys[name];
(options.keyboardTarget==='window'?window:source).dispatchEvent(new KeyboardEvent(down?'keydown':'keyup',{code,key,keyCode,which:keyCode,bubbles:true}));};
const release=()=>{for(const name of [...held])send(name,false);};
for(const name of Object.keys(keys)){held.add(name);send(name,false);}
const capture=s=>{if(!lastPixels)return;if(images.length>=(options.maxImages||35)){if(s.startsWith('frame-'))return;
const index=images.findIndex(i=>i.state.startsWith('frame-'));if(index>=0)images.splice(index,1);else images.shift();}
images.push({state:s,frame:count,pixels:lastPixels});};
const mark=s=>{state=s;arrivalFrame=count;arrivalTime=performance.now();};
const stateAge=()=>performance.now()-arrivalTime;
const steer=x=>{send('right',!!pl&&pl.x<x-4);send('left',!!pl&&pl.x>x+4);};
const begin=performance.now();
try{while(performance.now()-begin<${options.duration || 16000}&&!stop){
const frameReady=await new Promise(resolve=>{
const timer=setTimeout(()=>resolve(false),1500);
requestAnimationFrame(()=>{clearTimeout(timer);resolve(true);});});
if(!frameReady){records.push({frame:count,state,animationFrameStalled:true});break;}
count++;
const currentCanvas=document.querySelector('canvas');
if(currentCanvas&&currentCanvas!==source){
  release();source=currentCanvas;records.push({frame:count,state,canvasReplaced:true});
}
const readStart=performance.now();small.drawImage(source,0,0,320,180);lastPixels=small.getImageData(0,0,320,180);const d=lastPixels.data;
let x=320,y=180,r=-1,b=-1;
for(let j=0;j<180;j++)for(let i=0;i<320;i++){const n=(j*320+i)*4;
if(d[n]<25&&d[n+1]<25&&d[n+2]<25&&!(i<45&&j<30&&!options.allowTopLeftActor)&&!(i>=140&&i<=182&&j<12&&!options.allowTopCenterActor)&&!(i>245&&j<30&&!options.allowTopRightActor)){
x=Math.min(x,i);r=Math.max(r,i);y=Math.min(y,j);b=Math.max(b,j);}}
pl=r<0?null:{x:x*3,y:y*3,w:(r-x+1)*3,h:(b-y+1)*3};
if(pl&&pl.w>850&&pl.h>400){records.push({frame:count,at:performance.now()-begin,state,blank:true});pl=lastSeen;continue;}
const terrainColor=options.solidRgb||[46,20,8];
const terrain=(i,j)=>{const n=(j*320+i)*4;
return d[n]===terrainColor[0]&&d[n+1]===terrainColor[1]&&d[n+2]===terrainColor[2];};
platforms=[];
for(let i=22;i<298;i++){let top=180,bottom=180;
for(let j=Math.ceil((options.platformScanTop||108)/3);j<179;j++)if(terrain(i,j)){top=j;break;}
if(top<180){bottom=top;while(bottom<180&&terrain(i,bottom))bottom++;}
const previous=platforms.at(-1);
if(previous&&previous.y===top*3&&previous.h===(bottom-top)*3)previous.w+=3;
else platforms.push({x:i*3,y:top*3,w:3,h:(bottom-top)*3});}
let prompt=0;
for(let j=27;j<39;j++)for(let i=107;i<213;i++){const n=(j*320+i)*4;if(d[n]>220&&d[n+1]>190&&d[n+2]<150)prompt++;}
let gx=320,gr=-1,gy=180,gb=-1;
for(let j=Math.ceil((options.doorScanTop||108)/3);j<Math.ceil((options.doorScanBottom||435)/3);j++)for(let i=10;i<310;i++){const n=(j*320+i)*4;
if(d[n]>180&&d[n]<220&&Math.abs(d[n]-d[n+1])<2&&Math.abs(d[n]-d[n+2])<2){gx=Math.min(gx,i);gr=Math.max(gr,i);gy=Math.min(gy,j);gb=Math.max(gb,j);}}
door=gr<0?null:{x:gx*3,y:gy*3,w:(gr-gx+1)*3,h:(gb-gy+1)*3};
const saws=[];
if(options.scanSaws)for(let i=10;i<310;){
if(!terrain(i,94)){i++;continue;}
const first=i;while(i<310&&terrain(i,94))i++;
const width=(i-first)*3,center=(first+i)*1.5;
if(width>=9&&width<=48&&(!door||center<door.x-8||center>door.x+door.w+8))
saws.push({x:center,y:282,w:width});}
let ceilingTrapPixels=0;
if(options.scanSaws)for(let i=58;i<262;i++)if(terrain(i,86))ceilingTrapPixels++;
let px=320,pr=-1;
for(let j=156;j<168;j++)for(let i=75;i<238;i++){const n=(j*320+i)*4;
if(d[n]>=100&&d[n]<=180&&d[n+1]>=45&&d[n+1]<=106&&d[n+2]>=20&&d[n+2]<=66){
px=Math.min(px,i);pr=Math.max(pr,i);}}
lowerPortal=pr<0?null:{x:px*3,y:468,w:(pr-px+1)*3,h:36};
const progress=[145,153,160,167,175].map(i=>d[(5*320+i)*4]<35);
let centerObstacleBottom=0;
for(let j=24;j<132;j++)if(terrain(160,j))centerObstacleBottom=(j+1)*3;
const circles=(options.circleCenters||[]).map(center=>{
let top=180,bottom=-1;
for(let j=Math.ceil((options.circleScanTop||39)/3);j<Math.floor((options.floorY||432)/3);j++)
if(terrain(Math.round(center/3),j)){top=Math.min(top,j);bottom=Math.max(bottom,j);}
return{x:center,top:bottom<0?null:top*3,bottom:bottom<0?null:(bottom+1)*3};
});
const floorGaps=[];
if(options.floorY)for(let i=10;i<310;){
if(terrain(i,Math.round(options.floorY/3)+1)){i++;continue;}
const first=i;while(i<310&&!terrain(i,Math.round(options.floorY/3)+1))i++;
floorGaps.push({x:first*3,w:(i-first)*3});}
const coloredObjects=[];
if(options.scanObjects){
const seen=new Uint8Array(320*180),floorRow=Math.floor((options.floorY||432)/3);
for(let j=13;j<floorRow;j++)for(let i=22;i<310;i++){
const start=j*320+i;if(seen[start]||!terrain(i,j))continue;
const queue=[start];seen[start]=1;let l=i,r=i,t=j,b=j,area=0;
for(let qi=0;qi<queue.length;qi++){
const n=queue[qi],x=n%320,y=Math.floor(n/320);area++;l=Math.min(l,x);r=Math.max(r,x);t=Math.min(t,y);b=Math.max(b,y);
for(const z of [n-1,n+1,n-320,n+320]){const xx=z%320,yy=Math.floor(z/320);
if(xx<22||xx>=310||yy<13||yy>=floorRow||seen[z]||!terrain(xx,yy))continue;seen[z]=1;queue.push(z);}}
if((r-l+1)<=95&&(b-t+1)<=95)coloredObjects.push({x:l*3,y:t*3,w:(r-l+1)*3,h:(b-t+1)*3,area:area*9});
}}
const rowMasks=(options.rowMasks||[]).map(y=>{
const ranges=[];let start=null;const row=Math.round(y/3);
const first=Math.round((options.rowMaskLeft??246)/3),last=Math.round((options.rowMaskRight??714)/3);
for(let i=first;i<=last;i++){
 const yes=i<last&&terrain(i,row);
 if(yes&&start===null)start=i;
 if(!yes&&start!==null){ranges.push([start*3,i*3]);start=null;}
}
return{y,ranges};});
records.push({frame:count,at:performance.now()-begin,state,player:pl,input:[...held],platforms,door,lowerPortal,prompt,saws,ceilingTrapPixels,rowMasks,
readMs:performance.now()-readStart,progress,centerObstacleBottom,circles,floorGaps,coloredObjects});
if(options.every&&count%options.every===0)capture('frame-'+count);
${action}
if(options.stopOnPrompt!==false&&!['ready','prepare'].includes(state)&&prompt>30){release();mark('death-prompt');capture(state);stop=true;}
if(pl)lastSeen=pl;
}}catch(error){actionError=String(error);capture('action-error');}finally{release();}
capture('final');
for(const image of images){small.putImageData(image.pixels,0,0);ctx.imageSmoothingEnabled=false;ctx.drawImage(sample,0,0,960,540);image.png=copy.toDataURL('image/png');delete image.pixels;}
return{state,records,images,actionError};})()` }, { timeout: (options.duration || 16000) + 15000 });
if (response.exceptionDetails) throw Error(JSON.stringify(response.exceptionDetails));
const result = response.result.value;
const base = options.outputDirectory ||
  '/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/poki-live/sixteenth-door-raw/';
await fs.mkdir(base, { recursive: true });
for (const [index, image] of result.images.entries()) {
  image.file = options.tag + '-' + index + '-' + image.state + '.png';
  await fs.writeFile(base + image.file, Buffer.from(image.png.split(',')[1], 'base64'));
  delete image.png;
}
result.captureOptions = options;
await fs.writeFile(base + options.tag + '.json', JSON.stringify(result, null, 2) + '\n');
await fs.writeFile(base + options.tag + '-action.js', action);
const last = result.records.at(-1);
console.log({ tag: options.tag, state: result.state, frames: result.records.length,
  fps: last?.at ? result.records.length / (last.at / 1000) : null,
  images: result.images, actionError: result.actionError,
  first: {player:result.records[0]?.player,progress:result.records[0]?.progress},
  last: {player:last?.player,door:last?.door,progress:last?.progress,prompt:last?.prompt} });
if(result.actionError)throw Error(result.actionError);
