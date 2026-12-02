if(state==='start'){release();capture('successor-start');mark('watch');}
else if(state==='watch'&&stateAge()>1400){capture('successor-stable');stop=true;}
