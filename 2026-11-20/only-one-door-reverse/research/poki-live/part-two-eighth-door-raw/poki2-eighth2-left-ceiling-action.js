const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
const repeat=name=>{held.delete(name);send(name,true);};
if(state==='start'){release();capture('initial');mark('left-button');}
if(actor&&state==='left-button'){
  if(pl.x>195){repeat('left');}
  else{release();mark('head-contact');capture('left-target');}
}
if(state==='head-contact'&&stateAge()>3000){capture('contact-result');stop=true;}
if(progress[2]){release();capture('third-progress');mark('successor');stop=true;}
if(!actor&&!['successor','dead'].includes(state))options.missing=(options.missing||0)+1;
else options.missing=0;
if(options.missing>=12){release();capture('lost-actor');mark('dead');}
if(state==='dead'&&stateAge()>1000){capture('death-stable');stop=true;}
