if(state==='start'){release();capture('entry-transition');mark('observe');}
else if(state==='observe'&&stateAge()>4500){capture('replay-stable');stop=true;}
