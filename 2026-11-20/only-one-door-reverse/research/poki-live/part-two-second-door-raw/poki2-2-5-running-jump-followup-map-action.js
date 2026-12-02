if(state==='start'){capture('current-after-exit');mark('map-wait');}
if(state==='map-wait'&&stateAge()>5500){capture('map-after-second-door');mark('settled-observe');stop=true;}
