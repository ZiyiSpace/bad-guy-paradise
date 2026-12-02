if(state==='start'){
  release();capture('entry');window.__secondStageTerrain='';
  send('jump',true);send('right',true);mark('gap-jump');
}
const floorSignature=JSON.stringify(rowMasks.filter(r=>r.y>=360));
if(floorSignature!==window.__secondStageTerrain&&state!=='gap-result-wait'){
  window.__secondStageTerrain=floorSignature;capture('floor-changed');
}
if(state==='gap-forward'&&pl&&pl.w<=45){
  send('right',true);send('left',false);send('jump',false);
  const floorRanges=rowMasks.find(r=>r.y===360)?.ranges||[];
  const gap=floorRanges.slice(0,-1).some((r,i)=>r[1]>pl.x+3&&r[1]<pl.x+45&&
    floorRanges[i+1][0]>r[1]);
  const sinkingEdge=pl.x>=594&&pl.x<624&&pl.y<345;
  if((gap&&pl.y>=330)||sinkingEdge){
    send('jump',true);capture(sinkingEdge?'sinking-floor-jump':'next-shaft-jump');mark('gap-jump');
  }
  if(pl.y>390){release();capture('dropped');mark('gap-fall-watch');}
}
if(state==='gap-jump'&&pl&&pl.w<=45){
  send('right',true);send('left',false);send('jump',stateAge()<450);
  if(pl.y>=330&&stateAge()>350){send('jump',false);mark('gap-forward');}
}
if((!pl||pl.w>45)&&state!=='gap-result-wait'){
  release();capture('result-start');mark('gap-result-wait');
}
if(state==='gap-result-wait'&&stateAge()>1600){release();capture('result-settled');stop=true;}
if(state==='gap-fall-watch'&&stateAge()>1800){release();capture('fall-settled');stop=true;}
