if(count===1){mark('ready');}
if(state==='ready'){
 send('right',true);
 if(pl&&pl.w>=10&&pl.w<25&&pl.h>=24&&pl.x>=40&&pl.x<66&&pl.y>=365&&pl.y<=368){
  send('jump',true);mark('up-1');
 }
}
const legs=[
['up-1',125,72,'down-1'],['down-1',230,403,'up-2'],
['up-2',338,72,'down-2'],['down-2',448,403,'up-3'],
['up-3',555,72,'down-3'],['down-3',660,403,'up-4'],
['up-4',796,72,'down-4'],['down-4',876,367,'door']
];
const leg=legs.find(l=>l[0]===state);
if(leg){
 if(state!=='down-4')steer(leg[1]);
 if(count-arrivalFrame===4)send('jump',false);
 const landed=pl&&(state==='up-4'?(pl.y>=228&&pl.y<250):Math.abs(pl.y-leg[2])<2);
 if(count-arrivalFrame>8&&pl&&pl.w<16&&pl.h>=27&&landed&&Math.abs(pl.x-leg[1])<10){
  release();if(leg[3]!=='door')send('jump',true);mark(leg[3]);
 }
}
if(state==='door')send('right',true);
if(count%20===0)images.push({state:'frame-'+count,pixels:ctx.getImageData(0,0,960,540)});
if((state==='down-4'||state==='door')&&missing>6&&lastSeen&&lastSeen.x>825&&lastSeen.y>180){release();mark('exit-transition');stop=true;}
if(pl&&pl.w>=10&&pl.w<25&&pl.h>20&&progress[3]){release();mark('fourth-ready');stop=true;}
if(count===430){release();mark('route-end');stop=true;}
