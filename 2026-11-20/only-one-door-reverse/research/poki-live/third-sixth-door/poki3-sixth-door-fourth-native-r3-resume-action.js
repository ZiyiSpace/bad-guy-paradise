// Ordinary keys, following the actor and terrain visible on the canvas.
if(state==='start'){release();capture('entry');mark('gap-sixth-fourth-start');}
if(state==='gap-sixth-fourth-start'&&pl){
  send('right',pl.x<102);
  if(pl.x>=102){release();capture('motion-started');mark('gap-sixth-fourth-ride');}
}
if(state==='gap-sixth-fourth-ride'){
  release();
  const floor=rowMasks.find(r=>r.y===270)?.ranges.find(r=>r[1]-r[0]>=90&&r[1]-r[0]<=111);
  if(pl&&floor&&floor[0]>=330&&floor[0]<462){
    send('left',pl.x>floor[0]+48);send('right',pl.x<floor[0]+42);
  }
  if(pl&&floor&&floor[0]>=498&&floor[0]<690){
    send('right',pl.x<floor[1]-24);send('left',pl.x>floor[1]-18);
  }
  if(pl&&pl.w<=24&&pl.h<=35&&pl.x>=714){
    capture('exit-approach');stop=true;
  }
}
if((!pl||pl.w>24||pl.h>35)&&stateAge()>500&&state!=='gap-sixth-fourth-absent'){
  release();capture('absent');mark('gap-sixth-fourth-absent');
}
if(state==='gap-sixth-fourth-absent'&&stateAge()>1000){
  release();capture('absent-settled');stop=true;
}
