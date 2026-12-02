if(state==='start'){capture('initial');send('right',true);mark('after-portals-right');}
if(state==='after-portals-right'&&records.at(-1).progress[3]){
release();mark('next-stage');capture('next-stage');}
if(state==='next-stage'&&stateAge()>1800){capture('independent-later-stage');stop=true;}
