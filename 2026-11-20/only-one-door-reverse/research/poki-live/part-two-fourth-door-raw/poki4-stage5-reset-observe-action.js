if(state==='start'){send('retry',true);mark('prepare');}
if(state==='prepare'&&stateAge()>60){send('retry',false);mark('observe');}
if(state==='observe'&&stateAge()>1600){capture('stable-next-room-initial');stop=true;}
