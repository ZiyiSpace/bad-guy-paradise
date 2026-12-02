const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
const repeat=name=>{held.delete(name);send(name,true);};
if(state==='start'){release();options.column=0;mark('approach');capture('initial');}
if(actor){
  const previous=options.previousY;
  const falling=previous!=null&&pl.y>previous;
  const edge=[174,354,534,690][options.column];
  if(state==='approach'){
    if(options.column>=4){repeat('right');mark('exit');capture('last-column-passed');}
    else if(pl.x>=edge){release();mark('wait-fall');capture('waiting-'+options.column);}
    else repeat('right');
  }else if(state==='wait-fall'&&falling&&pl.y>=(options.column===3?315:222)){
    repeat('right');mark('under-column');capture('cross-start-'+options.column);
  }else if(state==='under-column'){
    repeat('right');
    if(pl.x>=[258,438,618,798][options.column]){
      capture('cross-end-'+options.column);options.column++;mark('approach');
    }
  }else if(state==='exit'){repeat('right');}
  options.previousY=pl.y;
}
if(progress[1]){
  release();
  if(state!=='successor'){capture('second-progress');mark('successor');}
  else if(stateAge()>1000){capture('second-stage-entry');stop=true;}
}
if(!actor&&!['successor','dead'].includes(state))options.missing=(options.missing||0)+1;
else options.missing=0;
if(options.missing>=12){release();capture('lost-actor');mark('dead');}
if(state==='dead'&&stateAge()>1000){capture('death-stable');stop=true;}
