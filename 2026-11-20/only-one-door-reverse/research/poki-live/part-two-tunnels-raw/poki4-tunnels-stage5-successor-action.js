if(state==='start'){release();capture('arrival');mark('observe');}
if(state==='observe'&&stateAge()>3000){capture('stable-successor');stop=true;}
