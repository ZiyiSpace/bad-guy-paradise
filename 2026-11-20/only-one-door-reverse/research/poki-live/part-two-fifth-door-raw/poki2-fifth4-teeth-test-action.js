if(state==='start'){capture('before-teeth');send('right',true);mark('teeth');}
else if(state==='teeth'&&progress[4]){release();capture('next-stage');mark('passed');}
else if(state==='passed'&&stateAge()>1400){capture('fifth-stage-confirmed');stop=true;}
else if(state==='teeth'&&stateAge()>3000){release();capture('after-teeth');stop=true;}
