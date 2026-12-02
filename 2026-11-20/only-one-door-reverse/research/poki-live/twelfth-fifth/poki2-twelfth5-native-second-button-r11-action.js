if(count===1)window.twelfthFifth={last:null,vx:0,vy:0,xs:[],ys:[],camera:options.camera||0};
const q=window.twelfthFifth;
const bandCenter=test=>{
  const hits=[];for(let y=12;y<176;y++)if(test(y))hits.push(y);
  const groups=[];
  for(const y of hits){
    const g=groups.at(-1);
    if(g&&y-g.at(-1)<=4)g.push(y);else groups.push([y]);
  }
  return groups.filter(g=>g.length>8&&g[0]>12&&g.at(-1)<175)
    .map(g=>(g[0]+g.at(-1)+1)*1.5);
};
if(q.camera>45){
  const candidates=bandCenter(y=>terrain(58,y)&&terrain(263,y)&&!terrain(40,y))
    .map(y=>y-18).filter(v=>Math.abs(v-q.camera)<120);
  if(candidates.length)q.camera=candidates.sort((a,b)=>Math.abs(a-q.camera)-Math.abs(b-q.camera))[0];
}
if(q.camera>300){
  const candidates=bandCenter(y=>(terrain(40,y)&&terrain(280,y)&&
      !terrain(140,y)&&!terrain(160,y)) ||
      (terrain(140,y)&&terrain(244,y)&&!terrain(58,y)))
    .map(y=>y+234).filter(v=>Math.abs(v-q.camera)<120);
  if(candidates.length)q.camera=candidates.sort((a,b)=>Math.abs(a-q.camera)-Math.abs(b-q.camera))[0];
}
if(q.camera>600){
  let bottom=null;
  for(let y=20;y<176;y++){
    if(terrain(40,y)&&terrain(100,y)&&terrain(250,y)&&!terrain(300,y))bottom=y+1;
    else if(bottom&&y-bottom>4)break;
  }
  if(bottom!==null&&Math.abs(bottom*3+540-q.camera)<120)q.camera=bottom*3+540;
}
if(q.camera>800){
  let bottom=null;
  for(let y=20;y<176;y++){
    if(terrain(100,y)&&terrain(250,y)&&!terrain(20,y))bottom=y+1;
    else if(bottom&&y-bottom>4)break;
  }
  if(bottom!==null&&Math.abs(bottom*3+684-q.camera)<120)q.camera=bottom*3+684;
}
for(let y=60;y<176;y++){
  if(terrain(40,y)&&terrain(100,y)&&terrain(140,y)&&!terrain(160,y)&&
      terrain(200,y)&&terrain(280,y)){
    q.camera=y*3-252;break;
  }
}
const worldY=pl?pl.y-q.camera:null;
if(pl&&q.last){
  const dt=(performance.now()-q.last.at)/1000;
  if(dt>0.005&&dt<0.15){
    q.xs.push((pl.x-q.last.x)/dt);if(q.xs.length>5)q.xs.shift();
    q.ys.push((worldY-q.last.y)/dt);if(q.ys.length>3)q.ys.shift();
  }
  q.vx=q.xs.reduce((a,b)=>a+b,0)/Math.max(1,q.xs.length);
  q.vy=q.ys.reduce((a,b)=>a+b,0)/Math.max(1,q.ys.length);
}
q.last=pl?{x:pl.x,y:worldY,at:performance.now()}:null;
records.at(-1).cameraOffset=q.camera;
records.at(-1).worldY=worldY;
const brake=x=>{
  if(!pl)return;
  const predicted=pl.x+q.vx*Math.abs(q.vx)/720;
  send('right',x-predicted>5);send('left',x-predicted<-5);
};
const hover=y=>{
  if(!pl)return;
  const predicted=worldY+q.vy*Math.abs(q.vy)/900;
  if(predicted<y-3)send('jump',false);if(predicted>y+3)send('jump',true);
};
if(state==='start'){release();capture(options.startState?'continuation-entry':'fifth-entry');mark(options.startState||'below-gap');}
if(state==='below-gap'){
  brake(474);hover(402);
  if(pl&&pl.x>459&&Math.abs(q.vx)<60){capture('below-middle-gap');mark('climb-gap');}
}
if(state==='climb-gap'){
  brake(474);send('jump',true);
  if(pl&&worldY<225){capture('through-gap');mark('left-of-saws');}
}
if(state==='left-of-saws'){
  brake(108);hover(180);
  if(pl&&pl.x<120){capture('left-of-saw-row');mark('climb-left');}
}
if(state==='climb-left'){
  brake(108);send('jump',true);
  if(worldY<-90){capture('above-first-saw-row');mark('center-of-upper-gap');}
}
if(state==='center-of-upper-gap'){
  brake(474);hover(-126);
  if(pl&&Math.abs(pl.x-474)<15&&Math.abs(q.vx)<60){
    capture('upper-gap-closed');mark('return-left-upper');
  }
}
if(state==='return-left-upper'){
  brake(108);hover(-126);
  if(pl&&pl.x<120){capture('left-of-closed-upper-row');mark('climb-upper-left');}
}
if(state==='climb-upper-left'){
  brake(108);send('jump',true);
  if(worldY<-330){capture('above-second-saw-row');mark('upper-door-approach');}
}
if(state==='upper-door-approach'){
  brake(420);hover(-360);
  if(pl&&Math.abs(pl.x-420)<15&&Math.abs(q.vx)<60){
    capture('left-of-upper-button');mark('climb-button-left');
  }
}
if(state==='climb-button-left'){
  brake(420);send('jump',true);
  if(worldY<-492){capture('above-upper-button');mark('land-upper-button');}
}
if(state==='land-upper-button'){
  const plate=options.buttonY||-432;
  brake(474);hover(plate-30);
  const row=Math.round((plate-9+q.camera)/3);
  if(row>12&&row<175&&terrain(160,row))q.capSeen=true;
  if(pl&&worldY>plate-45&&worldY<plate-18&&q.capSeen&&row>12&&row<175&&!terrain(160,row)){
    capture('upper-button-depressed');mark('plate-wait');
  }
  if(stateAge()>6000){release();capture('upper-button-layout');mark('inspect');stop=true;}
}
if(state==='plate-wait'){
  brake(474);send('jump',false);
  if(stateAge()>180){
    capture('after-upper-button');
    if(options.stopAfterButton){mark('inspect');stop=true;release();}
    else mark('right-of-open-bar');
  }
}
if(state==='right-of-open-bar'){
  brake(900);send('jump',true);
  if(pl&&pl.x>885&&Math.abs(q.vx)<60){
    capture('right-of-open-upper-bar');mark('climb-right-bar');
  }
}
if(state==='climb-right-bar'){
  brake(900);send('jump',true);
  if(worldY<-648){capture('above-open-upper-bar');mark('inspect');stop=true;release();}
}
if(state==='left-gap-second-bar'){
  brake(66);send('jump',true);
  if(pl&&pl.x<81&&Math.abs(q.vx)<60){
    capture('left-of-second-upper-bar');mark('climb-second-bar');
  }
}
if(state==='climb-second-bar'){
  brake(66);send('jump',true);
  if(worldY<-888){capture('above-second-button');mark('land-upper-button');}
}
if(count>30&&(!pl||pl.w>90)){
  release();capture('actor-lost');mark('actor-lost');stop=true;
}
