if(state==='start'){
  release();window.__thirdStageTerrain='';capture('entry');mark('gap-forward');
}
const signature=JSON.stringify(rowMasks.filter(r=>r.y>=288));
if(signature!==window.__thirdStageTerrain&&state!=='gap-result-wait'){
  window.__thirdStageTerrain=signature;capture('terrain-changed');
}
if(state==='gap-forward'&&pl&&pl.w<=45){
  send('left',true);send('right',false);send('jump',false);
  if(options.routeMode!=='straight'){
    const floorRanges=rowMasks.find(r=>r.y===360)?.ranges||[];
    const gap=floorRanges.slice(0,-1).some((r,i)=>r[1]<pl.x&&r[1]>pl.x-60&&
      floorRanges[i+1][0]>r[1]);
    const finalJump=options.routeMode==='final-hop'&&pl.x<=228&&pl.x>192;
    if((gap||finalJump)&&pl.y>=330){
      send('jump',true);capture('shaft-jump');mark('gap-jump');
    }
  }
  if(pl.y>390){release();capture('dropped');mark('gap-fall-watch');}
}
if(state==='gap-jump'&&pl&&pl.w<=45){
  send('left',true);send('right',false);send('jump',stateAge()<450);
  if(pl.y>=330&&stateAge()>350){send('jump',false);mark('gap-forward');}
}
if((!pl||pl.w>45)&&state!=='gap-result-wait'){
  release();capture('result-start');mark('gap-result-wait');
}
if(state==='gap-result-wait'&&stateAge()>1800){
  release();capture('result-settled');stop=true;
}
if(state==='gap-fall-watch'&&stateAge()>1500){
  release();capture('fall-settled');stop=true;
}
