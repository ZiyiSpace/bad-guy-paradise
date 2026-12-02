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
    if(pl.y>=288){release();capture('fourth-corridor');mark('fourth-left');}
  }else if(state==='fourth-left'){
    send('right',false);send('left',pl.x>249);
    if(pl.y>=365){release();capture('bottom-entry');mark('bottom-observe');}
  }else if(state==='bottom-observe'&&stateAge()>550){
    release();capture('bottom-inspect');stop=true;
  }
}else if(stateAge()>900){
  release();capture('death-or-transition');stop=true;
}
