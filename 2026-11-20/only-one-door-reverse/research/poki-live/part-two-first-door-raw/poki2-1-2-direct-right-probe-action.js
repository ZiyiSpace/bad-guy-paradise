if(state==='start'){capture('initial');send('right',true);mark('right-run');}
if(state==='right-run'&&pl&&pl.x>900&&pl.w<40){release();capture('exit-contact');mark('transition');}
if(state==='right-run'&&count>40&&!pl){release();capture('player-disappeared');mark('disappeared');}
if(state==='disappeared'&&count>=arrivalFrame+90){capture('after-disappearance');stop=true;}
if(state==='transition'&&count>=arrivalFrame+100){capture('successor-or-current');stop=true;}
