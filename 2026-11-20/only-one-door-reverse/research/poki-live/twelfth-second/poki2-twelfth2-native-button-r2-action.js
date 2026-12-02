if(count===1)window.twelfthSecond={last:null,samples:[],vx:0,buttonSeen:false};
const q=window.twelfthSecond;
if(pl&&q.last){
  const dt=(performance.now()-q.last.at)/1000;
  if(dt>0.005&&dt<0.15){q.samples.push((pl.x-q.last.x)/dt);if(q.samples.length>5)q.samples.shift();}
  q.vx=q.samples.reduce((a,b)=>a+b,0)/Math.max(1,q.samples.length);
}
q.last=pl?{x:pl.x,at:performance.now()}:null;
const brake=x=>{
  if(!pl)return;
  const predicted=pl.x+q.vx*Math.abs(q.vx)/720;
  send('right',x-predicted>6);send('left',x-predicted<-6);
};
const hover=y=>{
  if(pl){if(pl.y<y-30)send('jump',false);if(pl.y>y+30)send('jump',true);}
};
const buttonActive=()=>rowMasks.find(r=>r.y===288)?.ranges
  .some(([a,b])=>a>=420&&a<453&&b<=510);
if(state==='start'){release();capture('entry');send('jump',true);mark('lift');}
if(state==='lift'){
  hover(150);brake(360);
  if(pl&&pl.x>=330){capture('column-approach');mark('column');}
}
if(state==='column'){
  brake(435);hover(273);
  if(buttonActive())q.buttonSeen=true;
  if(q.buttonSeen&&!buttonActive()){
    capture('column-button-pressed');mark('under-column');
  }
}
if(state==='under-column'){
  brake(720);hover(348);
  if(pl&&pl.x>525){capture('column-passed');mark('exit-approach');}
}
if(state==='exit-approach'){
  brake(780);hover(150);
  if(pl&&pl.x>=750&&Math.abs(q.vx)<70){capture('gate-approach');mark('gate');}
}
if(state==='gate'){
  brake(900);hover(150);
  if(!pl){release();capture('door-disappear');mark('successor');}
  if(stateAge()>5000){release();capture('gate-wait-layout');stop=true;}
}
if(state==='successor'&&stateAge()>1100){release();capture('successor');stop=true;}
if(count>30&&(!pl||pl.w>90)&&state!=='successor'){
  release();capture('actor-lost');mark('actor-lost');stop=true;
}
