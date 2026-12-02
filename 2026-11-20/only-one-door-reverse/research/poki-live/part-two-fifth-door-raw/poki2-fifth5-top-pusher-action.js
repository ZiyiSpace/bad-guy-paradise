const liftBlock=coloredObjects.find(o=>o.x>=420&&o.x<=435&&o.w>=30&&o.w<=39&&o.h===36&&o.y>=105&&o.y<360);
if(state==='start'){capture('before-retry');send('retry',true);mark('reset');}
else if(state==='reset'&&count-arrivalFrame>2){release();mark('settle');}
else if(state==='settle'&&pl&&pl.w<=18&&pl.h>=24&&pl.h<=36&&stateAge()>350){capture('initial');send('jump',true);mark('lift-to-top-row');}
else if(state==='lift-to-top-row'&&liftBlock&&liftBlock.y<=108){release();capture('top-row');mark('top-settle');}
else if(state==='top-settle'&&stateAge()>400){capture('before-right');send('right',true);mark('follow-top-pusher');}
else if(state==='follow-top-pusher'&&pl&&pl.x>=606&&pl.x<654&&pl.w<=18&&pl.h>=24&&pl.h<=36){release();capture('door-column');mark('fall-to-door');}
else if(state==='follow-top-pusher'&&stateAge()>3800){release();capture('right-timeout');mark('fall-to-door');}
else if(state==='fall-to-door'&&stateAge()>2200){capture('door-result');stop=true;}
