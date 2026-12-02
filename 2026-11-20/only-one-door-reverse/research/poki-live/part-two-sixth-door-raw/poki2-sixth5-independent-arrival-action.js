if(state==='start'){release();capture('fifth-independent-initial');mark('observe-fifth');}
else if(state==='observe-fifth'&&stateAge()>1400){capture('fifth-independent-stable');stop=true;}
