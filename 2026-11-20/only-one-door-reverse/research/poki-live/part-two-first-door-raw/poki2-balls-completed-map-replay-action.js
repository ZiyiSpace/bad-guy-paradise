if(state==='start'){capture('selected-balls-map');send('enter',true);mark('enter-map');}
if(state==='enter-map'&&count>=arrivalFrame+6){release();mark('transition');}
if(state==='transition'&&pl&&pl.w<30&&pl.x>700){capture('first-stage-replay');mark('replayed-first');stop=true;}
