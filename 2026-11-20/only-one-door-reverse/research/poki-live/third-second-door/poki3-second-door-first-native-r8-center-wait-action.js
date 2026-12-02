if(state==='start'){release();capture('entry');mark('gap-forward');}
if(pl&&pl.w<=45&&pl.h>=18){
  if(state==='gap-forward'){
    send('right',true);send('left',false);send('jump',false);
    if(pl.x>=582){send('jump',true);capture('shaft-jump');mark('gap-out-jump');}
  }else if(state==='gap-out-jump'){
    send('right',pl.x<675);send('left',false);send('jump',stateAge()<450);
    if(pl.y>=330&&stateAge()>350){release();capture('return-start');mark('gap-left');}
  }else if(state==='gap-left'){
    send('right',false);send('left',true);send('jump',false);
    if(pl.x<=291&&pl.x>273&&pl.y>=330){
      release();capture('left-near-wait');mark('gap-center-wait');
    }
    if(((pl.x<=669&&pl.x>642)||(pl.x<=381&&pl.x>354)||(pl.x<=273&&pl.x>246))&&pl.y>=330){
      send('jump',true);capture('return-shaft-jump');mark('gap-return-jump');
    }
    if(pl.x<=105&&stateAge()>1200){release();capture('left-wall');stop=true;}
  }else if(state==='gap-return-jump'){
    send('right',false);send('left',true);send('jump',stateAge()<450);
    if(pl.y>=330&&stateAge()>350){send('jump',false);mark('gap-left');}
  }else if(state==='gap-center-wait'){
    release();
    const centerVisible=(rowMasks.find(r=>r.y===324)?.ranges||[])
      .some(r=>r[0]>=460&&r[1]<=500);
    if(centerVisible){capture('center-door-visible');mark('gap-center-cross');}
    if(stateAge()>8000){capture('center-wait-timeout');stop=true;}
  }else if(state==='gap-center-cross'){
    send('right',true);send('left',false);send('jump',true);
    if(pl.x>354&&pl.y>=330){send('jump',false);mark('gap-center-forward');}
  }else if(state==='gap-center-forward'){
    send('right',true);send('left',false);send('jump',false);
  }
}
if((!pl||pl.w>45)&&state!=='gap-result-wait'){
  release();capture('result-start');mark('gap-result-wait');
}
if(state==='gap-result-wait'&&stateAge()>1800){release();capture('result-settled');stop=true;}
