if(state==='start'&&count>8){send('right',true);mark('leave-high-left-shelf');}
if(state==='leave-high-left-shelf'&&pl&&pl.x>=294){release();mark('left-ledge-fall');}
if(state==='left-ledge-fall'&&pl&&pl.y>=359){mark('left-door-height');}
if(state==='left-door-height'&&stateAge()>400)stop=true;
if(missing>6){release();mark('player-hidden-outcome-pending');stop=true;}
