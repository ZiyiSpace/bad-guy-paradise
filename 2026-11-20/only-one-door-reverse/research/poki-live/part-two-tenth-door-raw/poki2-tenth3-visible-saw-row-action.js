const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
const targets=[[90,144],[126,180],[162,216],[198,252]];
if(state==='start'){
  capture('entry');options.step=0;
  if(options.skipRetry){send('jump',true);mark('steps');}
  else{send('retry',true);mark('reset');}
}
if(state==='reset'&&stateAge()>160){send('retry',false);mark('ready');}
if(state==='ready'&&stateAge()>1000&&actor&&pl.x<66&&pl.y>=105&&pl.y<=114){
  capture('reset-entry');send('jump',true);mark('steps');
}
if(state==='ready'&&stateAge()>1500&&!actor&&(!options.enterTime||performance.now()-options.enterTime>1200)){
  options.entered=true;options.enterTime=performance.now();send('enter',true);
}
if(options.entered&&performance.now()-options.enterTime>180)send('enter',false);
if(state==='steps'){
  const [x,y]=targets[options.step];steer(x);send('jump',stateAge()<160);
  const landed=actor&&Math.abs(pl.x-x)<=9&&pl.y>=y&&pl.y<=y+6&&stateAge()>260;
  options.stable=landed?(options.stable||0)+1:0;
  if(options.stable>=1){capture('step-'+options.step);release();mark('step-settle');}
}
if(state==='step-settle'&&stateAge()>35){
  options.step++;options.stable=0;
  if(options.step>=targets.length){send('right',true);mark('saw-run');}
  else{send('jump',true);mark('steps');}
}
if(state==='saw-run'&&actor){
  const bands=rowMasks.find(r=>r.y===264)?.ranges||[];
  const visibleSaws=bands.filter(r=>r[1]-r[0]<=48&&r[0]>174).map(r=>({x:(r[0]+r[1])/2}));
  const s=visibleSaws.find(s=>s.x>pl.x+8);
  if(s){
    const toward=options.lastSawX!==undefined&&s.x<options.lastSawX;
    options.lastSawX=s.x;
    records.at(-1).visibleSaw=s;
    if(s.x-pl.x<(toward?84:54)){
      send('jump',true);capture('saw-jump');mark('saw-air');
    }
  }
}
if(state==='saw-air'){
  send('jump',stateAge()<160);
  if(stateAge()>500&&actor&&pl.y>=249&&pl.y<=258){mark('saw-run');}
}
if(['saw-run','saw-air'].includes(state)&&actor&&pl.x>=870){
  send('right',false);mark('right-rise');
}
if(state==='right-rise'){
  steer(882);
  if(actor&&pl.y<=114){send('right',false);send('left',true);mark('door-left');capture('right-rise');}
}
if(progress[3]){release();mark('next-room');capture(state);stop=true;}
if(!['start','reset','ready'].includes(state)&&pl&&pl.w>60){
  release();mark('death-animation');capture(state);stop=true;
}
if(!stop&&!['reset','ready'].includes(state)){
  for(const name of ['left','right'])if(held.has(name)){held.delete(name);send(name,true);}
}
