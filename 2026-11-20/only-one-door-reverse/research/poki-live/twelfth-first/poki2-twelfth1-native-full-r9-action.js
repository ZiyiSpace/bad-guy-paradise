if(count===1)window.twelfthRoute={last:null,samples:[],vx:0,fourthSeen:false,fifthSeen:false};
const q=window.twelfthRoute;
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
const ranges=y=>rowMasks.find(r=>r.y===y)?.ranges||[];
const leftActive=()=>ranges(375).some(([a,b])=>a===0&&b>111);
const rightActive=()=>ranges(375).some(([a,b])=>b===960&&a<849);
const roofActive=x=>ranges(81).some(([a,b])=>a>x-30&&b<x+30&&b-a>=12);
if(state==='start'){release();capture('entry');mark('idle');}
if(state==='idle'&&pl&&stateAge()>300){send('jump',true);mark('roof');}
if(state==='roof'){
  send('jump',true);brake(732);
  if(leftActive()){capture('first-button-pressed');mark('return-left');}
}
if(state==='return-left'){
  send('jump',true);brake(120);
  if(pl&&Math.abs(pl.x-120)<14&&Math.abs(q.vx)<50){
    send('jump',false);capture('left-descent-start');mark('descend-left');
  }
}
if(state==='descend-left'){
  brake(120);if(pl&&pl.y>=339)brake(102);
  if(!leftActive()&&stateAge()>400){
    send('jump',true);capture('second-button-pressed');mark('return-right');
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
  brake(834);if(pl&&pl.y>=339)brake(846);
  if(!rightActive()&&stateAge()>400){
    send('jump',true);capture('third-button-pressed');mark('fourth-roof');
  }
}
if(state==='fourth-roof'){
  brake(480);send('jump',true);
  if(roofActive(480))q.fourthSeen=true;
  if(q.fourthSeen&&!roofActive(480)){
    send('jump',false);brake(228);capture('fourth-button-release');mark('fourth-escape');
  }
}
if(state==='fourth-escape'){
  send('jump',false);brake(228);
  if(stateAge()>650&&pl&&pl.y>=108){send('jump',true);mark('fifth-roof');}
}
if(state==='fifth-roof'){
  brake(228);send('jump',true);
  if(roofActive(228))q.fifthSeen=true;
  if(q.fifthSeen&&!roofActive(228)){
    send('jump',false);capture('fifth-button-release');mark('door-wait');
  }
}
if(state==='door-wait'){
  send('jump',false);brake(228);
  if(pl&&pl.y>=180)send('jump',true);
  if(door){capture('door-revealed');mark('door');}
  if(stateAge()>3500){release();capture('after-fifth-layout');stop=true;}
}
if(state==='door'){
  brake(door?door.x+door.w/2-6:891);
  if(pl&&pl.y<240)send('jump',false);
  if(pl&&pl.y>300&&pl.x<858)send('jump',true);
  if(!pl){release();capture('door-disappear');mark('successor');}
}
if(state==='successor'&&stateAge()>1100){release();capture('successor');stop=true;}
if(count>30&&(!pl||pl.w>90)&&state!=='successor'){
  release();capture('actor-lost');mark('actor-lost');stop=true;
}
