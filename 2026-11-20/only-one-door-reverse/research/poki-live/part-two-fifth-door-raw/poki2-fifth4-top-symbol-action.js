if(state==='start'){capture('before-retry');send('retry',true);mark('reset');}
else if(state==='reset'&&count-arrivalFrame>2){release();mark('settle');}
else if(state==='settle'&&pl&&pl.w<30&&pl.h<=36&&stateAge()>500){capture('initial');send('left',true);mark('connector');}
else if(state==='connector'&&pl&&pl.x<=333){release();send('jump',true);capture('connector-turn');mark('rise');}
else if(state==='rise'&&pl&&pl.w<30&&pl.y<=129){release();send('right',true);capture('top-row');mark('top-symbol');}
else if(state==='top-symbol'&&pl&&pl.w<30&&pl.x>=639){release();capture('top-symbol-contact');mark('transfer');}
else if(state==='transfer'&&stateAge()>2200){capture('after-top-symbol');stop=true;}
