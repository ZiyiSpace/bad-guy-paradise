if(count===1)window.twelfthSecondDynamic={last:null,samples:[],vx:0,seen:false,presses:0};
const q=window.twelfthSecondDynamic;
if(pl&&q.last){
  const dt=(performance.now()-q.last.at)/1000;
  if(dt>0.005&&dt<0.15){q.samples.push((pl.x-q.last.x)/dt);if(q.samples.length>5)q.samples.shift();}
  q.vx=q.samples.reduce((a,b)=>a+b,0)/Math.max(1,q.samples.length);
}
q.last=pl?{x:pl.x,at:performance.now()}:null;
const brake=x=>{
  if(!pl)return;
  const predicted=pl.x+q.vx*Math.abs(q.vx)/720;
  send('right',x-predicted>5);send('left',x-predicted<-5);
};
const hover=y=>{
  if(pl){if(pl.y<y-18)send('jump',false);if(pl.y>y+18)send('jump',true);}
};
const solid=(x,y)=>{
  const n=(Math.round(y/3)*320+Math.round(x/3))*4;
  return d[n]===78&&d[n+1]===13&&d[n+2]===105;
};
const sideButton=side=>{
  const ys=[];
  for(let y=60;y<405;y+=3)if(solid(side==='left'?450:507,y))ys.push(y);
  return ys.length?{y:ys.reduce((a,b)=>a+b,0)/ys.length}:null;
};
let bottom=108;
for(let y=105;y<411;y+=3)if(solid(480,y))bottom=y+3;
const leftButton=sideButton('left'),rightButton=sideButton('right');
if(state==='start'){release();capture('entry');send('jump',true);mark('left-button');}
if(state==='left-button'||state==='right-button'){
  const side=state==='left-button'?'left':'right',button=side==='left'?leftButton:rightButton;
  brake(side==='left'?447:501);
  hover(button?button.y-15:Math.min(bottom-33,330));
  if(button)q.seen=true;
  if(q.seen&&!button&&stateAge()>500){
    q.presses++;q.seen=false;capture(side+'-button-'+q.presses+'-pressed');
    if(!solid(825,156))mark('exit');
    else mark(side==='left'?'cross-right':'cross-left');
  }
}
if(state==='cross-right'||state==='cross-left'){
  const right=state==='cross-right',target=right?516:435;
  send('jump',false);
  brake(pl&&pl.y<bottom+6?(right?435:516):target);
  if(pl&&pl.y>=bottom+6)hover(Math.min(bottom+20,360));
  if(pl&&(right?pl.x>=504:pl.x<=438)){
    capture('under-column-'+q.presses);q.seen=false;mark(right?'right-button':'left-button');
  }
}
if(state==='exit'){
  brake(897);hover(150);
  if(!pl){release();capture('door-disappear');mark('successor');}
  if(stateAge()>10000){release();capture('gate-layout');stop=true;}
}
if(state==='successor'&&stateAge()>1100){release();capture('successor');stop=true;}
if(count>30&&(!pl||pl.w>90)&&state!=='successor'){
  release();capture('actor-lost');mark('actor-lost');stop=true;
}
