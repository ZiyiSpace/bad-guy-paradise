if(state==='start'){capture('fourth-entry');mark('top-right');}
if(pl){
  if(state==='top-right'){
    steer(696);
    if(pl.y>=144){release();capture('second-corridor');mark('second-left');}
  }else if(state==='second-left'){
    steer(255);
    if(pl.y>=216){release();capture('third-corridor');mark('third-right');}
  }else if(state==='third-right'){
    steer(696);
    if(pl.y>=288){release();capture('fourth-corridor');mark('fourth-right');}
  }else if(state==='fourth-right'){
    steer(909);
    if(pl.y>=398){release();capture('bottom-entry');mark('bottom-first-approach');}
  }else if(state==='bottom-first-approach'){
    send('left',true);
    if(pl.x<=675){capture('first-block-jump');mark('first-block-jump');}
  }else if(state==='first-block-jump'){
    send('left',true);send('jump',stateAge()<140);
    if(pl.x<=585){send('jump',false);capture('first-block-crossed');mark('second-block-approach');}
  }else if(state==='second-block-approach'){
    send('left',true);
    if(pl.x<=495&&pl.y>=392){capture('second-block-jump');mark('second-block-jump');}
  }else if(state==='second-block-jump'){
    send('left',true);send('jump',stateAge()<140);
    if(pl.x<=405){send('jump',false);capture('second-block-crossed');mark('door-run');}
  }else if(state==='door-run'){
    send('left',true);
    if(pl.x<=96){release();capture('door-contact');mark('successor-wait');}
  }else if(state==='successor-wait'){
    release();
    if(stateAge()>700){capture('successor');stop=true;}
  }
}else if(stateAge()>900){
  release();capture('death-or-transition');stop=true;
}
