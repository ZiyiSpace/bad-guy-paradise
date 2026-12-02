if(count===1)window.twelfthFourth={last:null,samples:[],vx:0,seen:false};
const q=window.twelfthFourth;
if(pl&&q.last){
  const dt=(performance.now()-q.last.at)/1000;
  if(dt>0.005&&dt<0.15){q.samples.push((pl.x-q.last.x)/dt);if(q.samples.length>5)q.samples.shift();}
  q.vx=q.samples.reduce((a,b)=>a+b,0)/Math.max(1,q.samples.length);
}
q.last=pl?{x:pl.x,at:performance.now()}:null;
const brake=target=>{
  if(!pl)return;
  const predicted=pl.x+Math.sign(q.vx)*q.vx*q.vx/720;
  send('right',target-predicted>6);send('left',target-predicted<-6);
};
const active=(rowMasks.find(r=>r.y===81)?.ranges||[])
  .some(([a,b])=>a>=450&&b<=510&&b-a>=12);
if(active)q.seen=true;
if(state==='start'){release();capture('right-entry');send('jump',true);mark('fourth-roof');}
if(state==='fourth-roof'){
  brake(480);send('jump',true);
  if(q.seen&&!active){capture('fourth-button-pressed');mark('after-fourth');}
}
if(state==='after-fourth'){
  send('jump',true);brake(480);
  if(door){capture('visible-door');mark('door');}
  else if(stateAge()>1500){capture('next-button-layout');mark('park');}
}
if(state==='park'){
  brake(891);
  if(pl&&pl.x>861)send('jump',false);
  if(pl&&pl.y>=294&&Math.abs(pl.x-891)<12){release();capture('right-parked');stop=true;}
}
if(state==='door'){
  brake(door?door.x+door.w/2-6:891);
  if(pl&&pl.x>858)send('jump',false);
  if(!pl){release();capture('door-disappear');mark('successor');}
}
if(state==='successor'&&stateAge()>900){release();capture('successor');stop=true;}
if(count>30&&!pl&&state!=='successor'){release();capture('missing-actor');mark('missing-actor');stop=true;}
