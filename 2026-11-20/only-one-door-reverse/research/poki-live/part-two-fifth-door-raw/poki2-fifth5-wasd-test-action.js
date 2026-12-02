if(state==='start'){capture('before-retry');send('retry',true);mark('reset');}
else if(state==='reset'&&count-arrivalFrame>2){release();mark('settle');}
else if(state==='settle'&&pl&&pl.w<=18&&pl.h>=24&&pl.h<=36&&stateAge()>350){capture('initial');send('right',true);send('jump',true);mark('wasd');}
else if(state==='wasd'&&stateAge()>1700){release();capture('wasd-result');stop=true;}
