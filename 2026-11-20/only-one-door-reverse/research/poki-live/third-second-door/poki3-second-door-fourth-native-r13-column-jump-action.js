if(state==='start'){
  release();window.__fourthStageTerrain='';capture('entry');mark('gap-forward');
}
const signature=JSON.stringify(rowMasks.filter(r=>r.y>=180));
if(signature!==window.__fourthStageTerrain&&state!=='gap-result-wait'){
  window.__fourthStageTerrain=signature;capture('terrain-changed');
}
if(state==='gap-forward'&&pl&&pl.w<=45){
  send('right',true);send('left',false);send('jump',false);
  if(options.routeMode==='walk'||options.routeMode==='walkjump'){
    const ranges=rowMasks.find(r=>r.y===360)?.ranges||[];
    const index=ranges.findIndex((r,i)=>i<ranges.length-1&&
      r[1]>pl.x&&r[1]<pl.x+24);
    if(index>=0){
      window.__fourthGapWait={left:ranges[index][1],right:ranges[index+1][0]};
      const overhead=rowMasks.some(r=>[144,216].includes(r.y)&&
        r.ranges.some(a=>a[0]<=pl.x+12&&a[1]>=pl.x));
      if(options.routeMode==='walkjump'&&ranges[index][1]>=300&&overhead){
        send('jump',true);capture('ceiling-limited-jump');mark('gap-jump');
      }else{
        release();capture('wait-next-gap');mark('gap-edge-wait');
      }
    }
    if(options.routeMode==='walkjump'&&state==='gap-forward'&&
      pl.x>=516&&pl.x<540&&pl.y>=330){
      send('jump',true);capture('moving-column-jump');mark('gap-jump');
    }
  }
  if(options.routeMode==='wait'&&pl.x>=150&&pl.x<174){
    release();capture('first-edge-wait');mark('gap-first-wait');
  }
  if(!['straight','walk','walkjump'].includes(options.routeMode)){
    const floorRanges=rowMasks.find(r=>r.y===360)?.ranges||[];
    const gap=floorRanges.slice(0,-1).some((r,i)=>r[1]>pl.x&&
      r[1]<pl.x+(options.routeMode==='late'?18:42)&&
      floorRanges[i+1][0]>r[1]);
    const column=pl.x>=465&&pl.x<495;
    const firstEdge=options.routeMode==='edge'&&pl.x>=168&&pl.x<180;
    const readyGap=options.routeMode==='wait'&&pl.x<210?false:
      options.routeMode==='edge'&&pl.x<210?firstEdge:gap;
    if(state==='gap-forward'&&(readyGap||column)&&pl.y>=330){
      send('jump',true);capture(column?'column-jump':'shaft-jump');mark('gap-jump');
    }
  }
  if(pl.y>390){release();capture('dropped');mark('gap-fall-watch');}
}
if(state==='gap-edge-wait'){
  release();
  const gap=window.__fourthGapWait;
  const closed=(rowMasks.find(r=>r.y===360)?.ranges||[]).some(r=>
    r[0]<=gap.left&&r[1]>=gap.right);
  if(closed){capture('gap-closed');mark('gap-forward');}
}
if(state==='gap-first-wait'&&stateAge()>1800){
  send('right',true);send('jump',true);capture('waited-first-jump');mark('gap-jump');
}
if(state==='gap-jump'&&pl&&pl.w<=45){
  send('right',true);send('left',false);
  send('jump',stateAge()<(options.routeMode==='tap'?35:450));
  const previousPlayer=records.at(-2)?.player;
  if(pl.y>=330&&stateAge()>350||
    options.routeMode==='walkjump'&&pl.y>=290&&pl.y<=304&&stateAge()>250&&
      previousPlayer&&previousPlayer.y<=pl.y){
    send('jump',false);mark('gap-forward');
  }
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
