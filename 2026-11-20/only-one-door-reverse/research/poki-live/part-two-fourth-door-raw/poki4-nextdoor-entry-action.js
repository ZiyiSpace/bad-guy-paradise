if(state==='start'){capture('map-before-entry');send('enter',true);mark('enter');}
if(state==='enter'&&stateAge()>100){release();mark('observe');}
if(state==='observe'&&stateAge()>3000){capture('stable-entry');stop=true;}
