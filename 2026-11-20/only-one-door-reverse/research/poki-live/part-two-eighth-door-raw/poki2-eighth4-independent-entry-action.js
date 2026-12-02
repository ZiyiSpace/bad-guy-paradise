if(state==='start'){release();capture('released-entry');mark('neutral');}
if(state==='neutral'&&stateAge()>3500){capture('neutral-complete');stop=true;}
