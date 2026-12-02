if(count===1)window.twelfthSecond={last:null,samples:[],vx:0};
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
if(state==='start'){release();capture('entry');mark('lift');}
if(state==='lift'){
  send('jump',true);brake(360);
  if(pl&&pl.x>=330){capture('column-approach');mark('column');}
}
if(state==='column'){
  brake(360);hover(300);
  if(pl&&pl.y>=288){capture('column-lower-layout');mark('under-column');}
}
if(state==='under-column'){
  brake(720);hover(324);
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
