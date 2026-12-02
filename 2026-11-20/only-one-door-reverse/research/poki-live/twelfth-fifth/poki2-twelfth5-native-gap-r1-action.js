if(count===1)window.twelfthFifth={last:null,vx:0,vy:0,xs:[],ys:[]};
const q=window.twelfthFifth;
if(pl&&q.last){
  const dt=(performance.now()-q.last.at)/1000;
  if(dt>0.005&&dt<0.15){
    q.xs.push((pl.x-q.last.x)/dt);if(q.xs.length>5)q.xs.shift();
    q.ys.push((pl.y-q.last.y)/dt);if(q.ys.length>3)q.ys.shift();
  }
  q.vx=q.xs.reduce((a,b)=>a+b,0)/Math.max(1,q.xs.length);
  q.vy=q.ys.reduce((a,b)=>a+b,0)/Math.max(1,q.ys.length);
}
q.last=pl?{x:pl.x,y:pl.y,at:performance.now()}:null;
const brake=x=>{
  if(!pl)return;
  const predicted=pl.x+q.vx*Math.abs(q.vx)/720;
  send('right',x-predicted>5);send('left',x-predicted<-5);
};
const hover=y=>{
  if(!pl)return;
  const predicted=pl.y+q.vy*Math.abs(q.vy)/900;
  if(predicted<y-3)send('jump',false);if(predicted>y+3)send('jump',true);
};
if(state==='start'){release();capture('fifth-entry');mark('below-gap');}
if(state==='below-gap'){
  brake(474);hover(402);
  if(pl&&pl.x>459&&Math.abs(q.vx)<60){capture('below-middle-gap');mark('climb-gap');}
}
if(state==='climb-gap'){
  brake(474);send('jump',true);
  if(pl&&pl.y<210){capture('through-gap');mark('above-gap');}
}
if(state==='above-gap'){
  brake(480);hover(180);
  if(stateAge()>1200){capture('upper-room');mark('inspect');stop=true;release();}
}
if(count>30&&(!pl||pl.w>90)){release();capture('actor-lost');mark('actor-lost');stop=true;}
