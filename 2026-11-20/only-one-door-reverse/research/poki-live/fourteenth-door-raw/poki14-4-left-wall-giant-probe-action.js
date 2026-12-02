if(count===1){release();mark('start-wait');}
if(state==='start-wait'&&stateAge()>250){send('left',true);mark('drop-left-wall');}
if(state==='drop-left-wall')send('left',true);
if(state==='drop-left-wall'&&pl&&pl.w<30&&pl.x<50){release();mark('left-wall-wait');}
if(state==='left-wall-wait'&&stateAge()>6000){release();mark('wall-wait-result');stop=true;}
if(missing>8){release();mark('death');stop=true;}
if(count%15===0)images.push({state:'frame-'+count,pixels:ctx.getImageData(0,0,960,540)});
