if(count===1)window.twelfthThirdAround={last:null,vx:0,vy:0,xs:[],ys:[]};
const q=window.twelfthThirdAround;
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
if(state==='start'){release();capture('entry');mark('left-under-T');}
if(state==='left-under-T'){
  brake(108);hover(330);
  if(pl&&pl.x<120){capture('left-edge');mark('ascend-left');}
}
if(state==='ascend-left'){
  brake(108);send('jump',true);
  if(pl&&pl.y<111){capture('above-T');mark('across-top');}
}
if(state==='across-top'){
  brake(840);hover(108);
  if(pl&&pl.x>=828){capture('right-edge');mark('descend-right');}
}
if(state==='descend-right'){
  brake(840);hover(360);
  if(pl&&pl.y>=336){capture('right-below-T');mark('exit');}
}
if(state==='exit'){
  brake(543);hover(366);
  if(door&&door.x<450){capture('door-moved-left');mark('climb-right-back');}
  if(stateAge()>15000){release();capture('exit-layout');stop=true;}
}
if(state==='climb-right-back'){
  brake(840);send('jump',true);
  if(pl&&pl.y<111){capture('above-T-return');mark('return-left');}
}
if(state==='return-left'){
  brake(108);hover(108);
  if(pl&&pl.x<120){capture('left-edge-return');mark('descend-left');}
}
if(state==='descend-left'){
  brake(108);hover(360);
  if(pl&&pl.y>=336){capture('left-below-T');mark('exit-left');}
}
if(state==='exit-left'){
  brake(405);hover(366);
  if(!pl){release();capture('door-disappear');mark('check-successor');}
  if(stateAge()>15000){release();capture('left-exit-layout');stop=true;}
}
if(state==='check-successor'&&stateAge()>1200){
  release();capture('successor-check');
  mark(progress[3]?'successor':'unconfirmed-disappearance');stop=true;
}
if(count>30&&(!pl||pl.w>90)&&state!=='check-successor'){
  release();capture('actor-lost');mark('actor-lost');stop=true;
}
