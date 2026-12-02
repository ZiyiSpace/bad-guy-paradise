if(state==='start'){capture('initial');send('left',true);mark('left-gap');}
if(state==='left-gap'&&pl&&pl.x<=42){release();send('jump',true);capture('jump-side');mark('jump-side');}
if(state==='jump-side'&&pl&&pl.y<250){send('right',true);mark('onto-beam');}
if(state==='jump-side'&&count>arrivalFrame+80){capture('side-jump-too-low');stop=true;}
if(state==='onto-beam'&&pl&&pl.x>=90){release();capture('beam-landing');mark('beam-wait');}
if(state==='beam-wait'&&count>arrivalFrame+20){capture('settled');stop=true;}
