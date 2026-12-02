const fs=await import('node:fs/promises');
const research='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/';
const options=JSON.parse(await fs.readFile('/tmp/poki-seventh-probe.json','utf8'));
const session=JSON.parse(await fs.readFile('/tmp/poki-browser-session.json','utf8')
  .catch(()=>'{"taskSpaceId":13,"source":"p1"}'));
const task=await taskSpace(session.taskSpaceId),p=task.page(session.source);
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
await evaluate(await fs.readFile(research+'poki-source-input-gate.js','utf8'));
if(options.multiActor)await evaluate(await fs.readFile(research+'poki-visible-actors.js','utf8'));
if(options.resumeAtStart){
  await evaluate('window.__pokiSourceInputGate?.restore()');
  await p.mouse.move(672,216,{label:'resume paused source stage'});
  await p.mouse.down();
  await evaluate('(async()=>{for(let i=0;i<6;i++)await new Promise(requestAnimationFrame)})()');
  await p.mouse.up();
  await evaluate(await fs.readFile(research+'poki-source-input-gate.js','utf8'));
}
if(options.reset!==false){
  await evaluate("document.querySelector('canvas').focus();window.__pokiSourceInputGate.allow={code:'KeyR',type:'keydown'}");
  await p.cdp('Input.dispatchKeyEvent',{type:'keyDown',key:'r',code:'KeyR',
    windowsVirtualKeyCode:82,nativeVirtualKeyCode:82});
  await evaluate('(async()=>{for(let i=0;i<2;i++)await new Promise(requestAnimationFrame)})()');
  await evaluate("window.__pokiSourceInputGate.allow={code:'KeyR',type:'keyup'}");
  await p.cdp('Input.dispatchKeyEvent',{type:'keyUp',key:'r',code:'KeyR',
    windowsVirtualKeyCode:82,nativeVirtualKeyCode:82});
}
await evaluate(`(async()=>{
  document.querySelector('canvas').focus();
  ${options.nativeOnly?'':`
  for(const [code,key,n]of [['ArrowLeft','ArrowLeft',37],['ArrowRight','ArrowRight',39],['ArrowUp','ArrowUp',38],['KeyD','d',68]])
    window.dispatchEvent(new KeyboardEvent('keyup',{code,key,keyCode:n,which:n,bubbles:true}));
  `}
  window.__probe={records:[],images:[],audit:[],start:performance.now(),previousPixels:null,scrollOffset:${options.initialScrollOffset||0}};
  ${options.multiActor?'__probe.actorTracker=new PokiVisibleActors.Tracker();':''}
  window.__probeListener=e=>__probe.audit.push({type:e.type,code:e.code,trusted:e.isTrusted,at:performance.now()-__probe.start});
  window.addEventListener('keydown',__probeListener,true);window.addEventListener('keyup',__probeListener,true);
  const c=document.createElement('canvas');c.width=960;c.height=540;
  const ctx=c.getContext('2d',{willReadFrequently:true});
  __probe.read=label=>{
    ctx.clearRect(0,0,960,540);ctx.drawImage(document.querySelector('canvas'),0,0,960,540);
    const d=ctx.getImageData(0,0,960,540).data;
    let l=960,r=-1,t=540,b=-1;
    for(let y=30;y<530;y++)for(let x=0;x<960;x++){
      const i=(y*960+x)*4;
      if(d[i]<25&&d[i+1]<25&&d[i+2]<25){l=Math.min(l,x);r=Math.max(r,x);t=Math.min(t,y);b=Math.max(b,y);}
    }
    let actorObservation=null;
    if(${!!options.multiActor}){
      actorObservation=__probe.actorTracker.read(d,960,540,performance.now()-__probe.start);
      const selected=actorObservation.actors.find(a=>a.id===${options.actorId===undefined?0:options.actorId});
      l=selected?selected.x:960;r=selected?selected.x+selected.w-1:-1;
      t=selected?selected.y:540;b=selected?selected.y+selected.h-1:-1;
    }
    const solid=${JSON.stringify(options.solidRgb||[161,49,27])};
    if(r-l>200&&b-t>200){
      const row={at:performance.now()-__probe.start,label,actor:null,invalidFrame:true,
        scrollOffset:__probe.scrollOffset,worldX:null,doorVisible:false};
      __probe.records.push(row);
      return row;
    }
    if(${!!options.trackScroll}){
      if(__probe.previousPixels){
        let best={dx:0,cost:Infinity};
        for(let dx=-36;dx<=36;dx+=3){
          let cost=0,n=0;
          for(const y of [72,108,144,216,324,432])for(let x=45;x<915;x+=6){
            const j=(y*960+x)*4,k=(y*960+x-dx)*4;
            const a=d[j]===solid[0]&&d[j+1]===solid[1]&&d[j+2]===solid[2];
            const b=__probe.previousPixels[k]===solid[0]&&__probe.previousPixels[k+1]===solid[1]&&__probe.previousPixels[k+2]===solid[2];
            cost+=a!==b?1:0;n++;
          }
          if(cost<best.cost||cost===best.cost&&Math.abs(dx)<Math.abs(best.dx))best={dx,cost};
        }
        __probe.scrollOffset-=best.dx;
      }else{
        let end=0;for(let x=0;x<606;x++){
          const i=(324*960+x)*4;
          if(d[i]===solid[0]&&d[i+1]===solid[1]&&d[i+2]===solid[2])end=x+1;else break;
        }
        if(end>0&&__probe.scrollOffset<606)__probe.scrollOffset=606-end;
      }
      let rampEnd=0;
      for(let x=0;x<606;x++){
        const i=(324*960+x)*4;
        if(d[i]===solid[0]&&d[i+1]===solid[1]&&d[i+2]===solid[2])rampEnd=x+1;else break;
      }
      if(rampEnd===606&&l<430)__probe.scrollOffset=0;
      else if(rampEnd>0&&rampEnd<606&&(__probe.scrollOffset<606||rampEnd>=300))__probe.scrollOffset=606-rampEnd;
      else if(__probe.scrollOffset>580){
        let runStart=-1;
        for(let x=0;x<960;x++){
          const i=(330*960+x)*4;
          const red=d[i]===solid[0]&&d[i+1]===solid[1]&&d[i+2]===solid[2];
          if(red&&runStart<0)runStart=x;
          if(!red&&runStart>=0){
            if(Math.abs(x-runStart-180)<=2){__probe.scrollOffset=1074-runStart;break;}
            if(Math.abs(x-runStart-288)<=2&&runStart>20){__probe.scrollOffset=1290-runStart;break;}
            runStart=-1;
          }
        }
        if(__probe.scrollOffset>=580&&__probe.scrollOffset<1578){
          let start=-1;
          for(let x=0;x<960;x++){
            const i=(372*960+x)*4;
            const red=d[i]===solid[0]&&d[i+1]===solid[1]&&d[i+2]===solid[2];
            if(red&&start<0)start=x;
            if(!red&&start>=0){
              if(Math.abs(x-start-288)<=2){__probe.scrollOffset=1290-start;break;}
              start=-1;
            }
          }
        }
        if(__probe.scrollOffset>=1290&&__probe.scrollOffset<1578){
          let end=0;
          for(let x=0;x<288;x++){
            const i=(372*960+x)*4;
            if(d[i]===solid[0]&&d[i+1]===solid[1]&&d[i+2]===solid[2])end=x+1;
            else break;
          }
          if(end>0&&end<288)__probe.scrollOffset=1578-end;
        }
      }
      if(__probe.scrollOffset>=1290&&__probe.scrollOffset<2154){
        let beamEnd=0;
        for(let x=0;x<960;x++){
          const i=(120*960+x)*4;
          if(d[i]===solid[0]&&d[i+1]===solid[1]&&d[i+2]===solid[2])beamEnd=x+1;
          else break;
        }
        if(beamEnd>0&&beamEnd<960)__probe.scrollOffset=2154-beamEnd;
      }
      for(const anchor of ${JSON.stringify(options.scrollAnchors||[])}){
        const runs=[];let start=-1;
        for(let x=0;x<=960;x++){
          const i=(anchor.y*960+x)*4;
          const red=x<960&&d[i]===solid[0]&&d[i+1]===solid[1]&&d[i+2]===solid[2];
          if(red&&start<0)start=x;
          if(!red&&start>=0){runs.push([start,x]);start=-1;}
        }
        const run=runs.find(q=>Math.abs(q[1]-q[0]-(anchor.worldEnd-anchor.worldStart))<=2)||
          runs.find(q=>q[0]===0&&q[1]>100&&q[1]<960);
        if(run)__probe.scrollOffset=run[0]===0?anchor.worldEnd-run[1]:anchor.worldStart-run[0];
      }
      __probe.previousPixels=d;
    }
    const ceiling=[264,480,708].map(x=>{
      let bottom=-1;for(let y=60;y<430;y++){const i=(y*960+x)*4;if(d[i]===solid[0]&&d[i+1]===solid[1]&&d[i+2]===solid[2])bottom=y;else if(bottom>=0)break;}return bottom;
    });
    const roofBox=${JSON.stringify(options.roofBox||null)};
    let roofPixels=null;
    if(roofBox){
      roofPixels=0;
      const left=Math.round(roofBox[0]-__probe.scrollOffset);
      for(let y=roofBox[1]+2;y<roofBox[1]+roofBox[3];y++)
        for(let x=Math.max(0,left);x<Math.min(960,left+roofBox[2]);x++){
          const i=(y*960+x)*4;
          if(d[i]===solid[0]&&d[i+1]===solid[1]&&d[i+2]===solid[2])roofPixels++;
        }
    }
    const doorBox=${JSON.stringify(options.doorBox||[858,396,36,36])};let grey=0;
    for(let y=doorBox[1];y<doorBox[1]+doorBox[3];y++)for(let x=doorBox[0];x<doorBox[0]+doorBox[2];x++){
      const i=(y*960+x)*4;if(d[i]>140&&d[i]<240&&d[i]===d[i+1]&&d[i]===d[i+2])grey++;
    }
    const row={at:performance.now()-__probe.start,label,actor:r<0?null:{x:l,y:t,w:r-l+1,h:b-t+1},scrollOffset:__probe.scrollOffset,worldX:r<0?null:l+__probe.scrollOffset,ceiling,roofPixels,doorVisible:grey>=20};
    if(actorObservation){
      row.actors=actorObservation.actors;row.actorFragments=actorObservation.fragments;
    }
    if(${!!options.trackRoof}){
      const runs=[];let start=-1;
      for(let x=0;x<=960;x++){
        const i=(30*960+x)*4;
        const red=x<960&&d[i]===solid[0]&&d[i+1]===solid[1]&&d[i+2]===solid[2];
        if(red&&start<0)start=x;
        if(!red&&start>=0){runs.push([start,x]);start=-1;}
      }
      row.roofRuns=runs;
    }
    __probe.records.push(row);
    if(label)__probe.images.push({label,png:c.toDataURL('image/png')});
    return row;
  };
  let ready=0;
  for(let i=0;i<180;i++){
    await new Promise(requestAnimationFrame);
    const q=__probe.read(null);
    ready=q.actor&&q.actor.w>=8&&q.actor.w<=24&&q.actor.h>=23&&q.actor.h<=35?ready+1:0;
    if(ready>=3){__probe.read('entry');break;}
  }
})()`);
const held=new Set(),keyCodes={ArrowRight:39,ArrowLeft:37,ArrowUp:38,Space:32};
const send=async(key,down)=>{
  if(held.has(key)===down)return;
  await evaluate('window.__pokiSourceInputGate.allow='+JSON.stringify({code:key,type:down?'keydown':'keyup'}));
  await p.cdp('Input.dispatchKeyEvent',{type:down?'keyDown':'keyUp',key:key==='Space'?' ':key,code:key,
    windowsVirtualKeyCode:keyCodes[key],nativeVirtualKeyCode:keyCodes[key]});
  if(down)held.add(key);else held.delete(key);
};
const phases=[];
const finishedGroups=new Set();
try{
  for(const [index,phase]of options.phases.entries()){
    if(phase.group&&finishedGroups.has(phase.group))continue;
    for(const key of [...held])if(!(phase.keys||[]).includes(key))await send(key,false);
    for(const key of phase.keys||[])await send(key,true);
    const outcome=await evaluate(`(async()=>{
      const phase=${JSON.stringify(phase)},index=${index},start=performance.now();let lastCapture=0,absent=0;
      const motion=[];let sampledFrames=0;
      while(performance.now()-start<(phase.duration||8000)){
        if((phase.sampleMs||80)>1)await new Promise(resolve=>setTimeout(resolve,phase.sampleMs||80));
        await new Promise(requestAnimationFrame);
        sampledFrames++;
        const age=performance.now()-start,q=__probe.read(age-lastCapture>=${options.captureMs||600}?'phase-'+index+'-'+Math.round(age):null);
        if(q.invalidFrame)continue;
        if(q.label)lastCapture=age;
        const alive=q.actor&&q.actor.w<=24&&q.actor.h<=35;
        if(alive){
          motion.push({at:age,feet:q.actor.y+q.actor.h});
          while(motion.length>1&&motion[1].at<age-130)motion.shift();
        }
        const rising=alive&&motion.length>1&&age-motion[0].at>=90&&
          q.actor.y+q.actor.h<motion[0].feet-3;
        const falling=alive&&motion.length>1&&age-motion[0].at>=90&&
          q.actor.y+q.actor.h>motion[0].feet+3;
        if(q.actor&&q.actor.w>40)return {...q,reason:'dead'};
        if(!alive){
          if(phase.allowMissing&&!q.actor&&q.doorVisible)continue;
          if(!absent)absent=age;if(age-absent>650)return {...q,reason:'absent'};
        }
        else if((phase.untilFrames&&sampledFrames>=phase.untilFrames)||
            (phase.untilDoorVisible&&q.doorVisible)||
            (phase.untilStanding&&q.actor.w<=14&&q.actor.h===29)||
            (phase.untilRoofClear&&q.roofPixels===0)||
            (phase.untilY&&(!phase.untilY.motion||
              phase.untilY.motion==='rising'&&rising||
              phase.untilY.motion==='falling'&&falling)&&
              (phase.untilY.compare==='gte'?q.actor.y>=phase.untilY.to:q.actor.y<=phase.untilY.to))||
            (phase.untilWorldX!==undefined&&(phase.keys?.includes('ArrowLeft')?q.worldX<=phase.untilWorldX:q.worldX>=phase.untilWorldX))||
            (phase.untilX!==undefined&&(phase.keys?.includes('ArrowLeft')?q.actor.x<=phase.untilX:q.actor.x>=phase.untilX))){
          __probe.read('target-'+index);return {...q,reason:'target'};
        }
      }
      return {...__probe.read('phase-end-'+index),reason:'duration'};
    })()`);
    phases.push(outcome);
    if(outcome.reason==='absent'||outcome.reason==='dead')break;
    if(options.requireTargets&&outcome.reason==='duration'&&
      Object.keys(phase).some(key=>key.startsWith('until')))break;
    if(phase.group&&outcome.reason==='target')finishedGroups.add(phase.group);
    if(phase.stopOnTarget&&outcome.reason==='target')break;
  }
}finally{
  for(const key of [...held])await send(key,false);
}
const result=await evaluate(`(()=>{
  window.removeEventListener('keydown',__probeListener,true);window.removeEventListener('keyup',__probeListener,true);
  return {records:__probe.records,images:__probe.images,audit:__probe.audit,inputGateLog:window.__pokiSourceInputGate.log};
})()`);
result.options=options;result.phases=phases;result.method='Ordinary native keyboard; visible canvas pixels only; ordinary DOM R reset when requested.';
const dir=options.outputDirectory||research+'poki-live/third-seventh-door/';
await fs.mkdir(dir,{recursive:true});
for(const [i,image]of result.images.entries()){
  image.file=options.tag+'-'+i+'-'+image.label+'.png';
  await fs.writeFile(dir+image.file,Buffer.from(image.png.split(',')[1],'base64'));delete image.png;
}
await fs.writeFile(dir+options.tag+'.json',JSON.stringify(result,null,2));
console.log({phases,audit:result.audit,
  records:result.records.filter(r=>r.label).slice(-5),imageCount:result.images.length});
if(options.screenshot!==false)console.log(await p.screenshot({path:dir+options.tag+'-postcondition.png'}));
if(options.pauseAtEnd){
  await evaluate('window.__pokiSourceInputGate?.restore()');
  await p.mouse.move(241,50,{label:'pause source after native trial'});
  await p.mouse.down();
  await evaluate('(async()=>{for(let i=0;i<6;i++)await new Promise(requestAnimationFrame)})()');
  await p.mouse.up();
  const png=await evaluate(`(async()=>{
    for(let i=0;i<10;i++)await new Promise(requestAnimationFrame);
    const c=document.createElement('canvas');c.width=960;c.height=540;
    c.getContext('2d').drawImage(document.querySelector('canvas'),0,0,960,540);
    return c.toDataURL('image/png');
  })()`);
  await fs.writeFile(dir+options.tag+'-paused.png',Buffer.from(png.split(',')[1],'base64'));
  await evaluate(await fs.readFile(research+'poki-source-input-gate.js','utf8'));
  console.log({pausedImage:dir+options.tag+'-paused.png'});
}
return {phases,result};
