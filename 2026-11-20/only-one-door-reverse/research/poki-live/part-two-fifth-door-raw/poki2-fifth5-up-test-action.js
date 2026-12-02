if(state==='start'){capture('before-retry');send('retry',true);mark('reset');}
else if(state==='reset'&&count-arrivalFrame>2){release();mark('settle');}
else if(state==='settle'&&pl&&pl.w<=18&&pl.h>=24&&pl.h<=36&&stateAge()>350){capture('initial');send('jump',true);mark('up-input');}
else if(state==='up-input'&&stateAge()>1800){release();capture('up-result');mark('released');}
else if(state==='released'&&stateAge()>500){capture('release-result');stop=true;}
