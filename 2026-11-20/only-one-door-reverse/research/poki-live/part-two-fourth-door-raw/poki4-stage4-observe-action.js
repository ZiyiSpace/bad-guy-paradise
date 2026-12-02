if(state==='start'){capture('arrival');mark('wait');}
if(state==='wait'&&stateAge()>2200){capture('stable-layout');stop=true;}
