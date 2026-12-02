if(count===1){capture('mountain-entry');send('left',true);send('jump',true);mark('peak-jump');}
if(progress[2]){release();capture('third-entry');mark('successor');stop=true;}
else if(!pl||pl.w>60){release();capture('actor-lost');mark('actor-lost');stop=true;}
else if(state==='peak-jump'){
  if(pl.x<=450){send('jump',false);capture('crossed-peak');mark('left-downhill');}
}else if(state==='left-downhill'){
  send('left',true);
}
if(!stop&&options.directDomKeys&&held.has('left'))send('left',true);
