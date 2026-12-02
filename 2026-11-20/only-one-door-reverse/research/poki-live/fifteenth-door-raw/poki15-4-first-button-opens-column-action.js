if(state==='start'&&pl){capture('before-button');send('left',true);mark('left-button-align');}
if(state==='left-button-align'&&pl&&pl.x<=43){release();capture('button-alignment');mark('button-wait');}
if(state==='button-wait'&&platforms.some(q=>q.x>=208&&q.x<=214&&q.y>250)){
capture('first-gap-open');send('right',true);mark('cross-first-gap');}
if(state==='cross-first-gap'&&pl&&pl.x>=260){release();capture('first-column-crossed');mark('second-room');}
if(state==='second-room'&&pl&&pl.y>35&&pl.y<50){capture('second-room-top-landed');stop=true;}
if(pl&&(pl.w>42||pl.h>48)){capture('death-burst');stop=true;}
