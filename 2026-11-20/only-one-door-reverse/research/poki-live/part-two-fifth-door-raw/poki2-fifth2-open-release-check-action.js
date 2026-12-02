if(state==='start'){capture('before-retry');send('retry',true);mark('reset');}
else if(state==='reset'&&count-arrivalFrame>2){release();mark('settle');}
else if(state==='settle'&&count-arrivalFrame>12){capture('initial');send('right',true);mark('right');}
else if(state==='right'&&pl&&pl.x>=612){release();capture('right-end');send('jump',true);mark('up');}
else if(state==='up'&&pl&&pl.y<=408){release();capture('open-air-release');mark('observe');}
else if(state==='observe'&&count-arrivalFrame>50){capture('after-release');stop=true;}
