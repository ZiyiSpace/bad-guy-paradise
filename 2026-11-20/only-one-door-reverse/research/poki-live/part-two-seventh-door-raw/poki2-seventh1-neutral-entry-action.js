if(state==='start'){release();capture('initial');mark('observe');}
else if(state==='observe'&&stateAge()>1200){capture('stable');stop=true;}
