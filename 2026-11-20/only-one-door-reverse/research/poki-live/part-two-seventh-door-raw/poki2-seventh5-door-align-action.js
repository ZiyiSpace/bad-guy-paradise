const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
const repeat=name=>{held.delete(name);send(name,true);};
if(state==='start'){release();capture('independent-start');mark('ready');}
else if(state==='ready'&&actor){send('left',true);mark('align');}
else if(state==='align'&&actor&&pl.x<=480){release();capture('aligned-door');mark('watch');}
else if(state==='watch'&&stateAge()>1800){capture('independent-result');stop=true;}
if(state==='align')repeat('left');
if(state==='watch'&&actor&&pl.x>486)send('left',true);
if(state==='watch'&&actor&&pl.x<477)release();
