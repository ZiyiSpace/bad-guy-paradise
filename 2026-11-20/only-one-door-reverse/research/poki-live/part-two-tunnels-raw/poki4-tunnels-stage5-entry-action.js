if(state==='start'){release();capture('arrival');mark('observe');}
if(state==='observe'&&stateAge()>2300){capture('stable-current-room');stop=true;}
