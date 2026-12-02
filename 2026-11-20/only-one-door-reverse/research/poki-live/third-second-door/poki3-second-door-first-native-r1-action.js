if(state==='start'){
  release();window.__secondDoorTerrain='';capture('entry');mark('gap-forward');
}
const signature=JSON.stringify(rowMasks.filter(r=>r.y>=288));
if(signature!==window.__secondDoorTerrain){
  window.__secondDoorTerrain=signature;capture('terrain-changed');
}
if(state==='gap-forward'&&pl&&pl.w<=45){
  send('right',true);send('left',false);send('jump',false);
  if(pl.y>390){release();capture('dropped');mark('gap-fall-watch');}
}
if(state==='gap-fall-watch'&&stateAge()>1200){release();capture('fall-result');stop=true;}
if(pl&&pl.w>45){release();capture('death-particles');stop=true;}
if(!pl&&stateAge()>600){release();capture('actor-absent');stop=true;}
