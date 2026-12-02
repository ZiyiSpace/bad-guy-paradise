if(state==='start'){capture('part-two-door-initial');send('left',true);mark('part-two-approach');}
if(state==='part-two-approach'&&pl&&pl.x<=102&&pl.w<32){release();capture('part-two-door-entry');mark('part-two-wait');}
if(state==='part-two-wait'&&count>=arrivalFrame+140){capture('part-two-successor');stop=true;}
