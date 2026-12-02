const liftBlock=coloredObjects.find(o=>o.x>=420&&o.x<=435&&o.w>=30&&o.w<=39&&o.h===36&&o.y<360);
if(state==='start'){capture('before-retry');send('retry',true);mark('reset');}
else if(state==='reset'&&count-arrivalFrame>2){release();mark('settle');}
else if(state==='settle'&&pl&&pl.w<=18&&pl.h>=24&&pl.h<=36&&stateAge()>350){capture('initial');send('jump',true);mark('lift');}
else if(state==='lift'&&liftBlock&&liftBlock.y<=222){release();capture('lift-turn');mark('lift-settle');}
else if(state==='lift-settle'&&stateAge()>300){send('right',true);mark('lift-right');}
else if(state==='lift-right'&&stateAge()>2300){release();capture('right-result');stop=true;}
