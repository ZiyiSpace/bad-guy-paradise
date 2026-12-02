if(count===1){send('right',true);mark('restart-key');}
if(count===2)send('right',false);
if(state==='restart-key'&&count>8&&pl&&pl.x<80&&pl.y>325&&pl.y<335&&pl.w<25){mark('ready');send('right',true);}
if(state==='ready'&&pl&&pl.x>=86){send('jump',true);mark('up-1');}
const legs=[
['up-1',215,36,'down-1'],['down-1',280,331,'up-2'],
['up-2',420,36,'down-2'],['down-2',490,331,'up-3'],
['up-3',630,36,'down-3'],['down-3',700,331,'up-4'],
['up-4',875,36,'down-4'],['down-4',875,331,'door']
];
const leg=legs.find(l=>l[0]===state);
if(leg){
 steer(leg[1]);
 if(count-arrivalFrame===4)send('jump',false);
 if(state==='up-4'&&pl&&pl.x>760&&pl.y<135&&count-arrivalFrame>8){release();send('jump',true);mark('down-4');}
 if(count-arrivalFrame>8&&pl&&pl.w<16&&pl.h>=27&&Math.abs(pl.y-leg[2])<2&&Math.abs(pl.x-leg[1])<6){
  release();if(leg[3]!=='door')send('jump',true);mark(leg[3]);
 }
}
if(state==='door')send('right',true);
if(count%20===0&&count>15)images.push({state:'frame-'+count,pixels:ctx.getImageData(0,0,960,540)});
if(pl&&pl.w<25&&progress[1]){release();mark('second-ready');stop=true;}
if(count===400){release();mark('route-end');stop=true;}
