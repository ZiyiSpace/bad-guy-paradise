if(pl&&pl.w<90){
  const d=lastPixels.data,seen=new Set(),components=[];
  const left=Math.max(0,Math.floor(pl.x/3)-6),right=Math.min(319,Math.ceil((pl.x+pl.w)/3)+6),
    top=Math.max(12,Math.floor(pl.y/3)-6),bottom=Math.min(179,Math.ceil((pl.y+pl.h)/3)+6);
  const black=(x,y)=>{const n=(y*320+x)*4;return d[n]<25&&d[n+1]<25&&d[n+2]<25;};
  for(let y=top;y<=bottom;y++)for(let x=left;x<=right;x++){
    const start=y*320+x;if(seen.has(start)||!black(x,y))continue;
    const queue=[[x,y]];seen.add(start);let l=x,r=x,t=y,b=y,area=0;
    for(let i=0;i<queue.length;i++){
      const [u,v]=queue[i];area++;l=Math.min(l,u);r=Math.max(r,u);t=Math.min(t,v);b=Math.max(b,v);
      for(const [du,dv]of [[-1,0],[1,0],[0,-1],[0,1],[-1,-1],[1,-1],[-1,1],[1,1]]){
        const a=u+du,c=v+dv,key=c*320+a;
        if(a<left||a>right||c<top||c>bottom||seen.has(key)||!black(a,c))continue;
        seen.add(key);queue.push([a,c]);
      }
    }
    if(r-l+1<=8&&b-t+1>=8&&b-t+1<=14&&area>=15)
      components.push({x:l*3,y:t*3,w:(r-l+1)*3,h:(b-t+1)*3,area});
  }
  if(components.length)pl=components.sort((a,b)=>b.area-a.area)[0];
  records.at(-1).bodyEstimate=pl;
}
if(count===1)window.twelfthFifth={last:null,vx:0,vy:0,xs:[],ys:[],camera:options.camera||0,
  activePlate:options.buttonY||-432};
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
if(q.camera>1050){
  let bottom=null;
  for(let y=20;y<176;y++){
    if(terrain(40,y)&&terrain(100,y)&&terrain(250,y)&&terrain(300,y))bottom=y+1;
    else if(bottom&&y-bottom>4)break;
  }
  if(bottom!==null&&bottom<176&&Math.abs(bottom*3+1044-q.camera)<180)q.camera=bottom*3+1044;
  const baffles=bandCenter(y=>terrain(160,y)&&!terrain(145,y)||terrain(160,y)&&!terrain(170,y));
  const estimates=[];
  for(const center of baffles)for(let i=0;i<12;i++){
    const value=center+1080+108*i-18;
    if(Math.abs(value-q.camera)<42)estimates.push(value);
  }
  if(estimates.length)q.camera=estimates.sort((a,b)=>Math.abs(a-q.camera)-Math.abs(b-q.camera))[0];
}
for(let y=60;q.camera<500&&y<176;y++){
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
  brake(108);hover(150);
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
  const plate=q.activePlate;
  brake(474);hover(plate-30);
  const row=Math.round((plate-9+q.camera)/3);
  if(row>12&&row<175&&terrain(160,row))q.capSeen=true;
  if(pl&&Math.abs(pl.x-474)<24&&worldY>plate-45&&worldY<plate-18&&q.capSeen&&row>12&&row<175&&!terrain(160,row)){
    capture('upper-button-depressed');mark('plate-wait');
  }
  if(stateAge()>6000){release();capture('upper-button-layout');mark('inspect');stop=true;}
}
if(state==='upper-second-approach'){
  brake(420);hover(-930);
  if(pl&&Math.abs(pl.x-420)<15&&Math.abs(q.vx)<60&&worldY<-895){
    capture('above-second-button-left');mark('land-upper-button');
  }
}
if(state==='plate-wait'){
  brake(474);send('jump',false);
  if(stateAge()>180){
    capture('after-upper-button');
    if(options.stopAfterButton){mark('inspect');stop=true;release();}
    else if(q.activePlate===-828)mark('maze-entry');
    else mark('right-of-open-bar');
  }
}
if(state==='maze-entry'){
  brake(510);send('jump',true);
  if(worldY<-1104){capture('above-maze-first-baffle');mark('maze-first-landing');}
}
if(state==='maze-first-landing'){
  brake(450);hover(-1122);
  if(pl&&Math.abs(pl.x-450)<15&&Math.abs(q.vx)<60){
    capture('maze-first-landing-layout');q.mazeIndex=1;q.mazeSide=450;mark('maze-climb');
  }
}
if(state==='maze-climb'){
  q.mazeIndex??=1;q.mazeSide??=450;
  brake(q.mazeSide);send('jump',true);
  if(worldY<-1080-108*q.mazeIndex-39){
    capture('maze-baffle-'+q.mazeIndex+'-cleared');mark('bait-maze-switch');
  }
}
if(state==='bait-maze-switch'){
  brake(490);hover(-1233);
  const row=Math.round((-1278+q.camera)/3);
  if(row>12&&row<176&&terrain(160,row)&&!terrain(145,row)){
    capture('second-maze-baffle-switched');mark('climb-maze-left');
  }
}
if(state==='climb-maze-left'){
  brake(444);send('jump',true);
  if(worldY<-1431){capture('final-door-chamber');mark('maze-door');}
}
if(state==='maze-door'){
  brake(402);hover(-1434);
  if(stateAge()>4500){capture('door-result');mark('inspect');release();stop=true;}
}
if(state==='maze-cross'){
  const target=q.mazeSide===450?510:450;
  brake(target);hover(-1080-108*q.mazeIndex-45);
  if(pl&&Math.abs(pl.x-target)<15&&Math.abs(q.vx)<60){
    capture('maze-baffle-'+q.mazeIndex+'-crossed');
    q.mazeSide=target;q.mazeIndex++;
    if(q.mazeIndex>5){mark('inspect');release();stop=true;}
    else mark('maze-climb');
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
  if(worldY<-681){capture('above-open-upper-bar');mark('bait-upper-cannon');}
}
if(state==='bait-upper-cannon'){
  brake(810);send('jump',true);
  if(pl&&pl.x<825&&Math.abs(q.vx)<80){
    capture('upper-cannon-baited');mark('retreat-upper-cannon');
  }
}
if(state==='retreat-upper-cannon'){
  brake(900);send('jump',true);
  if(pl&&pl.x>885&&Math.abs(q.vx)<80){
    capture('returned-to-right-opening');mark('wait-right-cannon');
  }
}
if(state==='wait-right-cannon'){
  brake(900);hover(-550);
  if(stateAge()>4200){capture('right-cannon-wave-passed');mark('reclimb-right-bar');}
}
if(state==='reclimb-right-bar'){
  brake(900);send('jump',true);
  if(worldY<-681){capture('return-after-wave');mark('left-gap-second-bar');}
}
if(state==='left-gap-second-bar'){
  brake(66);send('jump',true);
  if(pl&&pl.x<81&&Math.abs(q.vx)<60){
    capture('left-of-second-upper-bar');mark('climb-second-bar');
  }
}
if(state==='climb-second-bar'){
  brake(66);send('jump',true);
  if(worldY<-888){
    capture('above-second-button');q.activePlate=-828;q.capSeen=false;mark('upper-second-approach');
  }
}
if(count>30&&(!pl||pl.w>90)){
  release();capture('actor-lost');mark('actor-lost');stop=true;
}
