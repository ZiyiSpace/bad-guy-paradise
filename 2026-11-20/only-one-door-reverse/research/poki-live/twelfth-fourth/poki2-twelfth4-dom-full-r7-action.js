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
const range=(y,x)=>rowMasks.find(r=>r.y===y)?.ranges.find(r=>r[0]<=x&&r[1]>x);
if(range(234,480)?.[0]<459)q.thirdVisible=true;
if(range(258,624))q.fourthVisible=true;
if(range(234,768)?.[1]>792)q.fifthVisible=true;
if(state==='start'){release();capture('entry');mark('approach-first');}
if(state==='approach-first'){
  brake(189);hover(135);
  if(pl&&pl.x>174&&!range(204,192)){capture('first-pressed');mark('cross-second');}
}
if(state==='cross-second'){
  brake(396);hover(135);
  if(pl&&pl.x>384){capture('right-of-second');mark('descend-second');}
}
if(state==='descend-second'){
  brake(396);hover(219);
  if(pl&&pl.y>=210){capture('at-second-side');mark('press-second');}
}
if(state==='press-second'){
  brake(357);hover(219);
  const r=range(234,336);
  if(r&&r[1]<363){capture('second-pressed');mark('press-third');}
}
if(state==='press-third'){
  brake(447);hover(219);
  const r=range(234,480);
  if(q.thirdVisible&&r&&r[0]>=459){capture('third-pressed');mark('under-fourth');}
  if(stateAge()>5000){release();capture('third-layout');mark('inspect');stop=true;}
}
if(state==='under-fourth'){
  brake(621);hover(291);
  if(pl&&pl.x>609&&pl.y>264){capture('below-fourth');mark('press-fourth');}
}
if(state==='press-fourth'){
  brake(621);send('jump',true);
  if(q.fourthVisible&&!range(258,624)&&stateAge()>500){
    capture('fourth-pressed');mark('cross-fifth');
  }
  if(stateAge()>5000){release();capture('fourth-layout');mark('inspect');stop=true;}
}
if(state==='cross-fifth'){
  brake(828);hover(291);
  if(pl&&pl.x>816){capture('right-of-fifth');mark('press-fifth');}
}
if(state==='press-fifth'){
  brake(789);hover(219);
  const r=range(234,768);
  if(q.fifthVisible&&r&&r[1]<795){capture('fifth-pressed');mark('find-door');}
  if(stateAge()>6500){release();capture('fifth-layout');mark('inspect');stop=true;}
}
if(state==='find-door'){
  brake(837);hover(150);
  if(door){capture('door-visible');mark('exit');}
  if(stateAge()>3500){release();capture('no-door-layout');mark('inspect');stop=true;}
}
if(state==='exit'){
  brake(door?door.x:915);hover(186);
  if(!pl){release();capture('door-disappear');mark('check-successor');}
  if(stateAge()>6000){release();capture('door-layout');mark('inspect');stop=true;}
}
if(state==='check-successor'&&stateAge()>2500){
  release();capture('successor-check');mark(progress[4]?'successor':'unconfirmed');stop=true;
}
if(count>30&&(!pl||pl.w>90)&&state!=='check-successor'){
  release();capture('actor-lost');mark('actor-lost');stop=true;
}
