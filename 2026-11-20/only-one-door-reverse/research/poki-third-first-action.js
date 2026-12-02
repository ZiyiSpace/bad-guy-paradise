if(state==='start'){release();capture('entry');mark(pl&&pl.y>=350?'gap-bottom':'gap-top');}
if(pl&&pl.w<=45&&pl.h>=18&&pl.h<=45){
  const lane=state.startsWith('gap-top')?'top':state.startsWith('gap-middle')?'middle':'bottom';
  const foot=lane==='top'?108:lane==='middle'?252:(options.bottomFoot||396);
  const toRight=lane==='top'?options.topDirection!=='left':lane!=='middle';
  const jumpAhead=lane==='bottom'?55:70;
  const gearRange=r=>r[1]-r[0]>=3&&r[1]-r[0]<=60&&r[0]>102&&r[1]<858&&
    ![[789,816],[786,789],[816,822]].some(d=>d[0]===r[0]&&d[1]===r[1]);
  const danger=rowMasks.find(r=>r.y===foot-12)?.ranges.some(r=>
    gearRange(r)&&
    (toRight?r[0]>pl.x+12&&r[0]<pl.x+jumpAhead:r[1]<pl.x&&r[1]>pl.x-jumpAhead));
  const highDanger=rowMasks.find(r=>r.y===foot-36)?.ranges.some(r=>
    gearRange(r)&&
    (toRight?r[0]>pl.x+12&&r[0]<pl.x+70:r[1]<pl.x&&r[1]>pl.x-70));
  const nearby=y=>rowMasks.find(r=>r.y===y)?.ranges.some(r=>
    gearRange(r)&&
    (toRight?r[0]>pl.x&&r[0]<pl.x+140:r[1]<pl.x&&r[1]>pl.x-140));
  if(state==='gap-'+lane+'-wait'){
    const candidates=[foot-90,foot-72,foot-36,foot-12].flatMap(y=>
      (rowMasks.find(r=>r.y===y)?.ranges||[]).filter(r=>
        gearRange(r)&&
        (toRight?r[0]>pl.x&&r[0]<pl.x+140:r[1]<pl.x+20&&r[1]>pl.x-140)))
      .map(r=>(r[0]+r[1])/2).sort((a,b)=>Math.abs(a-pl.x)-Math.abs(b-pl.x));
    send('jump',false);
    if(candidates.length)steer(candidates[0]+(toRight?-84:72));
    else release();
    const clear=lane==='middle'
      ?!nearby(foot-72)&&!nearby(foot-36)&&!nearby(foot-12)&&nearby(foot-90)
      :!nearby(foot-36)&&!nearby(foot-12)&&nearby(foot-72);
    if(clear){
      release();capture(lane+'-gear-high-clear');mark('gap-'+lane);
    }
  }else if(state==='gap-'+lane&&highDanger&&!danger){
    release();capture(lane+'-gear-high-wait');mark('gap-'+lane+'-wait');
  }else
  if(state==='gap-top'||state==='gap-top-jump'){
    send('right',toRight);send('left',!toRight);
    if(state==='gap-top'&&danger){send('jump',true);capture('top-gear-jump');mark('gap-top-jump');}
    if(state==='gap-top-jump'){
      send('jump',stateAge()<150);
      if(stateAge()>300&&pl.y>=foot-33)mark('gap-top');
    }
    if(state==='gap-top'&&toRight&&pl.x>=507&&pl.x<645){
      send('jump',true);capture('top-hidden-gear-jump');mark('gap-top-jump');
    }
    if(options.thirdLadder&&pl.y>=150){release();capture('ladder-descent');mark('gap-ladder');}
    else if(pl.y>=210){release();capture('middle-landing');mark('gap-middle');}
  }else if(state==='gap-middle'||state==='gap-middle-jump'){
    send('left',true);send('right',false);
    if(state==='gap-middle'&&danger){send('jump',true);capture('middle-gear-jump');mark('gap-middle-jump');}
    if(state==='gap-middle-jump'){
      send('jump',stateAge()<150);
      if(stateAge()>300&&pl.y>=foot-33)mark('gap-middle');
    }
    if(state==='gap-middle'&&pl.x<=645&&pl.x>=625&&!nearby(foot-72)&&!nearby(foot-54)){
      send('jump',true);capture('middle-hidden-gear-jump');mark('gap-middle-jump');
    }
    if(pl.y>=350){release();capture('bottom-landing');mark('gap-bottom');}
  }else if(state==='gap-bottom'||state==='gap-bottom-jump'){
    send('right',true);send('left',false);
    if(state==='gap-bottom'&&danger){send('jump',true);capture('bottom-gear-jump');mark('gap-bottom-jump');}
    if(state==='gap-bottom-jump'){
      send('jump',stateAge()<150);
      if(stateAge()>300&&pl.y>=foot-33){
        mark('gap-bottom');
        if(danger){send('jump',true);capture('bottom-linked-jump');mark('gap-bottom-jump');}
      }
    }
    if(door&&pl.x>=door.x-10){release();capture('door-contact');mark('gap-door-wait');}
  }else if(state==='gap-ladder'){
    steer(122);
    if(pl.y>=foot-40){release();capture('bottom-landing');mark('gap-bottom');}
  }else if(state==='gap-door-wait'){
    release();if(stateAge()>800){capture('door-result');stop=true;}
  }
}
if(pl&&pl.w>45){release();capture('death-particles');stop=true;}
if(!pl&&state.startsWith('gap-bottom')&&door&&records.length>1&&
  records.at(-2).player?.x>=door.x-30){release();capture('door-entry-animation');mark('gap-door-wait');}
if(state==='gap-door-wait'&&stateAge()>1400){release();capture('door-result');stop=true;}
if(!pl&&state!=='gap-door-wait'&&stateAge()>1000){release();capture('death-or-transition');stop=true;}
