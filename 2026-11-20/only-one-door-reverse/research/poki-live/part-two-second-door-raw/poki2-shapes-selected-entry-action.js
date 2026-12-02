if(state==='start'){capture('selected-second-door');send('enter',true);mark('enter-second');}
if(state==='enter-second'&&count>=arrivalFrame+5){release();mark('await-second');}
if(state==='await-second'&&pl&&pl.w<30){capture('second-door-first-stage');mark('second-door-ready');stop=true;}
