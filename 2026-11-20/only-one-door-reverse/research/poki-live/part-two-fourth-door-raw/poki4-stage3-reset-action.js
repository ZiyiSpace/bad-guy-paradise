if(state==='start'){send('retry',true);mark('reset');}
else if(state==='reset'&&stateAge()>80){send('retry',false);mark('settle');}
else if(state==='settle'&&stateAge()>900){capture('stable-initial');stop=true;}
