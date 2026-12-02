if(state==='start'){mark('idle');capture('initial');}
if(stateAge()>4000){capture('idle-final');stop=true;}
