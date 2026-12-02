if(state==='start'){
if(prompt>30){send('up',true);mark('ready');}
else if(pl&&pl.x<100&&pl.y>=216&&pl.y<=228){mark('prepare');}
else {send('left',true);mark('reset-via-death');}
}
if(state==='reset-via-death'&&prompt>30){release();send('up',true);mark('ready');}
if(state==='ready'&&count>=arrivalFrame+4){release();mark('prepare');}
if(state==='prepare'&&count>=arrivalFrame+20){capture('retry-idle');send('right',true);mark('run-on-beam');}
if(state==='run-on-beam'&&pl&&pl.x>=222&&pl.w<32){release();send('up',true);mark('test-jump');capture('before-jump');}
if(state==='test-jump'&&count>=arrivalFrame+4){release();mark('observe-jump');}
if(state==='observe-jump'&&pl&&pl.y>=285&&pl.y<=297&&pl.w<32&&count>=arrivalFrame+20){
capture('under-first-button');send('right',true);mark('continue-right');}
if(state==='continue-right'&&pl&&pl.x>=660&&pl.w<32){release();send('up',true);capture('right-end-gravity-toggle');mark('toggle-down');}
if(state==='toggle-down'&&count>=arrivalFrame+4){release();mark('observe-right-end');}
if(state==='observe-right-end'&&pl&&pl.y>=216&&pl.y<=228&&pl.w<32){send('right',true);mark('right-wall-approach');capture('back-on-top');}
if(state==='right-wall-approach'&&pl&&pl.x>=837&&pl.w<32){send('up',true);mark('wrap-right-wall');capture('third-flip-at-wall');}
if(state==='wrap-right-wall'&&count>=arrivalFrame+4){send('up',false);mark('right-wall-underpass');}
if(state==='right-wall-underpass'&&pl&&pl.x>=900&&pl.w<32){release();capture('beyond-right-wall');mark('wall-inspect');}
if(state==='wall-inspect'&&count>=arrivalFrame+35){capture('wall-inspection-result');stop=true;}
