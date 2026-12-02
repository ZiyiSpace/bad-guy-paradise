if(state==='start'){capture('left-room-start');send('jump',true);mark('left-room-rise');}
else if(state==='left-room-rise'&&pl&&pl.w<30&&pl.y<=309){release();send('left',true);capture('left-room-top');mark('left-room-symbol');}
else if(state==='left-room-symbol'&&(!pl||pl.w>30||pl.x<=132)){release();capture('left-room-symbol-contact');mark('transfer');}
else if(state==='transfer'&&stateAge()>1700&&pl&&pl.w<30&&pl.h<=36){capture('arrival');stop=true;}
