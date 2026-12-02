if(state==='start'){
  release();capture('entry');window.__secondStageTerrain='';mark('gap-forward');
}
const floorSignature=JSON.stringify(rowMasks.filter(r=>r.y>=360));
if(floorSignature!==window.__secondStageTerrain){
  window.__secondStageTerrain=floorSignature;capture('floor-changed');
}
if(state==='gap-forward'&&pl&&pl.w<=45){
  send('right',true);send('left',false);send('jump',false);
  if(pl.y>390){release();capture('dropped');mark('gap-fall-watch');}
}
if((!pl||pl.w>45)&&state!=='gap-result-wait'){
  release();capture('result-start');mark('gap-result-wait');
}
if(state==='gap-result-wait'&&stateAge()>1600){release();capture('result-settled');stop=true;}
if(state==='gap-fall-watch'&&stateAge()>1800){release();capture('fall-settled');stop=true;}
