const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
const roofTargets=[228,480,696,912],portalTargets=[156,372,768],lowerTargets=[318,570,822];
if(state==='start'){
  capture('initial');
  if(options.resumeRoof!==undefined){options.roofIndex=options.resumeRoof;mark('roof-settle');}
  else{options.roofIndex=0;send('retry',true);mark('reset');}
}
if(state==='reset'&&stateAge()>180){send('retry',false);mark('ready');}
if(state==='ready'&&stateAge()>1800&&(!options.enterTime||performance.now()-options.enterTime>1200)&&(!actor||pl.y<300)){
  options.enterTime=performance.now();send('enter',true);
}
if(options.enterTime&&performance.now()-options.enterTime>180)send('enter',false);
if(state==='ready'&&stateAge()>1000&&actor&&pl.x>=72&&pl.x<=90&&pl.y>=321&&pl.y<=330){
  capture('stable-spawn');send('jump',true);mark('roof');
}
if(state==='roof'&&actor)options.lastRoofActor=pl;
if(state==='roof'&&options.roofIndex===3&&!actor&&options.lastRoofActor?.x>875){
  release();capture('exit-contact');mark('exit-wait');
}
if(state==='roof'){
  const expected=roofTargets[options.roofIndex];
  const roof=(rowMasks.find(r=>r.y===105)?.ranges||[])
    .find(r=>r[1]-r[0]>=30&&r[1]-r[0]<=42&&Math.abs((r[0]+r[1])/2-expected)<75);
  const x=roof?(roof[0]+roof[1])/2:expected;
  steer(x);send('jump',stateAge()<160);
  const landed=actor&&Math.abs(pl.x-x)<=12&&pl.y>=105&&pl.y<=114&&stateAge()>650;
  options.roofStable=landed?(options.roofStable||0)+1:0;
  if(options.roofStable>=3){
    release();capture('roof-land-'+options.roofIndex);
    mark(options.roofIndex===3?'door':'roof-settle');
  }
}
if(state==='roof-settle'&&stateAge()>400){
  const center=portalTargets[options.roofIndex];
  const visible=(rowMasks.find(r=>r.y===90)?.ranges||[])
    .some(r=>r[0]<center+18&&r[1]>center-18);
  if(visible){capture('portal-visible-'+options.roofIndex);send('jump',true);mark('portal');}
}
if(state==='portal'){
  steer(portalTargets[options.roofIndex]);send('jump',stateAge()<160);
  if(!actor&&stateAge()>350){
    release();capture('warp-start-'+options.roofIndex);mark('warp-wait');
  }
}
if(state==='warp-wait'){
  release();
  const x=lowerTargets[options.roofIndex];
  if(actor&&Math.abs(pl.x-x)<=30&&pl.y>=321&&pl.y<=333){
    capture('warp-land-'+options.roofIndex);options.roofIndex++;options.roofStable=0;
    send('jump',true);mark('roof');
  }
  if(stateAge()>5000){capture('warp-pending');stop=true;}
}
if(state==='door'){
  steer(912);
  if(!actor){release();capture('exit-contact');mark('exit-wait');}
}
if(state==='exit-wait'&&stateAge()>4500){capture('after-exit');stop=true;}
if(actor&&(pl.y<10||pl.y>510)&&state!=='ready'){
  release();mark('fell');capture(state);stop=true;
}
if(['roof','roof-settle'].includes(state)&&pl&&pl.w>60){
  release();mark('death-animation');capture(state);stop=true;
}
if(!stop&&state!=='ready'){
  for(const name of ['left','right'])if(held.has(name)){held.delete(name);send(name,true);}
}
