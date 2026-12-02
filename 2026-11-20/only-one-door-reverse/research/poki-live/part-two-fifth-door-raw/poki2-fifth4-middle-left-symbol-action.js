if(state==='start'){capture('middle-room-start');send('jump',true);mark('middle-rise');}
else if(state==='middle-rise'&&pl&&pl.w<30&&pl.y<=276){release();send('left',true);capture('middle-room-top');mark('middle-left-symbol');}
else if(state==='middle-left-symbol'&&(!pl||pl.w>30||pl.x<=423)){release();capture('middle-left-contact');mark('transfer');}
else if(state==='transfer'&&stateAge()>1800&&pl&&pl.w<30&&pl.h<=36){capture('arrival');stop=true;}
