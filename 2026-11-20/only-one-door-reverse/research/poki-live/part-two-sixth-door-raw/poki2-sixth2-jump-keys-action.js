const actor=pl&&pl.w<=24&&pl.h>=18&&pl.h<=36;
if(state==='start'){capture('before-retry');send('retry',true);mark('reset');}
else if(state==='reset'&&count-arrivalFrame>=5){release();mark('settle');}
else if(state==='settle'&&actor&&stateAge()>400){capture('initial');send('jump',true);mark('W-jump');}
else if(state==='W-jump'&&stateAge()>350){release();capture('W-result');mark('recover');}
else if(state==='recover'&&stateAge()>650){send('up',true);capture('before-arrow');mark('up-jump');}
else if(state==='up-jump'&&stateAge()>350){release();capture('up-result');mark('finish');}
else if(state==='finish'&&stateAge()>650){capture('both-keys-result');stop=true;}
