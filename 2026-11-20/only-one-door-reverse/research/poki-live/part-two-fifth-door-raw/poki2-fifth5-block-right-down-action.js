const block=coloredObjects.find(o=>o.y===324&&o.h>=33&&o.h<=42&&o.w>=27&&o.w<=39&&o.x>300&&o.x<680);
if(state==='start'){capture('before-retry');send('retry',true);mark('reset');}
else if(state==='reset'&&count-arrivalFrame>2){release();mark('settle');}
else if(state==='settle'&&pl&&pl.w<=18&&pl.h>=24&&pl.h<=36&&stateAge()>350){capture('initial');send('right',true);mark('block-right');}
else if(state==='block-right'&&block&&block.x>=594){release();send('down',true);capture('block-at-door-column');mark('block-down');}
else if(state==='block-down'&&stateAge()>2300){release();capture('down-result');stop=true;}
