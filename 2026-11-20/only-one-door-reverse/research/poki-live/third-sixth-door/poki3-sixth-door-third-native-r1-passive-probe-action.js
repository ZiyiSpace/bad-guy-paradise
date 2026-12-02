// Initial visible moving-floor probe: start motion, then ride without steering.
if(state==='start'){release();capture('entry');mark('gap-sixth-third-start');}
if(state==='gap-sixth-third-start'&&pl){
  send('right',pl.x<102);
  if(pl.x>=102){release();capture('motion-started');mark('gap-sixth-third-ride');}
}
if(state==='gap-sixth-third-ride')release();
if((!pl||pl.w>24||pl.h>35)&&stateAge()>500&&state!=='gap-sixth-third-absent'){
  release();capture('absent');mark('gap-sixth-third-absent');
}
if(state==='gap-sixth-third-absent'&&stateAge()>1000){
  release();capture('absent-settled');stop=true;
}
