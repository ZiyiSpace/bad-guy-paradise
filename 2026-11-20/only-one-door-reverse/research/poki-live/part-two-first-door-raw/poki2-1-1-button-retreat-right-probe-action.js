if(state==='start'){capture('initial');send('left',true);mark('button-approach');}
if(state==='button-approach'&&pl&&pl.w<35&&pl.x<=154){
release();send('right',true);capture('button-contact-retreat');mark('retreat-right');}
if(state==='retreat-right'&&pl&&pl.w<35&&pl.x>=800){
release();capture('safe-right');mark('right-wait');}
if(state==='right-wait'&&count>=arrivalFrame+140){capture('after-motion');stop=true;}
