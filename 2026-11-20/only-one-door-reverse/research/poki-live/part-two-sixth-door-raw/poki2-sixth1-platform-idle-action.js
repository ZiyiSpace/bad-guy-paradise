const actor=pl&&pl.w<=24&&pl.h>=18&&pl.h<=36;
if(state==='start'){capture('before-retry');send('retry',true);mark('reset');}
else if(state==='reset'&&count-arrivalFrame>=5){release();mark('settle');}
else if(state==='settle'&&actor&&stateAge()>400){capture('initial');send('right',true);mark('run-to-platform');}
else if(state==='run-to-platform'&&actor&&pl.x>=276){release();capture('platform-column');mark('platform-idle');}
else if(state==='platform-idle'&&stateAge()>5800){capture('stationary-trigger-result');stop=true;}
