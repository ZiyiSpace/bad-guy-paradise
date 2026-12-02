const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
const repeat=name=>{held.delete(name);send(name,true);};
const drive=x=>{
 if(pl.x<x-6){send('left',false);repeat('right');}
 else if(pl.x>x+6){send('right',false);repeat('left');}
 else{send('left',false);send('right',false);}
};
if(state==='start'){
 release();capture('initial');options.pit=0;send('retry',true);mark('retry');
}else if(state==='retry'){
 send('retry',false);
 if(actor&&pl.x>=36&&pl.x<=54&&pl.y>=396&&stateAge()>500){capture('spawn');mark('approach');}
}else if(state==='terminal'){
 release();if(stateAge()>1500){capture('terminal-stable');stop=true;}
}else if(!actor){
 release();capture('actor-disappeared');mark('terminal');
}else{
 const starts=[120,228,306,552,660,768],ceilings=[126,270,342,594,702,810],lands=[210,318,516,642,750,864];
 const n=options.pit;
 if(state==='approach'){
  drive(starts[n]);
  if(Math.abs(pl.x-starts[n])<=9&&pl.y>=396){
   capture('jump-'+n);send('jump',true);mark('ceiling');
  }
 }else if(state==='ceiling'){
  send('jump',false);
  drive(ceilings[n]);
  if(n===2&&pl.y<=114){capture('third-running-contact');mark('cross');}
  else if(pl.y>=108&&pl.y<=126&&options.previousY<=114&&pl.y>options.previousY){capture('ceiling-'+n);mark('cross');}
 }else if(state==='cross'){
  drive(lands[n]);
  if(Math.abs(pl.x-lands[n])<15&&pl.y>=396){
   capture('land-'+n);options.pit++;
   mark(options.pit===starts.length?'door':'approach');
  }
 }else if(state==='door'){
  drive(879);
 }
 options.previousY=pl.y;
}
