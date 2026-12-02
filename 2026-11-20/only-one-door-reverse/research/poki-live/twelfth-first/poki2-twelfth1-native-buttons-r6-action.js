if(count===1)window.twelfthButtons={last:null,samples:[],vx:0};
const q=window.twelfthButtons;
if(pl&&q.last){
  const dt=(performance.now()-q.last.at)/1000;
  if(dt>0.005&&dt<0.15){q.samples.push((pl.x-q.last.x)/dt);if(q.samples.length>5)q.samples.shift();}
  q.vx=q.samples.reduce((a,b)=>a+b,0)/Math.max(1,q.samples.length);
}
q.last=pl?{x:pl.x,at:performance.now()}:null;
const brake=target=>{
  if(!pl)return;
  const predicted=pl.x+Math.sign(q.vx)*q.vx*q.vx/720;
  const delta=target-predicted;
  send('right',delta>6);send('left',delta<-6);
};
const ranges=y=>rowMasks.find(r=>r.y===y)?.ranges||[];
const leftActive=()=>ranges(375).some(([a,b])=>a===0&&b>102);
if(state==='start'){release();capture('entry');mark('idle');}
if(state==='idle'&&pl&&stateAge()>300){send('jump',true);mark('roof');}
if(state==='roof'){
  send('jump',true);brake(732);
  if(leftActive()){capture('ceiling-button-pressed');mark('return-left');}
}
if(state==='return-left'){
  send('jump',true);brake(120);
  if(pl&&Math.abs(pl.x-120)<14&&Math.abs(q.vx)<50){
    send('jump',false);capture('left-descent-start');mark('descend-left');
  }
}
if(state==='descend-left'){
  brake(120);
  if(pl&&pl.y>=339){brake(102);}
  if(!leftActive()&&stateAge()>400){
    send('jump',true);capture('left-button-pressed');mark('inspect-next');
  }
}
if(state==='inspect-next'){
  send('jump',true);brake(156);
  if(pl&&pl.y<=210){release();capture('next-button-layout');stop=true;}
}
if(count>30&&!pl&&state!=='idle'){release();capture('missing-actor');mark('missing-actor');stop=true;}
