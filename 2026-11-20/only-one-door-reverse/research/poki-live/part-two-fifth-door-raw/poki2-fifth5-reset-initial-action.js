if(state==='start'){capture('before-retry');send('retry',true);mark('reset');}
else if(state==='reset'&&count-arrivalFrame>2){release();mark('settle');}
else if(state==='settle'&&pl&&pl.w<=15&&pl.h>=24&&pl.h<=36&&stateAge()>350){capture('initial');mark('observe');}
else if(state==='observe'&&stateAge()>300){capture('stable-initial');stop=true;}
