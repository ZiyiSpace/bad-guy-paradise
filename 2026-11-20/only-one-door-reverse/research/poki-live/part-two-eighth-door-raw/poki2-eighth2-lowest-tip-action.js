const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
const repeat=name=>{held.delete(name);send(name,true);};
if(state==='start'){release();capture('initial');mark('right-button');}
if(actor&&state==='right-button'){
  if(pl.x<906){repeat('right');}
  else{release();mark('head-contact');capture('right-target');}
}
if(state==='head-contact'&&stateAge()>2500){capture('contact-result');stop=true;}
if(progress[2]){release();capture('third-progress');mark('successor');stop=true;}
if(!actor&&!['successor','dead'].includes(state))options.missing=(options.missing||0)+1;
else options.missing=0;
if(options.missing>=12){release();capture('lost-actor');mark('dead');}
if(state==='dead'&&stateAge()>1000){capture('death-stable');stop=true;}
