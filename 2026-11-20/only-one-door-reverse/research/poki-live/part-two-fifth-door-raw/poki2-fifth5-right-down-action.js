const actor=pl&&pl.w<=15&&pl.h>=24&&pl.h<=36;
if(state==='start'){capture('before-retry');send('retry',true);mark('reset');}
else if(state==='reset'&&count-arrivalFrame>2){release();mark('settle');}
else if(state==='settle'&&actor&&stateAge()>350){capture('initial');send('right',true);mark('right-to-door');}
else if(state==='right-to-door'&&actor&&pl.x>=609){release();send('down',true);capture('down-turn');mark('descend');}
else if(state==='descend'&&stateAge()>2600){release();capture('down-result');stop=true;}
