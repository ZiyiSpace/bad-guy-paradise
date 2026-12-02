const actor=pl&&pl.w<=24&&pl.h>=18&&pl.h<=36;
if(state==='start'){capture('before-retry');send('retry',true);mark('reset');}
else if(state==='reset'&&count-arrivalFrame>=5){release();mark('settle');}
else if(state==='settle'&&actor&&stateAge()>400){capture('initial');send('right',true);mark('run-to-platform');}
else if(state==='run-to-platform'&&actor&&pl.x>=276){release();capture('platform-column');send('left',true);mark('oscillate-left');}
else if(state==='oscillate-left'&&actor&&pl.x<=264){send('left',false);send('right',true);mark('oscillate-right');}
else if(state==='oscillate-right'&&actor&&pl.x>=276){send('right',false);send('left',true);mark('oscillate-left');}
if(actor&&pl.y<300&&state.startsWith('oscillate')){release();capture('platform-carry');mark('ride');}
else if(state==='ride'&&stateAge()>4500){capture('after-rain');send('right',true);mark('door-run');}
else if(state==='door-run'&&progress[1]){release();capture('second-stage');mark('passed');}
else if(state==='door-run'&&actor&&pl.x>=870){release();capture('door');mark('door-wait');}
else if(state==='door-wait'&&progress[1]){capture('second-stage');mark('passed');}
else if(state==='passed'&&stateAge()>1000){capture('confirmed-next-stage');stop=true;}
