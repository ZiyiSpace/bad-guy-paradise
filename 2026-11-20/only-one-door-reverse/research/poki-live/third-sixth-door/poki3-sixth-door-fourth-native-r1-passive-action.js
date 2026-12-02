// Ordinary keys, following the actor and terrain visible on the canvas.
if(state==='start'){release();capture('entry');mark('gap-sixth-fourth-start');}
if(state==='gap-sixth-fourth-start'&&pl){
  send('right',pl.x<102);
  if(pl.x>=102){release();capture('motion-started');mark('gap-sixth-fourth-ride');}
}
if(state==='gap-sixth-fourth-ride'){
  release();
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
