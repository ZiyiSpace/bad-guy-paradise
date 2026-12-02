const landed=(x,floor)=>{
  const recent=records.slice(-3).map(r=>r.player);
  return pl&&pl.w<=27&&Math.abs(pl.x-x)<12&&stateAge()>260&&
    recent.every(p=>p&&Math.abs(p.y+p.h-floor)<=6)&&
    Math.max(...recent.map(p=>p.y))-Math.min(...recent.map(p=>p.y))<=3;
};
const jumpTo=(x,floor,next)=>{
  steer(x);send('jump',count-arrivalFrame<12);
  if(landed(x,floor)){release();mark(next);capture(next);}
};
if(state==='start'){release();mark('idle');capture('initial');}
if(state==='idle'&&stateAge()>1600){mark('walk-left');capture(state);}
if(state==='walk-left'){
  send('left',true);
  if(pl&&pl.x<=840){release();mark('hop-696');send('jump',true);capture(state);}
}
if(state==='hop-696')jumpTo(696,144,'probe-landed');
if(state==='probe-landed'){release();stop=true;}
if(pl&&(pl.w>70||pl.y>500)){release();mark('death-fall');capture(state);stop=true;}
if(progress[4]){release();mark('successor');capture(state);stop=true;}
