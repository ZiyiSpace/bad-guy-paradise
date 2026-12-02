if(count===1){capture('second-spawn');mark('approach');}
if(progress[2]){release();capture('third-entry');mark('successor');stop=true;}
else if(!pl||pl.w>60){release();capture('actor-lost');mark('actor-lost');stop=true;}
else if(state==='approach'){
  send('left',true);
  if(pl.x<=540){send('jump',true);capture('mountain-reveal');mark('mountain-rising');}
}else if(state==='mountain-rising'){
  if(stateAge()>180)send('jump',false);
  if(stateAge()>1900&&pl.y>=130&&pl.y<=140){
    release();capture('beside-peak');mark('peak-prepare');
  }
}else if(state==='peak-prepare'){
  if(stateAge()>120){send('left',true);send('jump',true);mark('peak-jump');}
}else if(state==='peak-jump'){
  if(stateAge()>180)send('jump',false);
  if(pl.x<=456){release();capture('above-left-step');mark('left-step-land');}
}else if(state==='left-step-land'){
  if(pl.y>=132&&stateAge()>250){send('left',true);capture('left-downhill');mark('downhill');}
}else if(state==='downhill'){
  send('left',true);
  if(pl.x<=336){release();capture('mountain-toe');mark('toe-land');}
}else if(state==='toe-land'){
  if(pl.y>=237&&stateAge()>350){
    send('left',true);send('jump',true);capture('toe-jump');mark('toe-jump');
  }
}else if(state==='toe-jump'){
  if(stateAge()>180)send('jump',false);
  if(pl.x<=246){capture('clear-toe');mark('door');}
}else if(state==='door'){send('left',true);}
if(!stop&&options.directDomKeys&&held.has('left'))send('left',true);
