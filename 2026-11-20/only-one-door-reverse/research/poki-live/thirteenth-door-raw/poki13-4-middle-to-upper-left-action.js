if(count===1){send('jump',true);mark('up-from-middle');}
if(state==='up-from-middle'){
 steer(202);
 if(count-arrivalFrame===4)send('jump',false);
 if(pl&&pl.w<16&&pl.h>=27&&pl.y<=40&&pl.x>140&&pl.x<240){release();mark('upper-left-ready');stop=true;}
}
if(count%15===0)images.push({state:'frame-'+count,pixels:ctx.getImageData(0,0,960,540)});
if(count===180){release();mark('probe-end');stop=true;}
