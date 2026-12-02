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
if(count%3===0){
  let l=320,r=-1,t=180,b=-1,area=0;
  const islands=[[0,66],[174,210],[318,354],[462,498],[606,642],[750,786],[894,960]];
  for(let y=30;y<170;y++)for(let x=30;x<320;x++){
    if(y*3>=201&&y*3<=270&&islands.some(a=>x*3>=a[0]-15&&x*3<=a[1]+15))continue;
    if(terrain(x,y)){l=Math.min(l,x);r=Math.max(r,x);t=Math.min(t,y);b=Math.max(b,y);area++;}
  }
  q.bullet=area>12&&r-l<24&&b-t<24?{x:(l+r+1)*1.5,y:(t+b+1)*1.5,w:(r-l+1)*3,h:(b-t+1)*3}:null;
}
records.at(-1).projectile=q.bullet||null;
if(state==='start'){release();capture('entry');mark('approach-first');}
if(state==='approach-first'){
  brake(189);hover(165);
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
  if(r&&r[1]<363){capture('second-pressed');capture('bypass-third');mark('under-fourth');}
}
if(state==='press-third'){
  brake(447);hover(219);
  const r=range(234,480);
  if(q.thirdVisible&&r&&r[0]>=459){capture('third-pressed');mark('under-fourth');}
  if(stateAge()>5000){release();capture('third-layout');mark('inspect');stop=true;}
}
if(state==='under-fourth'){
  if(q.bullet&&pl&&q.bullet.x>pl.x-135&&q.bullet.x<pl.x+75&&
      Math.abs(q.bullet.y-(pl.y+15))<105&&!q.dodgeTarget){
    q.dodgeTarget=pl.y>270?135:402;
    capture(q.dodgeTarget===135?'dodge-up':'dodge-down');
  }
  if(q.dodgeTarget===135&&pl&&pl.y<180)q.roundFourth=true;
  if(q.dodgeTarget&&q.bullet&&pl&&q.bullet.x>pl.x+90)q.dodgeTarget=null;
  if(q.roundFourth&&pl&&pl.x>651&&pl.y>270)q.roundFourth=false;
  brake(q.roundFourth?666:621);hover(q.dodgeTarget||402);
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
  if(door){capture('door-visible');mark('return-high');}
  if(stateAge()>3500){release();capture('no-door-layout');mark('inspect');stop=true;}
}
if(state==='return-high'){
  brake(837);send('jump',true);
  if(pl&&pl.y<99){capture('high-return-start');mark('return-left');}
}
if(state==='return-left'){
  if(!q.returnDive&&q.bullet&&pl&&q.bullet.x<pl.x&&
      pl.x-q.bullet.x<360){
    q.returnDive=true;capture('return-dive');
  }
  brake(108);hover(q.returnDive?402:90);
  if(pl&&pl.x<120){capture('left-return-edge');mark('climb-left');}
}
if(state==='climb-left'){
  brake(108);send('jump',true);
  if(pl&&pl.y<162){capture('left-door-height');mark('exit');}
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
