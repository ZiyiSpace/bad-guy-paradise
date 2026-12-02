if(state==='start'){capture('door-room-start');send('right',true);mark('approach');}
else if(state==='approach'&&pl&&pl.w<30&&pl.x>=750){release();capture('near-teeth');mark('observe');}
else if(state==='observe'&&stateAge()>1800){capture('door-state');stop=true;}
