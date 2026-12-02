if(state==='start'){capture('middle-room-start');send('jump',true);mark('middle-rise');}
else if(state==='middle-rise'&&pl&&pl.w<30&&pl.y<=276){release();send('right',true);capture('middle-room-top');mark('middle-right-symbol');}
else if(state==='middle-right-symbol'&&(!pl||pl.w>30||pl.x>=714)){release();capture('middle-right-contact');mark('transfer');}
else if(state==='transfer'&&stateAge()>1800&&pl&&pl.w<30&&pl.h<=36){capture('arrival');stop=true;}
