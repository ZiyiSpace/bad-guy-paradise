if(count===1)window.twelfthFourth={last:null,vx:0,vy:0,xs:[],ys:[]};
const q=window.twelfthFourth;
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
if(state==='start'){release();capture('entry');mark('cross-second');}
if(state==='cross-second'){
  brake(396);hover(135);
  if(pl&&pl.x>384){
    capture('right-of-second');mark('descend-second');
  }
}
if(state==='descend-second'){
  brake(396);hover(219);
  if(pl&&pl.y>=210){capture('at-second-side');mark('press-second');}
}
if(state==='press-second'){
  brake(357);hover(219);
  if(stateAge()>4000){release();capture('second-layout');mark('inspect');stop=true;}
}
if(count>30&&(!pl||pl.w>90)){
  release();capture('actor-lost');mark('actor-lost');stop=true;
}
