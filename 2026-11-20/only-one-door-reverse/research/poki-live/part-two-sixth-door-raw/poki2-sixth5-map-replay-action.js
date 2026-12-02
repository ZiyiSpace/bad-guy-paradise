if(state==='start'){release();capture('map-independent-initial');mark('map-observe');}
else if(state==='map-observe'&&stateAge()>1600){capture('map-independent-stable');send('enter',true);mark('enter');}
else if(state==='enter'&&stateAge()>140){release();mark('entry-observe');}
else if(state==='entry-observe'&&stateAge()>2400){capture('replay-entry');stop=true;}
