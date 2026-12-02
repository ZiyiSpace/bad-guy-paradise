// Read-only visible-pixel sampler; all game control uses ordinary keyboard events.
const fs = await import('node:fs/promises');
const config = JSON.parse(await fs.readFile('/tmp/poki16-visible-config.json', 'utf8'));
const t = await taskSpace(config.taskSpaceId ?? 11), p = t.page(config.page || 'p1');
await p.cdp('Page.bringToFront');
for (const key of ['ArrowLeft', 'ArrowRight', 'ArrowUp', 'Space', 'a', 'd', 'w']) await p.keyboard.up(key);
const action = await fs.readFile(config.action, 'utf8');
const frames = [];
function collect(node) { frames.push(node.frame); for (const child of node.childFrames || []) collect(child); }
collect((await p.cdp('Page.getFrameTree')).frameTree);
const frame = frames.find(f => f.url.includes('.gdn.poki.com/') && f.url.includes('/index.html'));
if (!frame) throw Error('Visible game frame missing');
const { executionContextId } = await p.cdp('Page.createIsolatedWorld', {
  frameId: frame.id, worldName: 'sixteenth-visible-pixels'
});
const response = await p.cdp('Runtime.evaluate', { contextId: executionContextId,
  awaitPromise: true, returnByValue: true, expression: `(async()=>{
const source=document.querySelector('canvas'),copy=document.createElement('canvas'),sample=document.createElement('canvas');
copy.width=960;copy.height=540;sample.width=480;sample.height=270;
const ctx=copy.getContext('2d',{willReadFrequently:true}),small=sample.getContext('2d',{willReadFrequently:true});
const held=new Set(),records=[],images=[],options=${JSON.stringify(config)};
let state='start',count=0,arrivalFrame=0,lastSeen=null,pl=null,stop=false,missing=0,arrivalTime=0,platforms=[];
const keys={left:['KeyA','a',65],right:['KeyD','d',68],jump:['KeyW','w',87],space:['Space',' ',32],up:['ArrowUp','ArrowUp',38]};
const send=(name,down)=>{if(held.has(name)===down)return;down?held.add(name):held.delete(name);const [code,key,keyCode]=keys[name];
source.dispatchEvent(new KeyboardEvent(down?'keydown':'keyup',{code,key,keyCode,which:keyCode,bubbles:true}));};
for(const name of Object.keys(keys)){held.add(name);send(name,false);}
const release=()=>{for(const name of [...held])send(name,false);};
const capture=s=>{if(options.skipImages&&!['initial','door-alignment','exit-transition','next-stage-initial','death-burst'].includes(s))return;ctx.drawImage(source,0,0,960,540);images.push({state:s,pixels:ctx.getImageData(0,0,960,540)});};
const mark=s=>{state=s;arrivalFrame=count;arrivalTime=performance.now();if((options.captureStates||[]).includes(s))capture(s);};
const stateAge=()=>performance.now()-arrivalTime;
const steer=x=>{send('right',!!pl&&pl.x<x-4);send('left',!!pl&&pl.x>x+4);};
const begin=performance.now();
try{while(performance.now()-begin<${config.duration || 15000}&&!stop){
await new Promise(r=>requestAnimationFrame(r));count++;
small.drawImage(source,0,0,480,270);const d=small.getImageData(0,0,480,270).data;
let x=480,r=-1,y=270,b=-1;
for(let j=0;j<270;j++)for(let i=0;i<480;i++){const n=(j*480+i)*4;
if(d[n]<25&&d[n+1]<25&&d[n+2]<25&&!((i<63&&j<33)||(i>372&&j<33)||(i>208&&i<273&&j<16))){
x=Math.min(x,i);r=Math.max(r,i);y=Math.min(y,j);b=Math.max(b,j);}}
pl=r<0?null:{x:x*2,y:y*2,w:(r-x+1)*2,h:(b-y+1)*2};missing=pl?0:missing+1;
if(pl&&pl.w>800&&pl.h>500){records.push({frame:count,at:performance.now()-begin,state,blank:true});pl=lastSeen;continue;}
const rgb=options.terrain||[61,30,15];
const terrain=(i,j)=>{const n=(j*480+i)*4;return d[n]===rgb[0]&&d[n+1]===rgb[1]&&d[n+2]===rgb[2];};
platforms=[];
for(let j=20;j<270;j++)for(let i=0;i<480;i++){
if(!terrain(i,j)||terrain(i,j-1))continue;
let end=i;while(end<480&&terrain(end,j)&&!terrain(end,j-1))end++;
if(end-i>=15){let bottom=j,mid=Math.floor((i+end)/2);while(bottom<270&&terrain(mid,bottom))bottom++;
platforms.push({x:i*2,y:j*2,w:(end-i)*2,h:(bottom-j)*2});}i=end;
}
let gx=480,gy=270,gr=-1,gb=-1;
for(let j=35;j<270;j++)for(let i=0;i<480;i++){const n=(j*480+i)*4;
if(d[n]>180&&d[n]<220&&Math.abs(d[n]-d[n+1])<2&&Math.abs(d[n]-d[n+2])<2){
gx=Math.min(gx,i);gr=Math.max(gr,i);gy=Math.min(gy,j);gb=Math.max(gb,j);}}
const door=gr<0?null:{x:gx*2,y:gy*2,w:(gr-gx+1)*2,h:(gb-gy+1)*2};
const saws=[];
for(let i=15;i<465;i++){
if(!terrain(i,140))continue;let end=i;while(end<465&&terrain(end,140))end++;
const center=i+end,width=(end-i)*2;
if(width>=12&&width<=44&&(!door||center<door.x-8||center>door.x+door.w+8))saws.push({x:center,y:288,w:width});
i=end;
}
let ceilingTrapPixels=0;
for(let i=69;i<411;i++)if(terrain(i,130))ceilingTrapPixels++;
let deathPromptPixels=0;
for(let j=40;j<58;j++)for(let i=160;i<320;i++){
const n=(j*480+i)*4;if(d[n]>220&&d[n+1]>190&&d[n+2]<150)deathPromptPixels++;
}
const colors={};
if(count===1){for(let n=0;n<d.length;n+=4){const key=[d[n],d[n+1],d[n+2]].join(',');colors[key]=(colors[key]||0)+1;}}
records.push({frame:count,at:performance.now()-begin,state,player:pl,input:[...held],platforms,door,saws,ceilingTrapPixels,deathPromptPixels,
progress:[218,229,240,251,262].map(i=>d[(8*480+i)*4]<35),
...(count===1?{colors:Object.entries(colors).sort((a,b)=>b[1]-a[1]).slice(0,8)}:{})});
if(options.every&&count%options.every===0&&images.length<40)capture('frame-'+count);
${action}
if(options.stopOnBurst!==false&&!['ready','prepare'].includes(state)&&pl&&(pl.w>42||pl.h>48)){
release();mark('death-burst');capture('death-burst');stop=true;}
if(options.stopOnPrompt&&!['ready','prepare'].includes(state)&&deathPromptPixels>65){
release();mark('death-prompt');capture('death-prompt');stop=true;}
if(pl)lastSeen=pl;
}}finally{release();}
ctx.drawImage(source,0,0,960,540);const png=copy.toDataURL('image/png');
for(const image of images){ctx.putImageData(image.pixels,0,0);image.png=copy.toDataURL('image/png');delete image.pixels;}
return{state,records,images,png};})()` }, { timeout: (config.duration || 15000) + 15000 });
if (response.exceptionDetails) throw Error(JSON.stringify(response.exceptionDetails));
const result = response.result.value;
const base = '/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/poki-live/sixteenth-door-raw/';
await fs.mkdir(base, { recursive: true });
await fs.writeFile(base + config.tag + '-final.png', Buffer.from(result.png.split(',')[1], 'base64'));
delete result.png;
for (const [index, image] of result.images.entries()) {
  image.file = config.tag + '-' + index + '-' + image.state + '.png';
  await fs.writeFile(base + image.file, Buffer.from(image.png.split(',')[1], 'base64')); delete image.png;
}
await fs.writeFile(base + config.tag + '.json', JSON.stringify(result, null, 2) + '\n');
await fs.writeFile(base + config.tag + '-action.js', action);
console.log({ tag: config.tag, state: result.state, frames: result.records.length,
  images: result.images, first: result.records[0], last: result.records.at(-1) });
