if(state==='start'){mark('observe');}
if(state==='observe'&&stateAge()>2200){capture('focused-room');stop=true;}
