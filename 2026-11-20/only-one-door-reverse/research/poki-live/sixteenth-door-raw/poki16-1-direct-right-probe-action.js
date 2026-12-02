if(state==='start'){capture('initial');send('right',true);mark('direct-right');}
if(state==='direct-right'&&pl&&pl.x>870){release();mark('exit-transition');capture('exit-transition');}
if(state==='exit-transition'&&stateAge()>1600){capture('next-stage-initial');stop=true;}
