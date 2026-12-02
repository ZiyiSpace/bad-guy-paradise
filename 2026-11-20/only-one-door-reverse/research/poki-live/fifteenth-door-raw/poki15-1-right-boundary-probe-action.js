if(state==='start'&&pl){mark('ready');send('right',true);mark('right-run');}
if(state==='right-run'&&stateAge()>2100){release();mark('run-ended');}
if(state==='run-ended'&&stateAge()>900){capture('settled');stop=true;}
