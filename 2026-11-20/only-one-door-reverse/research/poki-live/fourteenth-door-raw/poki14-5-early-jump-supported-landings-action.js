if(count===1){release();mark('ready');}
if(state==='ready'){
 send('space',count%12<3);
 if(pl&&pl.w<24&&pl.x>690&&pl.x<740&&pl.y===151){release();mark('start-wait');}
}
const legs=[
 ['start-wait','edge-1','jump-1',704,187,'land-1',622],
 ['land-1','edge-2','jump-2',632,223,'land-2',550],
 ['land-2','edge-3','jump-3',560,259,'land-3',478],
 ['land-3','edge-4','jump-4',488,295,'land-4',406],
 ['land-4','edge-5','jump-5',416,331,'leftmost-land',334]
];
const restingTargets={'land-1':622,'land-2':550,'land-3':478,'land-4':406,'leftmost-land':334};
if(restingTargets[state]!==undefined)steer(restingTargets[state]);
for(const leg of legs){
 if(state===leg[0]&&count-arrivalFrame>10){send('left',true);mark(leg[1]);}
 if(state===leg[1]){send('left',true);if(pl&&pl.w<30&&pl.x<=leg[3]){send('jump',true);mark(leg[2]);}}
 if(state===leg[2]){
  send('left',true);if(count-arrivalFrame>3)send('jump',false);
  if(pl&&pl.w<30&&pl.y>=leg[4]-2&&pl.y<=leg[4]+2&&pl.x<=leg[6]+8){release();mark(leg[5]);}
 }
}
if(state==='leftmost-land'&&count-arrivalFrame>10){send('left',true);mark('beyond-left-stair');}
if(state==='beyond-left-stair'){
 send('left',true);
 if(pl&&pl.w<30&&pl.x<=326){send('jump',true);mark('left-hidden-platform-jump');}
}
if(state==='left-hidden-platform-jump'){
 send('left',true);if(count-arrivalFrame>3)send('jump',false);
 if(pl&&pl.w<30&&pl.x<249){release();mark('left-hidden-platform');}
}
if(state==='left-hidden-platform'&&stateAge()>1800){release();mark('left-hidden-result');stop=true;}
if(missing>8&&state!=='ready'){release();mark('death');stop=true;}
if(count%15===0)images.push({state:'frame-'+count,pixels:ctx.getImageData(0,0,960,540)});
