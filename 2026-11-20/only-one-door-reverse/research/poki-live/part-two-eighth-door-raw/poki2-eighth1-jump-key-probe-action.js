if(state==='start'){release();capture('initial');mark('baseline');}
if(state==='baseline'&&stateAge()>1500){send('jump',true);capture('jump-down');mark('jump-held');}
if(state==='jump-held'&&stateAge()>2000){send('jump',false);capture('jump-up');mark('released');}
if(state==='released'&&stateAge()>1300){capture('complete');stop=true;}
