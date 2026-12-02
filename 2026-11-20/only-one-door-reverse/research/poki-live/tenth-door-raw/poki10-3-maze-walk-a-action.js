if(state==='start'&&count>3&&pl){
  if(pl.y<110){send('right',true);mark('top-right');}
  else if(pl.y<182){send('left',true);mark('second-left');}
  else if(pl.y<254){send('right',true);mark('third-right');}
  else if(pl.y<338){send('left',true);mark('fourth-left');}
  else {release();mark('bottom-arrival');}
}
if(state==='top-right'&&pl&&pl.y>=110){send('right',false);send('left',true);mark('second-left');}
if(state==='second-left'&&pl&&pl.y>=182){send('left',false);send('right',true);mark('third-right');}
if(state==='third-right'&&pl&&pl.y>=254){send('right',false);send('left',true);mark('fourth-left');}
if(state==='fourth-left'&&pl&&pl.y>=338){send('left',false);mark('bottom-arrival');}
if(state==='bottom-arrival'&&stateAge()>250){send('right',true);mark('approach-door');}
if(state==='approach-door'&&pl&&pl.x>440){release();mark('door-response');}
if(state==='door-response'&&stateAge()>650){stop=true;}
if(missing>5){release();mark('player-missing');stop=true;}
