if(state==='start'&&count>3&&pl){
  if(pl.y<338){send('left',true);mark('fourth-left');}
  else {release();mark('bottom-arrival');}
}
if(state==='fourth-left'&&pl&&pl.y>=338){release();mark('bottom-arrival');}
if(state==='bottom-arrival'&&stateAge()>250){send('right',true);mark('approach-spike-door');}
if(state==='approach-spike-door'&&pl&&pl.x>=644){release();mark('before-spike-door');}
if(state==='before-spike-door'&&stateAge()>700)stop=true;
if(missing>5){release();mark('player-missing');stop=true;}
