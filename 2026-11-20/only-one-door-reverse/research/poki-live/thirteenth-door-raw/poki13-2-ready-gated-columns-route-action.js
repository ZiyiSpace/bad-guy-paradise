if(count===1){mark('ready');send('right',true);}
if(state==='ready')send('right',true);
if(state==='ready'&&pl&&pl.x>=76){send('jump',true);mark('up-1');}
const legs=[
['up-1',145,72,'down-1'],['down-1',220,331,'up-2'],
['up-2',325,72,'down-2'],['down-2',400,331,'up-3'],
['up-3',505,72,'down-3'],['down-3',580,331,'up-4'],
['up-4',685,72,'down-4'],['down-4',760,331,'up-5'],
['up-5',890,36,'down-5'],['down-5',890,331,'door']
];
const leg=legs.find(l=>l[0]===state);
if(leg){
 steer(leg[1]);
 if(count-arrivalFrame===4)send('jump',false);
 if(count-arrivalFrame>8&&pl&&pl.w<16&&pl.h>=27&&Math.abs(pl.y-leg[2])<2&&Math.abs(pl.x-leg[1])<6){
  release();if(leg[3]!=='door')send('jump',true);mark(leg[3]);
 }
}
if(state==='door')send('right',true);
if(count%25===0)images.push({state:'frame-'+count,pixels:ctx.getImageData(0,0,960,540)});
if(pl&&pl.w>=10&&pl.w<25&&pl.h>20&&progress[2]){release();mark('third-ready');stop=true;}
if(count===480){release();mark('route-end');stop=true;}
