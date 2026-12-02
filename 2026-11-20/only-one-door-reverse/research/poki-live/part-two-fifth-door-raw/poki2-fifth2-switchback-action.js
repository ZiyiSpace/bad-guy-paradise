if(state==='start'){capture('before-retry');send('retry',true);mark('reset');}
else if(state==='reset'&&count-arrivalFrame>2){release();mark('settle');}
else if(state==='settle'&&count-arrivalFrame>12){capture('initial');send('right',true);mark('right');}
else if(state==='right'&&pl&&pl.w<=12&&pl.x>=612){release();capture('right-end');send('jump',true);mark('up-first');}
else if(state==='up-first'&&pl&&pl.w<=12&&pl.y<=375){release();capture('first-horizontal');send('left',true);mark('left-first');}
else if(state==='left-first'&&pl&&pl.w<=12&&pl.x<=300){release();capture('left-turn');send('jump',true);mark('up-second');}
else if(state==='up-second'&&pl&&pl.w<=12&&pl.y<=300){release();capture('second-horizontal');send('right',true);mark('right-second');}
else if(state==='right-second'&&pl&&pl.w<=12&&pl.x>=546){release();capture('right-second-turn');mark('observe');}
else if(state==='observe'&&count-arrivalFrame>5){capture('current-state');stop=true;}
