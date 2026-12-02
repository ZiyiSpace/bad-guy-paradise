if(state==='start'){capture('current-after-native-click');mark('await-entry');}
if(state==='await-entry'&&pl&&pl.w<30){capture('entered-stage-initial');mark('stage-ready');stop=true;}
