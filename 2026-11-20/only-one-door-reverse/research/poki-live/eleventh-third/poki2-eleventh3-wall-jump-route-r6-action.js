const row=y=>rowMasks.find(r=>r.y===y)?.ranges||[];
const bridge=(y,l,r)=>row(y).some(([a,b])=>a<=l&&b>=r);
const landed=(x,floor)=>{
  const recent=records.slice(-3).map(r=>r.player);
  return pl&&pl.w<=27&&Math.abs(pl.x-x)<12&&stateAge()>260&&
    recent.every(p=>p&&p.y+p.h>=floor-9&&p.y+p.h<=floor+3)&&
    Math.max(...recent.map(p=>p.y))-Math.min(...recent.map(p=>p.y))<=3;
};
const jumpTo=(x,floor,next)=>{
  steer(x);send('jump',count-arrivalFrame<10);
  if(landed(x,floor)){release();mark(next);capture(next);}
};
if(state==='start'){release();mark(options.resumeTop?'wall-wait-off':options.resumeExisting?'middle-step-home':'bottom-wait-off');capture('initial');}
if(state==='wall-wait-off'&&!bridge(252,606,858)){mark('wall-wait-on');}
if(state==='wall-wait-on'&&bridge(252,606,858)){
  release();send('jump',true);mark('wall-hop');capture(state);
}
if(state==='wall-hop')jumpTo(768,216,'roof-hop-ready');
if(state==='roof-hop-ready'&&count-arrivalFrame>=2){
  send('jump',true);mark('roof-hop');capture(state);
}
if(state==='roof-hop')jumpTo(792,180,'roof-run');
if(state==='roof-run'){
  send('right',true);
  if(pl&&pl.x>=816){release();send('jump',true);mark('hop-876');capture(state);}
}
if(state==='bottom-wait-off'&&!bridge(396,0,282)){mark('bottom-wait-on');}
if(state==='bottom-wait-on'&&bridge(396,0,282)){mark('bottom-run');capture(state);}
if(state==='bottom-run'){
  send('right',true);
  if(pl&&pl.x>=258){release();send('jump',true);mark('hop-300');capture(state);}
}
if(state==='hop-300')jumpTo(300,360,'hop-336-ready');
if(state==='hop-336-ready'&&count-arrivalFrame>=2){
  send('jump',true);mark('hop-336');capture(state);
}
if(state==='hop-336')jumpTo(336,324,'middle-wait-off');
if(state==='middle-wait-off'&&!bridge(324,318,570)){mark('middle-wait-on');}
if(state==='middle-wait-on'&&bridge(324,318,570)){mark('middle-run');capture(state);}
if(state==='middle-run'){
  send('right',true);
  if(pl&&pl.x>=546&&options.probeMiddle){release();mark('moving-stair-probe');capture(state);}
  else if(pl&&pl.x>=546){release();mark('middle-step-home');capture(state);}
}
if(state==='middle-step-home'&&row(288).some(([l,r])=>l===570&&r===606)){
  release();send('jump',true);mark('hop-588');capture(state);
}
if(state==='moving-stair-probe'){
  if(stateAge()<600)steer(540);else release();
  if(count%12===0)capture('moving-stair-'+count);
  if(stateAge()>5000){release();capture('probe-end');stop=true;}
}
if(state==='hop-588')jumpTo(588,288,'hop-624-ready');
if(state==='hop-624-ready'&&count-arrivalFrame>=2){
  send('jump',true);mark('hop-624');capture(state);
}
if(state==='hop-624')jumpTo(624,252,'top-wait-off');
if(state==='top-wait-off'&&!bridge(252,606,858)){mark('top-wait-on');}
if(state==='top-wait-on'&&bridge(252,606,858)){mark('top-run');capture(state);}
if(state==='top-run'){
  send('right',true);
  if(pl&&pl.x>=732&&options.probeTop){release();mark('top-block-probe');capture(state);}
  else if(pl&&pl.x>=840){release();send('jump',true);mark('hop-876');capture(state);}
}
if(state==='top-block-probe'){
  if(stateAge()<600)steer(702);else release();
  if(count%12===0)capture('top-block-'+count);
  if(stateAge()>5000){release();capture('top-probe-end');stop=true;}
}
if(state==='hop-876')jumpTo(876,216,'hop-912-ready');
if(state==='hop-912-ready'&&count-arrivalFrame>=2){
  send('jump',true);mark('hop-912');capture(state);
}
if(state==='hop-912')jumpTo(912,180,'exit');
if(state==='exit')send('right',true);
if(progress[3]){release();mark('successor');capture(state);stop=true;}
if(pl&&(pl.w>70||pl.y>500)){release();mark('death-fall');capture(state);stop=true;}
