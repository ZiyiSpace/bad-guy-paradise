if(state==='start'){capture('initial');send('right',true);mark('direct-right');}
if(state==='direct-right'&&pl&&pl.x>870){release();mark('exit-attempt');capture('exit-attempt');}
if(state==='exit-attempt'&&stateAge()>3500){capture('later');stop=true;}
