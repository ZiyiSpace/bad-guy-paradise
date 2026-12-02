if(count===1){mark('approach');send('left',true);}
if(pl&&state==='approach'&&pl.x<625){send('jump',true);mark('entry-jump');}
if(pl&&state==='entry-jump'&&pl.x<555){release();mark('entry-land');}
if(state==='entry-land'&&count-arrivalFrame>22){mark('entry-result');stop=true;}
if(state.startsWith('hop-')){
 const target=Number(state.slice(4));
 if(count-arrivalFrame>3)steer(target);
 if(count-arrivalFrame===3)images.push({state:'jump-start-'+target,png:copy.toDataURL('image/png')});
 if(count-arrivalFrame>13)send('jump',false);
 if(pl&&Math.abs(pl.x-target)<8&&pl.y>=293&&pl.y<300&&count-arrivalFrame>18){
  release();mark('land-'+target);
 }
 if(target===111&&pl&&pl.x<145){send('left',false);send('right',true);mark('reverse-before-last-roof');}
}
if(/^land-\d+$/.test(state)&&count-arrivalFrame>7){
 const previous=Number(state.slice(5));
 if(previous>111){mark('hop-'+(previous-72));send('jump',true);}
 else{mark('left-result');stop=true;}
}
if(state==='reverse-before-last-roof'){
 steer(183);if(count-arrivalFrame>8)send('jump',false);
 if((count-arrivalFrame)%4===0)images.push({state:'reverse-'+(count-arrivalFrame),png:copy.toDataURL('image/png')});
 if(count-arrivalFrame>45){release();mark('reverse-result');stop=true;}
}
if(missing===2&&count>25&&lastSeen&&state!=='reverse-before-last-roof'){release();mark('missing-player');stop=true;}
