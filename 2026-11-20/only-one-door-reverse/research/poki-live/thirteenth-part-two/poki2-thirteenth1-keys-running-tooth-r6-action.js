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
  if(pl.x>=300){release();capture('after-second');mark('second-land');}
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
  if(pl.x>=828){send('jump',true);capture('door-jump');mark('door-jump');}
}else if(state==='door-jump'){
  if(pl.x>=888){capture('door-contact');mark('door-contact');}
}
