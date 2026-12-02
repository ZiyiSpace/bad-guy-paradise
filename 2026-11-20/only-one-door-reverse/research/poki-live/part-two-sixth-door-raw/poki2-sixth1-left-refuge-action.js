const actor=pl&&pl.w<=24&&pl.h>=18&&pl.h<=36;
if(state==='start'){capture('before-retry');send('retry',true);mark('reset');}
else if(state==='reset'&&count-arrivalFrame>=5){release();mark('settle');}
else if(state==='settle'&&actor&&stateAge()>400){capture('initial');send('right',true);mark('run-to-trigger');}
else if(state==='run-to-trigger'&&actor&&pl.x>=408){release();capture('rain-trigger');send('left',true);mark('retreat-left');}
else if(state==='retreat-left'&&actor&&pl.x<=42){release();capture('left-refuge');mark('wait-for-rain');}
else if(state==='wait-for-rain'&&actor&&stateAge()>4600){capture('rain-cleared');send('right',true);mark('door-run');}
else if(state==='door-run'&&progress[1]){release();capture('second-stage');mark('passed');}
else if(state==='door-run'&&actor&&pl.x>=870){release();capture('door');mark('door-wait');}
else if(state==='door-wait'&&progress[1]){capture('second-stage');mark('passed');}
else if(state==='passed'&&stateAge()>1000){capture('confirmed-next-stage');stop=true;}
else if(state==='door-wait'&&stateAge()>2500){capture('door-result');stop=true;}
