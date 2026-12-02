if(count===1){release();mark('ready');}
if(state==='ready'){
 send('space',count%12<3);
 if(pl&&pl.w<24&&pl.x>690&&pl.x<740&&pl.y>=150&&pl.y<=152){release();mark('start-wait');}
}
const legs=[
 ['start-wait','edge-1','jump-1','landing-1',686,622,187,'land-1',606,642],
 ['land-1','edge-2','jump-2','landing-2',614,550,223,'land-2',534,570],
 ['land-2','edge-3','jump-3','landing-3',542,478,259,'land-3',462,498],
 ['land-3','edge-4','jump-4','landing-4',470,406,295,'land-4',390,426],
 ['land-4','edge-5','jump-5','landing-5',398,334,331,'leftmost-land',318,354]
];
for(const leg of legs){
 if(state===leg[0]&&count-arrivalFrame>8){send('left',true);mark(leg[1]);}
 if(state===leg[1]){send('left',true);if(pl&&pl.w<30&&pl.x<=leg[4]){send('jump',true);mark(leg[2]);}}
 if(state===leg[2]){
  send('left',true);if(count-arrivalFrame>2)send('jump',false);
  if(pl&&pl.w<30&&pl.x<=leg[5]){release();mark(leg[3]);}
 }
 if(state===leg[3]){
  if(pl&&pl.w<30&&pl.x+pl.w>leg[8]&&pl.x<leg[9]&&pl.y>=leg[6]-2&&pl.y<=leg[6]+2&&lastSeen&&Math.abs(pl.y-lastSeen.y)<2){release();mark(leg[7]);}
 }
}
if(state==='leftmost-land'&&count-arrivalFrame>20){release();mark('leftmost-result');stop=true;}
if(missing>8&&state!=='ready'){release();mark('death');stop=true;}
