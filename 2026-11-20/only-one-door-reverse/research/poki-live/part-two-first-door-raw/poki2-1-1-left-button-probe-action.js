if(state==='start'){capture('initial');send('left',true);mark('approach-button');}
if(state==='approach-button'&&pl&&pl.x<=180){
release();capture('before-button');mark('button-wait');}
if(state==='button-wait'&&count>=arrivalFrame+3){
send('left',true);mark('cross-button');}
if(state==='cross-button'&&pl&&pl.x<=120){
release();capture('after-button');mark('observe-button');}
if(state==='observe-button'&&count>=arrivalFrame+20){capture('settled');stop=true;}
