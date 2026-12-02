if(state==='start'){release();mark('observe');}
if(state==='observe'&&stateAge()>1600){capture('independent-entry');stop=true;}
