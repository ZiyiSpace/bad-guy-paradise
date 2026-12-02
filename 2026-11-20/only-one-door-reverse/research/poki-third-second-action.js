if(state==='start'){
  release();window.__secondRungClear=0;window.__secondBottomClear=0;
  window.__secondBlockJump=false;
  window.__secondExitJump=false;window.__secondExitBlocked=false;
  capture('entry');mark('gap-initial-wait');
}
if(pl&&pl.w<=45&&pl.h>=18&&pl.h<=45){
  const gear=(r,y)=>r[1]-r[0]>=3&&r[1]-r[0]<=60&&r[0]>102&&r[1]<858&&
    !(r[0]===174&&r[1]===210)&&
    !(r[0]===498&&r[1]===534)&&
    !(y===252&&[[105,114],[117,123],[126,135]].some(d=>d[0]===r[0]&&d[1]===r[1]))&&
    !(y===288&&[[141,150],[153,159],[162,171]].some(d=>d[0]===r[0]&&d[1]===r[1]))&&
    !(state.startsWith('gap-bottom')&&[[789,816],[786,789],[816,822]].some(d=>d[0]===r[0]&&d[1]===r[1]));
  if(state==='gap-initial-wait'){
    release();
    const initial=y=>(rowMasks.find(r=>r.y===y)?.ranges||[]).some(r=>gear(r)&&r[0]>760&&r[1]<840);
    if(!initial(72)&&!initial(96)&&(initial(18)||initial(36))){
      capture('initial-gear-high-clear');mark('gap-initial-cross');
    }
  }else if(state==='gap-initial-cross'){
    send('left',true);send('right',false);send('jump',false);
    if(pl.x<755){capture('initial-gear-passed');mark('gap-top');}
  }else if(state==='gap-wave-wait'){
    release();
    const visible=[18,36,72,96,162,180,198,216,234,252,264,288,306,312]
      .flatMap(y=>rowMasks.find(r=>r.y===y)?.ranges||[])
      .filter(r=>gear(r)&&r[0]>210&&r[1]<850&&
        ![[789,816],[786,789],[816,822]].some(d=>d[0]===r[0]&&d[1]===r[1]));
    if(!visible.length&&stateAge()>3000){capture('gear-wave-cleared');mark('gap-top-cleared');}
  }else if(state==='gap-top-cleared'){
    send('left',true);send('right',false);send('jump',false);
    if(pl.x<=145){release();capture('ladder-entry');mark('gap-ladder');}
  }else if(state==='gap-top'){
    const ahead=[18,36,72,96].flatMap(y=>rowMasks.find(r=>r.y===y)?.ranges||[])
      .filter(r=>gear(r)&&r[1]<pl.x&&r[1]>pl.x-180);
    const edge=ahead.length?Math.max(...ahead.map(r=>r[1])):null;
    send('jump',false);send('right',false);send('left',edge===null||pl.x>edge+105);
    if(pl.x<=145){release();capture('ladder-entry');mark('gap-ladder');}
  }else if(state==='gap-ladder'){
    send('jump',false);
    if(pl.y<132){send('right',false);send('left',pl.x>104);}
    else if(pl.y<160){
      release();
      if(pl.y>=144){capture('first-rung-wait');mark('gap-first-rung-wait');}
    }
    else if(pl.y<180)steer(147);
    else if(pl.y<220)steer(122);
    else if(pl.y<256)steer(147);
    else if(pl.y<285){release();capture('last-rung-wait');mark('gap-last-rung-wait');}
    else{release();capture('bottom-entry');mark('gap-bottom');}
  }else if(state==='gap-first-rung-wait'){
    send('right',false);send('left',pl.x>105);
    const blocked=(rowMasks.find(r=>r.y===198)?.ranges||[])
      .some(r=>r[0]<174&&r[1]>102);
    window.__secondRungClear=blocked?0:window.__secondRungClear+1;
    if(pl.y>=147&&window.__secondRungClear>=4){
      capture('first-rung-right-clear');mark('gap-first-rung-cross');
    }
  }else if(state==='gap-first-rung-cross'){
    steer(147);
    if(pl.y>150){
      send('right',false);send('left',true);
      capture('first-rung-left-descent');mark('gap-skip-second');
    }
  }else if(state==='gap-skip-second'){
    steer(122);
    if(pl.y>=215){release();capture('below-ring');mark('gap-ladder');}
  }else if(state==='gap-last-rung-wait'){
    release();
    const blocked=[306,312].some(y=>(rowMasks.find(r=>r.y===y)?.ranges||[])
      .some(r=>r[0]<180&&r[1]>102));
    window.__secondBottomClear=blocked?0:window.__secondBottomClear+1;
    if(window.__secondBottomClear>=4){
      capture('last-rung-floor-clear');mark('gap-last-rung-drop');
    }
  }else if(state==='gap-last-rung-drop'){
    send('jump',false);send('right',false);send('left',pl.x>114);
    if(pl.y>258){capture('last-rung-return-right');mark('gap-last-rung-right');}
  }else if(state==='gap-last-rung-right'){
    send('jump',false);send('left',false);send('right',true);
    if(pl.y>=291){capture('bottom-entry');mark('gap-bottom');}
  }else if(state==='gap-bottom'||state==='gap-bottom-jump'){
    const nearby=y=>rowMasks.find(r=>r.y===y)?.ranges.some(r=>gear(r,y)&&r[0]>pl.x&&r[0]<pl.x+140);
    const danger=(rowMasks.find(r=>r.y===312)?.ranges||[]).some(r=>gear(r)&&r[0]>pl.x+12&&r[0]<pl.x+55);
    send('right',true);send('left',false);
    if(state==='gap-bottom'&&pl.x>=198&&pl.x<280&&!window.__secondExitJump){
      release();capture('bottom-exit-phase-wait');mark('gap-bottom-wait');
    }else if(state==='gap-bottom'&&pl.x>=450&&pl.x<498&&!window.__secondBlockJump){
      window.__secondBlockJump=true;send('jump',true);
      capture('bottom-block-jump');mark('gap-bottom-jump');
    }else if(state==='gap-bottom'&&pl.x>=198&&nearby(288)&&!danger){
      release();capture('bottom-high-wait');mark('gap-bottom-wait');
    }else if(state==='gap-bottom'&&pl.x>=198&&danger){
      send('jump',true);capture('bottom-jump');mark('gap-bottom-jump');
    }
    if(state==='gap-bottom-jump'){
      send('jump',stateAge()<150);
      if(stateAge()>300&&pl.y>=291)mark('gap-bottom');
    }
  }else if(state==='gap-bottom-wait'){
    send('jump',false);
    const nearby=y=>(rowMasks.find(r=>r.y===y)?.ranges||[]).filter(r=>gear(r,y)&&r[0]>pl.x&&r[0]<pl.x+160);
    const candidates=[234,252,288,312].flatMap(nearby).map(r=>(r[0]+r[1])/2);
    if(pl.x>280&&candidates.length)steer(Math.min(...candidates)-84);else release();
    const blocked=nearby(288).length||nearby(312).length;
    if(blocked)window.__secondExitBlocked=true;
    if(!blocked&&(window.__secondExitJump||window.__secondExitBlocked)){
      capture('bottom-high-clear');
      if(pl.x>=198){
        window.__secondExitJump=true;
        send('right',true);send('jump',true);
        capture('bottom-clear-exit-jump');mark('gap-bottom-jump');
      }else mark('gap-bottom');
    }
  }else if(state==='gap-door-wait'){release();}
}
if(pl&&pl.w>45){release();capture('death-particles');stop=true;}
if(!pl&&state.startsWith('gap-bottom')&&door&&records.at(-2)?.player?.x>=door.x-30){
  release();capture('door-entry-animation');mark('gap-door-wait');
}
if(state==='gap-door-wait'&&stateAge()>1400){release();capture('door-result');stop=true;}
if(!pl&&state!=='gap-door-wait'&&stateAge()>1000){release();capture('death-or-transition');stop=true;}
