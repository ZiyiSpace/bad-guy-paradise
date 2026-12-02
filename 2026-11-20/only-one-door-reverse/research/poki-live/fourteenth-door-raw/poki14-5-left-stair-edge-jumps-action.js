if(count===1){release();mark('ready');}
if(state==='ready'){
 send('space',count%12<3);
 if(pl&&pl.w<24&&pl.x>690&&pl.x<740&&pl.y===151){release();mark('start-wait');}
}
const legs=[
 ['start-wait','edge-1','jump-1',686,187,'land-1'],
 ['land-1','edge-2','jump-2',614,223,'land-2'],
 ['land-2','edge-3','jump-3',542,259,'land-3'],
 ['land-3','edge-4','jump-4',470,295,'land-4'],
 ['land-4','edge-5','jump-5',398,331,'leftmost-land']
];
for(const leg of legs){
 if(state===leg[0]&&stateAge()>250){send('left',true);mark(leg[1]);}
 if(state===leg[1]){send('left',true);if(pl&&pl.w<30&&pl.x<=leg[3]){send('jump',true);mark(leg[2]);}}
 if(state===leg[2]){
  send('left',true);if(count-arrivalFrame>3)send('jump',false);
  if(pl&&pl.w<30&&pl.y>=leg[4]-2&&pl.y<=leg[4]+2&&pl.x<leg[3]-42){release();mark(leg[5]);}
 }
}
if(state==='leftmost-land'&&stateAge()>1800){release();mark('leftmost-result');stop=true;}
if(missing>8&&state!=='ready'){release();mark('death');stop=true;}
if(count%15===0)images.push({state:'frame-'+count,pixels:ctx.getImageData(0,0,960,540)});
