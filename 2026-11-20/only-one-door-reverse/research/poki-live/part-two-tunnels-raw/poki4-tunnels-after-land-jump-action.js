if(state==='start'){capture('arrival');mark('observe');}
if(state==='observe'&&stateAge()>2000){capture('stable-current-room');stop=true;}
