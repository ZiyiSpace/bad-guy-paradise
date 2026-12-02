if(count===1){capture('second-entry');mark('left-approach');}
if(progress[2]){release();capture('third-entry');mark('successor');stop=true;}
else if(!pl||pl.w>60){release();capture('actor-lost');mark('actor-lost');stop=true;}
else if(state==='left-approach'){
  send('left',true);
  if(pl.x<=540){send('jump',true);capture('first-jump');mark('cross-center');}
}else if(state==='cross-center'){
  if(pl.x<=450){release();capture('left-of-center');mark('landing');}
}else if(state==='landing'){
  if(pl.y>=255&&stateAge()>100){release();capture('landed');mark('landed');stop=true;}
}
if(!stop&&options.directDomKeys&&held.has('left'))send('left',true);
