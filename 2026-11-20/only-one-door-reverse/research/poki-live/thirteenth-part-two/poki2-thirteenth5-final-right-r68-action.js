const actor=pl&&pl.w<=30&&pl.h>=24&&pl.h<=36;
if(state==='start'){capture('fifth-spawn');mark('right-bottom-approach');}
if(!actor){
  release();
  const arrival={'first-jump':'first-arrival','second-jump':'second-arrival',
    'third-jump':'third-arrival','fifth-jump':'fifth-arrival',
    'middle-gap-jump':'fifth-arrival','middle-gap-land':'fifth-arrival'}[state];
  if(arrival)mark(arrival);
}
if(actor){
  if(state==='right-bottom-approach'){
    send('right',true);
    if(pl.x>=810){capture('first-jump');mark('first-jump');}
  }else if(state==='first-jump'){
    send('right',pl.x<861);send('jump',count-arrivalFrame<5);
    if(pl.x>=861){release();mark('first-arrival');}
  }else if(state==='first-arrival'){
    if(pl.x<400&&pl.y>330){release();capture('left-bottom-arrival');mark('left-bottom-approach');}
    else steer(867);
  }else if(state==='left-bottom-approach'){
    send('left',true);
    if(pl.x<=132&&pl.y>=390){capture('second-jump');mark('second-jump');}
  }else if(state==='second-jump'){
    send('left',pl.x>78);send('jump',count-arrivalFrame<5);
    if(pl.x<=78){release();mark('second-arrival');}
  }else if(state==='second-arrival'){
    if(pl.x>500&&pl.y<300){release();capture('right-middle-arrival');mark('right-middle-approach');}
    else steer(78);
  }else if(state==='right-middle-approach'){
    send('right',true);
    if(pl.x>=714&&pl.y>=282){capture('third-jump');mark('third-jump');}
  }else if(state==='third-jump'){
    send('right',pl.x<762);send('jump',count-arrivalFrame<5);
    if(pl.x>=762){release();mark('third-arrival');}
  }else if(state==='third-arrival'){
    if(pl.y>130&&pl.y<300&&pl.x<400){release();capture('left-middle-arrival');mark('middle-gap-approach');}
    else steer(762);
  }else if(state==='right-top-settle'){
    steer(762);
    if(pl.y>=78&&count-arrivalFrame>2){capture('right-top-landed');mark('floating-square-drop');}
  }else if(state==='floating-square-drop'){
    send('right',true);
    send('jump',count-arrivalFrame<5);
    if(pl.x>=786){release();capture('floating-square-feint');mark('floating-square-return');}
  }else if(state==='floating-square-return'){
    steer(726);
    if(pl.y>140){capture('floating-square-contact');mark('fourth-arrival');}
  }else if(state==='fourth-arrival'){
    send('jump',false);
    if(pl.x<400&&pl.y<130){release();capture('left-top-arrival');mark('door-run');}
    else steer(726);
  }else if(state==='middle-gap-approach'){
    send('right',true);
    if(pl.x>=174&&pl.y>=216){capture('middle-gap-jump');mark('middle-gap-jump');}
  }else if(state==='middle-gap-jump'){
    send('right',true);send('jump',count-arrivalFrame<5);
    if(pl.x>=264){release();mark('middle-gap-land');}
  }else if(state==='middle-gap-land'){
    steer(264);
    if(pl.y>=216&&count-arrivalFrame>2){release();mark('fifth-jump');}
  }else if(state==='fifth-jump'){
    send('right',pl.x<294);send('jump',count-arrivalFrame<5);
    if(pl.x>=294){release();mark('fifth-arrival');}
  }else if(state==='fifth-arrival'){
    if(pl.y<130&&pl.x>600){release();capture('right-top-arrival');mark('right-top-settle');}
    else steer(294);
  }else if(state==='door-run'){
    send('right',true);
    if(pl.x<108){release();capture('door-contact');mark('successor');}
  }else if(state==='successor'){
    release();
    if(stateAge()>800){capture('successor');stop=true;}
  }
}
if(count-arrivalFrame>180){release();capture('phase-timeout');stop=true;}
