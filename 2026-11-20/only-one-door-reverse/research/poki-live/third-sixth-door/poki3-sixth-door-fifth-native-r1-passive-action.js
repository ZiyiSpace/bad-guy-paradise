// Observe the moving floor and the rising columns through canvas pixels.
if(state==='start'){release();capture('entry');mark('gap-sixth-fifth-start');}
if(state==='gap-sixth-fifth-start'&&pl){
  send('right',pl.x<246);
  if(pl.x>=246){release();capture('motion-started');mark('gap-sixth-fifth-ride');}
}
if(state==='gap-sixth-fifth-ride'){
  release();
  if(pl&&pl.x>=774&&pl.w<=24&&pl.h<=35){
    capture('right-approach');stop=true;
  }
}
if((!pl||pl.w>24||pl.h>35)&&stateAge()>500&&state!=='gap-sixth-fifth-absent'){
  release();capture('absent');mark('gap-sixth-fifth-absent');
}
if(state==='gap-sixth-fifth-absent'&&stateAge()>1000){
  release();capture('absent-settled');stop=true;
}
