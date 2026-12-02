const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research';
const runTag='poki3-finale-ring-visible-'+Date.now();
const session=JSON.parse(await fs.readFile('/tmp/poki-browser-session.json','utf8'));
const p=(await taskSpace(session.taskSpaceId)).page(session.source);
await p.cdp('Page.bringToFront');
const frames=[],walk=n=>{frames.push(n.frame);for(const c of n.childFrames||[])walk(c);};
walk((await p.cdp('Page.getFrameTree')).frameTree);
const f=frames.find(f=>f.url.includes('.gdn.poki.com/')&&f.url.includes('/index.html'));
const {executionContextId}=await p.cdp('Page.createIsolatedWorld',{frameId:f.id,worldName:'native-visible-controller'});
const evaluate=async expression=>{
  const r=await p.cdp('Runtime.evaluate',{contextId:executionContextId,expression,awaitPromise:true,returnByValue:true});
  if(r.exceptionDetails)throw Error(JSON.stringify(r.exceptionDetails));
  return r.result.value;
};
await evaluate(await fs.readFile(root+'/poki-source-input-gate.js','utf8'));
await evaluate(`(()=>{
  if(window.__ring&&window.__ring.finish)window.__ring.finish();
  const c=document.createElement('canvas');c.width=960;c.height=540;
  const ctx=c.getContext('2d',{willReadFrequently:true});
  window.__ring={records:[],audit:[],images:[],start:performance.now()};
  const audit=e=>__ring.audit.push({type:e.type,code:e.code,trusted:e.isTrusted});
  window.addEventListener('keydown',audit,true);window.addEventListener('keyup',audit,true);
  __ring.finish=()=>{window.removeEventListener('keydown',audit,true);window.removeEventListener('keyup',audit,true);return __ring;};
  __ring.read=label=>{
    ctx.clearRect(0,0,960,540);ctx.drawImage(document.querySelector('canvas'),0,0,960,540);
    const d=ctx.getImageData(0,0,960,540).data;
    const red=(x,y)=>{const i=(y*960+x)*4;return d[i]===152&&d[i+1]===12&&d[i+2]===11;};
    let end=0;for(let x=0;x<606&&red(x,324);x++)end=x+1;
    const offset=606-end;
    let l=960,r=-1,t=540,b=-1;
    for(let y=35;y<530;y++)for(let x=130;x<940;x++){
      const i=(y*960+x)*4;
      if(d[i]<25&&d[i+1]<25&&d[i+2]<25){l=Math.min(l,x);r=Math.max(r,x);t=Math.min(t,y);b=Math.max(b,y);}
    }
    // The stationary actor can be above y=70 on the ledge.
    if(r<0)for(let y=35;y<70;y++)for(let x=350;x<600;x++){
      const i=(y*960+x)*4;
      if(d[i]<25&&d[i+1]<25&&d[i+2]<25){l=Math.min(l,x);r=Math.max(r,x);t=Math.min(t,y);b=Math.max(b,y);}
    }
    const seen=new Set(),stars=[];
    for(let sy=108;sy<405;sy+=3)for(let sx=360;sx<915;sx+=3){
      const key=sy*960+sx;if(seen.has(key)||!red(sx,sy))continue;
      const queue=[[sx,sy]];seen.add(key);let n=0,x0=sx,x1=sx,y0=sy,y1=sy;
      for(let q=0;q<queue.length;q++){
        const [x,y]=queue[q];n++;x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y);
        for(const [nx,ny]of [[x-3,y],[x+3,y],[x,y-3],[x,y+3]]){
          const k=ny*960+nx;
          if(nx<360||nx>=915||ny<108||ny>=405||seen.has(k)||!red(nx,ny))continue;
          seen.add(k);queue.push([nx,ny]);
        }
      }
      if(n>=20&&x1-x0<=42&&y1-y0<=42)stars.push({x:(x0+x1)/2+offset,y:(y0+y1)/2,n});
    }
    const row={at:performance.now()-__ring.start,label,offset,
      actor:r<0?null:{x:l+offset,screenX:l,y:t,w:r-l+1,h:b-t+1},
      stars:stars.filter(s=>Math.abs(Math.hypot(s.x-768,s.y-270)-108)<18)};
    __ring.records.push(row);
    if(label)__ring.images.push({label,png:c.toDataURL('image/png')});
    return row;
  };
})()`);
const read=async label=>evaluate(`(async()=>{await new Promise(requestAnimationFrame);return __ring.read(${JSON.stringify(label)})})()`);
const start=await read('entry');
if(!start.actor||start.actor.x<670||start.actor.x>715||start.actor.y>50)
  throw Error('Ring controller must start on the observed safe ledge');
const samples=await evaluate(`(async()=>{const rows=[];for(let i=0;i<24;i++){await new Promise(requestAnimationFrame);rows.push(__ring.read(i===23?'speed-sample':null));}return rows})()`);
const second=samples.at(-1);
const angle=s=>Math.atan2(s.y-270,s.x-768);
const wrap=a=>Math.atan2(Math.sin(a),Math.cos(a));
const velocities=[];
for(let i=1;i<samples.length;i++){
  const a=samples[i-1],b=samples[i],dt=(b.at-a.at)/1000;
  if(dt<=0||dt>0.12||a.stars.length<4||b.stars.length<4)continue;
  const deltas=b.stars.map(s=>a.stars.map(p=>wrap(angle(s)-angle(p))).sort((x,y)=>Math.abs(x)-Math.abs(y))[0]).filter(Number.isFinite).sort((x,y)=>x-y);
  velocities.push(deltas[Math.floor(deltas.length/2)]/dt);
}
if(velocities.length<10)throw Error('Not enough steady rendered frames to measure rotation');
velocities.sort((a,b)=>a-b);
const omega=velocities[Math.floor(velocities.length/2)];
const clearance=row=>{
  let best=Infinity;
  const x0=row.actor.x;
  for(let t=0;t<1.35;t+=0.02){
    const x=Math.min(718,x0+180*t),fall=Math.max(0,t-(718-x0)/180);
    const y=43+(fall<0.225?1000*fall*fall:50.625+450*(fall-0.225));
    if(y>403)continue;
    for(const s of row.stars){
      const a=angle(s)+omega*t,sx=768+108*Math.cos(a),sy=270+108*Math.sin(a);
      const dx=Math.max(x-sx,0,sx-x-16),dy=Math.max(y-sy,0,sy-y-29);
      best=Math.min(best,Math.hypot(dx,dy)-19);
    }
  }
  return best;
};
// Compare the visible phase with the retained successful native drop.
const referenceAngles=[-145,-97,-51,37,82,127].map(a=>(a+2)*Math.PI/180);
const phaseError=row=>Math.sqrt(row.stars.reduce((sum,s)=>{
  const error=Math.min(...referenceAngles.map(a=>Math.abs(wrap(angle(s)-a))));
  return sum+error*error;
},0)/row.stars.length);
let chosen=second,score=phaseError(second);
const waiting=[];
for(let i=0;i<1200&&score>0.03;i++){
  chosen=await evaluate(`(async()=>{await new Promise(requestAnimationFrame);return __ring.read(null)})()`);
  if(chosen.actor?.w>200&&chosen.actor?.h>200)continue;
  if(!chosen.actor||chosen.actor.w>35)throw Error('Actor is not safely on the ledge');
  score=phaseError(chosen);waiting.push({at:chosen.at,score});
}
console.log({start:start.actor,stars:start.stars,omega,score,waitMs:chosen.at-second.at});
if(score>0.03)throw Error('The retained successful visible phase was not reached');
await read('selected-window');
const send=async down=>{
  await evaluate('window.__pokiSourceInputGate.allow='+JSON.stringify({code:'ArrowRight',type:down?'keydown':'keyup'}));
  await p.cdp('Input.dispatchKeyEvent',{type:down?'keyDown':'keyUp',key:'ArrowRight',code:'ArrowRight',windowsVirtualKeyCode:39,nativeVirtualKeyCode:39});
};
let outcome;
try{
  await send(true);
  for(let i=0;i<30;i++){
    const row=await read(null);
    if(row.actor?.w>200&&row.actor?.h>200)continue;
    if(!row.actor||row.actor.w>35){outcome='dead';break;}
    if(row.actor.x>=706)break;
  }
}finally{await send(false);}
if(!outcome)await evaluate(`(async()=>{for(let i=0;i<13;i++)await new Promise(requestAnimationFrame)})()`);
if(!outcome)await send(true);
if(!outcome)for(let i=0;i<120;i++){
  const row=await read(i%12===0?'descent-'+i:null);
  if(row.actor?.w>200&&row.actor?.h>200)continue;
  if(!row.actor||row.actor.w>35){outcome='dead';break;}
  if(row.actor.x>=917&&row.actor.y>=401){outcome='floor';break;}
}
await send(false);
const final=await read('final');
const result=await evaluate('__ring.finish()');
delete result.finish;delete result.read;
result.omega=omega;result.phaseError=score;result.waiting=waiting;result.outcome=outcome;result.final=final;
result.method='Native keyboard; visible canvas centroids compared with the retained successful native drop phase. No game state or engine values read.';
const dir=root+'/poki-live/third-finale/';
for(const image of result.images){
  image.file=runTag+'-'+image.label+'.png';
  await fs.writeFile(dir+image.file,Buffer.from(image.png.split(',')[1],'base64'));delete image.png;
}
await fs.writeFile(dir+runTag+'.json',JSON.stringify(result,null,2));
console.log({outcome,final,audit:result.audit});
console.log(await p.screenshot({path:dir+runTag+'-postcondition.png'}));
return result;
