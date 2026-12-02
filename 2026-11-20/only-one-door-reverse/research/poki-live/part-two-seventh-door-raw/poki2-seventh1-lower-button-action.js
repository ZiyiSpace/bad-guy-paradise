const actor=pl&&pl.w<30&&pl.h>=18&&pl.h<=36;
if(state==='start'){release();capture('before-return');send('left',true);mark('to-button');}
else if(state==='to-button'&&actor&&pl.x<=453){send('jump',true);capture('button-jump');mark('onto-button');}
else if(state==='onto-button'&&actor&&pl.x<=411){send('left',false);mark('button-land');}
else if(state==='button-land'&&stateAge()>700){release();capture('button-after-contact');mark('watch');}
else if(state==='watch'&&stateAge()>1500){capture('button-stable');stop=true;}
if(['to-button','onto-button'].includes(state)){held.delete('left');send('left',true);}
if(pl&&pl.w>45){release();capture('death-effect');stop=true;}
