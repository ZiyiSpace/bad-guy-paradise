if(state==='start'){capture('completed-fifteenth-door-map');send('space',true);mark('enter-sixteenth');}
if(state==='enter-sixteenth'&&count>arrivalFrame+2){release();mark('wait-sixteenth-layout');}
if(state==='wait-sixteenth-layout'&&stateAge()>1800){capture('sixteenth-initial');stop=true;}
