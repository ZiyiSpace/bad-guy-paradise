if(state==='start'){send('left',true);mark('align-first');}
if(state==='align-first'&&pl&&pl.x<=44){release();mark('first-button-wait');}
if(state==='first-button-wait'&&platforms.some(q=>q.x>=208&&q.x<=214&&q.y>250)){
capture('first-gap-open');stop=true;}
