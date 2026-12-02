if(count===1){capture('entry');mark('walk');}
if(progress[1]){release();capture('successor');mark('successor');stop=true;}
else if(!pl||pl.w>60){release();capture('actor-lost');mark('actor-lost');stop=true;}
else if(state==='walk'){
  send('right',true);
  if(pl.x>=132){send('jump',true);capture('jump-first');mark('first-jump');}
}else if(state==='first-jump'){
  if(pl.x>=216){release();capture('between-teeth');mark('first-land');}
}else if(state==='first-land'){
  if(pl.y>=255){send('right',true);send('jump',true);capture('jump-second');mark('second-jump');}
}else if(state==='second-jump'){
  if(pl.x>=288){release();capture('after-second');mark('second-land');}
}else if(state==='second-land'){
  if(pl.y>=258&&stateAge()>80){
    send('right',true);send('jump',true);capture('jump-third');mark('third-jump');
  }
}else if(state==='third-jump'){
  if(pl.x>=366){send('jump',false);capture('third-release');mark('third-descending');}
}else if(state==='third-descending'){
  if(pl.y>=258){send('right',false);send('jump',true);capture('moving-tooth-dodge');mark('moving-dodge');}
}else if(state==='moving-dodge'){
  if(stateAge()>650&&pl.y>=258){send('jump',false);send('right',true);capture('moving-tooth-ahead');mark('door-walk');}
}else if(state==='door-walk'){
  if(pl.x>=444){send('right',false);send('jump',true);capture('second-running-dodge');mark('second-moving-dodge');}
}else if(state==='second-moving-dodge'){
  if(stateAge()>900&&pl.y>=258){send('jump',false);capture('second-moving-ahead');mark('block-prepare');}
}else if(state==='block-prepare'){
  send('right',true);
  if(pl.x>=468){send('jump',true);mark('block-jump');}
}else if(state==='block-jump'){
  if(pl.x>=504){release();capture('on-block');mark('block-land');}
}else if(state==='block-land'){
  if(stateAge()>250){send('right',true);send('jump',true);capture('leave-block');mark('leave-block');}
}else if(state==='leave-block'){
  if(pl.x>=618){send('jump',false);capture('past-block');mark('final-walk');}
}else if(state==='final-walk'){
  send('right',true);
  if(pl.x>=882){capture('door-contact');mark('door-contact');}
}else if(state==='door-jump'){
  if(pl.x>=888){capture('door-contact');mark('door-contact');}
}
if(!stop&&options.directDomKeys&&held.has('right'))send('right',true);
if(!stop&&options.directDomKeys&&held.has('jump')&&stateAge()<180&&pl&&pl.y>=255){
  for(const type of ['keyup','keydown'])
    window.dispatchEvent(new KeyboardEvent(type,{code:'ArrowUp',key:'ArrowUp',
      keyCode:38,which:38,bubbles:true}));
}
