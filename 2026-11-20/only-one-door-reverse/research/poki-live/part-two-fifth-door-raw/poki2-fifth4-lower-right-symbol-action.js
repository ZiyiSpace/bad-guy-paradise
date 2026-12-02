if(state==='start'){capture('lower-room-start');send('right',true);mark('bottom-right');}
else if(state==='bottom-right'&&pl&&pl.w<30&&pl.x>=681){release();send('jump',true);capture('bottom-turn');mark('lower-rise');}
else if(state==='lower-rise'&&pl&&pl.w<30&&pl.y<=381){release();send('right',true);capture('lower-row');mark('lower-far-right');}
else if(state==='lower-far-right'&&pl&&pl.w<30&&pl.x>=789){release();send('jump',true);capture('far-right-turn');mark('right-symbol');}
else if(state==='right-symbol'&&(!pl||pl.w>30||pl.y<=285)){release();capture('right-symbol-contact');mark('transfer');}
else if(state==='transfer'&&stateAge()>2000&&pl&&pl.w<30&&pl.h<=36){capture('arrival');stop=true;}
