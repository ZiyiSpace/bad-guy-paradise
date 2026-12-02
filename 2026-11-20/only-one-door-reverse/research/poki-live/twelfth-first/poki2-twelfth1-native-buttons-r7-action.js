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
const leftActive=()=>ranges(375).some(([a,b])=>a===0&&b>111);
const rightActive=()=>ranges(375).some(([a,b])=>b===960&&a<849);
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
    send('jump',true);capture('left-button-pressed');mark('return-right');
  }
}
if(state==='return-right'){
  brake(834);
  if(pl&&pl.y<=120)send('jump',false);
  if(pl&&pl.y>=180)send('jump',true);
  if(pl&&Math.abs(pl.x-834)<14&&Math.abs(q.vx)<50){
    send('jump',false);capture('right-descent-start');mark('descend-right');
  }
}
if(state==='descend-right'){
  brake(834);
  if(pl&&pl.y>=339)brake(846);
  if(!rightActive()&&stateAge()>400){
    send('jump',true);capture('right-button-pressed');mark('door-approach');
  }
}
if(state==='door-approach'){
  brake(door?door.x+door.w/2-6:891);
  if(pl&&pl.y<=240)send('jump',false);
  if(pl&&pl.y>=330)send('jump',true);
  if(!pl){release();capture('door-disappear');mark('successor-wait');}
}
if(state==='successor-wait'&&stateAge()>900){release();capture('successor');stop=true;}
if(count>30&&!pl&&state!=='idle'&&state!=='successor-wait'){release();capture('missing-actor');mark('missing-actor');stop=true;}
