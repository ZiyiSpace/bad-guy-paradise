if(state==='start'){release();capture('entry');mark('run-button');}
if(pl&&pl.w<=45&&pl.h>=18&&pl.h<=45){
  if(state==='run-button'){
    send('right',pl.x<356);send('left',false);
    if(pl.x>=350){release();send('right',true);send('jump',true);mark('jump-button');}
  }else if(state==='jump-button'){
    send('right',pl.x<402);send('left',pl.x>411);
    if(stateAge()>120)send('jump',false);
    if(pl.y<200){release();capture('launch');mark('launched');}
    if(stateAge()>1800){release();capture('button-result');stop=true;}
  }else if(state==='launched'){
    release();capture('launch-next');stop=true;
  }
}
if(!pl&&stateAge()>1500){release();capture('death-or-transition');stop=true;}
