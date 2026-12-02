if(state==='start'){
 if(prompt>30){send('up',true);mark('ready');}
 else{send('right',true);mark('direct-right');capture('initial');}
}
if(state==='ready'&&count>=arrivalFrame+4){release();mark('prepare');}
if(state==='prepare'&&count>=arrivalFrame+20){send('right',true);mark('direct-right');capture('retry-idle');}
if(state==='direct-right'&&door&&door.x<500){capture('door-moved-left');mark('keep-right-after-door-move');}
if(['direct-right','keep-right-after-door-move'].includes(state)&&count>=420){release();capture('direct-route-result');stop=true;}
