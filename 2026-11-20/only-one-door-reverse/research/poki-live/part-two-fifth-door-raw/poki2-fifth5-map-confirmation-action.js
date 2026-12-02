if(state==='start'){capture('after-passage');mark('observe-map');}
else if(state==='observe-map'&&stateAge()>1400){capture('map-confirmed');stop=true;}
