const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
if(state==='start'){
  if(options.continueRoute){capture('continuation-entry');send('left',true);mark('walk-left');}
  else if(options.skipRetry){capture('stable-entry');mark('ready');}
  else{send('retry',true);mark('reset');}
}
if(state==='reset'&&stateAge()>160){send('retry',false);mark('ready');}
if(state==='ready'&&stateAge()>1000&&actor&&pl.x>=750&&pl.x<=800&&pl.y>=249&&pl.y<=258){
  capture('entry');send('left',true);mark('walk-left');
}
if(state==='ready'&&stateAge()>1500&&!actor&&(!options.enterTime||performance.now()-options.enterTime>1200)){
  options.enterTime=performance.now();send('enter',true);
}
if(options.enterTime&&performance.now()-options.enterTime>180)send('enter',false);
if(state==='walk-left'){
  if(actor){options.lastActor=pl;if(door)options.lastDoor=door;}
  if(actor&&pl.x<=345&&!options.finalPassed){
    options.finalHold=true;steer(336);
  }
  const bands=rowMasks.find(r=>r.y===264)?.ranges||[];
  const visibleSaws=bands.filter(r=>r[1]-r[0]>=9&&r[1]-r[0]<=48)
    .map(r=>({x:(r[0]+r[1])/2}))
    .filter(s=>!door||s.x<door.x-9||s.x>door.x+door.w+9);
  const saw=visibleSaws.find(s=>actor&&Math.abs(s.x-pl.x)<(pl.x<340?66:130));
  const closing=saw&&options.lastSawX!==undefined&&
    ((saw.x>options.lastSawX&&saw.x<pl.x)||(saw.x<options.lastSawX&&saw.x>pl.x));
  if(visibleSaws[0])options.lastSawX=visibleSaws[0].x;
  if(saw&&actor&&pl.y<=258&&closing){
    send('jump',true);capture('fast-saw-jump');mark('saw-air');
  }
  if(!actor&&options.lastActor&&options.lastDoor&&Math.abs(options.lastActor.x-options.lastDoor.x)<45){
    release();capture('door-contact');mark('transition-wait');
  }
}
if(state==='saw-air'){
  send('jump',stateAge()<300);
  if(actor&&pl.y>=249&&pl.y<=258&&stateAge()>500){
    if(options.finalHold){options.finalPassed=true;send('right',false);send('left',true);}
    capture('fast-saw-cleared');mark('walk-left');
  }
}
if(progress[4]){release();mark('next-room');capture(state);stop=true;}
if(['walk-left','saw-air'].includes(state)&&pl&&pl.w>60){
  release();mark('death-animation');capture(state);stop=true;
}
if(state==='transition-wait'&&stateAge()>5500){capture('pending-result');stop=true;}
if(!stop&&['walk-left','saw-air'].includes(state)&&held.has('left')){held.delete('left');send('left',true);}
