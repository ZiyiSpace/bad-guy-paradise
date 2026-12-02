if(count===1)window.twelfthSecondDynamic={last:null,samples:[],ys:[],vx:0,vy:0,
  seen:false,presses:0,bars:5,side:'left',lastButton:null};
const q=window.twelfthSecondDynamic;
if(pl&&q.last){
  const dt=(performance.now()-q.last.at)/1000;
  if(dt>0.005&&dt<0.15){
    q.samples.push((pl.x-q.last.x)/dt);if(q.samples.length>5)q.samples.shift();
    q.ys.push((pl.y-q.last.y)/dt);if(q.ys.length>3)q.ys.shift();
  }
  q.vx=q.samples.reduce((a,b)=>a+b,0)/Math.max(1,q.samples.length);
  q.vy=q.ys.reduce((a,b)=>a+b,0)/Math.max(1,q.ys.length);
}
q.last=pl?{x:pl.x,y:pl.y,at:performance.now()}:null;
const brake=x=>{
  if(!pl)return;
  const predicted=pl.x+q.vx*Math.abs(q.vx)/720;
  send('right',x-predicted>5);send('left',x-predicted<-5);
};
const hover=y=>{
  if(pl){
    const predicted=pl.y+q.vy*Math.abs(q.vy)/900;
    if(predicted<y-3)send('jump',false);if(predicted>y+3)send('jump',true);
  }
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
const bars=[825,840,855,873,888].filter(x=>solid(x,156)).length;
if(state==='start'){release();capture('entry');send('jump',true);mark('left-button');}
if(state==='left-button'||state==='right-button'){
  const side=state==='left-button'?'left':'right',button=side==='left'?leftButton:rightButton;
  brake(side==='left'?447:501);
  if(button){q.seen=true;q.lastButton={y:button.y,bottom};}
  hover(button?button.y-15:q.lastButton?
    q.lastButton.y+bottom-q.lastButton.bottom-15:Math.min(bottom-33,330));
  if(bars<q.bars&&stateAge()>200){
    q.bars=bars;q.side=side;
    q.presses++;q.seen=false;q.crossStarted=false;capture(side+'-button-'+q.presses+'-pressed');
    if(!bars)mark('exit');else mark('next-button');
  }else if(!button&&(side==='left'?rightButton:leftButton)&&stateAge()>180){
    q.crossStarted=false;q.lastButton=null;
    capture('button-relocated-'+q.presses);
    mark(side==='left'?'cross-right':'cross-left');
  }
}
if(state==='next-button'){
  brake(q.side==='left'?447:501);
  hover(q.lastButton?q.lastButton.y+bottom-q.lastButton.bottom-15:bottom-33);
  if(stateAge()>350&&(leftButton||rightButton)){
    const next=leftButton?'left':'right';q.seen=false;q.lastButton=null;
    if(next===q.side)mark(next+'-button');
    else mark(next==='left'?'cross-left':'cross-right');
  }
}
if(state==='cross-left'&&q.presses===4&&rightButton&&!leftButton){
  q.lastButton=null;send('left',false);send('right',true);send('jump',true);
  capture('final-button-relocation-turn');mark('right-button');
}
if(state==='cross-right'||state==='cross-left'){
  const right=state==='cross-right',target=right?516:435;
  if(pl&&pl.y>=bottom+3)q.crossStarted=true;
  if(q.crossStarted){send('jump',true);brake(target);}
  else{send('jump',false);brake(right?435:516);}
  if(pl&&(right?pl.x>=504:pl.x<=438)){
    capture('under-column-'+q.presses);q.seen=false;q.lastButton=null;mark(right?'right-button':'left-button');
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
