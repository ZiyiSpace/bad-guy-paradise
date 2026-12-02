if(count===1){send('jump',true);mark('down-left');}
const legs=[
['down-left',125,367,'up-left'],['up-left',168,36,'down-middle'],
['down-middle',390,403,'up-center'],['up-center',480,36,'down-middle-right'],
['down-middle-right',560,403,'up-right'],['up-right',738,36,'down-door'],
['down-door',875,367,'door']
];
const leg=legs.find(l=>l[0]===state);
if(leg){
 steer(leg[1]);if(count-arrivalFrame===4)send('jump',false);
 const atSurface=pl&&(Math.abs(pl.y-leg[2])<2||(state==='up-center'&&pl.y>=36&&pl.y<=52));
 if(count-arrivalFrame>8&&pl&&pl.w<16&&pl.h>=27&&atSurface&&Math.abs(pl.x-leg[1])<10){
  release();if(leg[3]!=='door')send('jump',true);mark(leg[3]);
 }
}
if(state==='door')send('right',true);
if(count%15===0)images.push({state:'frame-'+count,pixels:ctx.getImageData(0,0,960,540)});
if((state==='down-door'||state==='door')&&missing>6&&lastSeen&&lastSeen.x>830&&lastSeen.y>310){release();mark('exit-transition');stop=true;}
if(count===370){release();mark('route-end');stop=true;}
