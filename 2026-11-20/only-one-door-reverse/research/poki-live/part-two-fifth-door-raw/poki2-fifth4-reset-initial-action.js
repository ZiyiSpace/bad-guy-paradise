if(state==='start'){capture('before-retry');send('retry',true);mark('reset');}
else if(state==='reset'&&count-arrivalFrame>2){release();mark('observe');}
else if(state==='observe'&&pl&&pl.w<45&&pl.h<60&&count-arrivalFrame>30){capture('stage-initial');mark('initial');}
else if(state==='initial'&&count-arrivalFrame>90){capture('stable-initial');stop=true;}
