if(state==='start'){send('up',true);mark('ready');}
if(state==='ready'&&count>=arrivalFrame+4){release();mark('prepare');}
if(state==='prepare'&&count>=arrivalFrame+20){capture('retry-idle');send('right',true);mark('run-on-beam');}
if(state==='run-on-beam'&&pl&&pl.x>=150&&pl.w<32){release();send('up',true);mark('test-jump');capture('before-jump');}
if(state==='test-jump'&&count>=arrivalFrame+4){release();mark('observe-jump');}
if(state==='observe-jump'&&count>=arrivalFrame+12){capture('after-jump');send('right',true);mark('continue-right');}
if(state==='continue-right'&&pl&&pl.x>=400&&pl.w<32){release();capture('mid-beam');mark('wait');}
if(state==='wait'&&count>=arrivalFrame+90){capture('wait-result');stop=true;}
