if(count===1){release();mark('settle');}
if(state==='settle'&&stateAge()>250){send('right',true);send('jump',true);mark('jump-center-spikes');}
if(state==='jump-center-spikes'&&count-arrivalFrame>3)send('jump',false);
if(state==='jump-center-spikes'&&pl&&pl.w<30&&pl.x>570){release();mark('right-column');}
if(state==='right-column'&&stateAge()>3000){release();mark('right-column-result');stop=true;}
if(missing>8){release();mark('death');stop=true;}
if(count%20===0)images.push({state:'frame-'+count,pixels:ctx.getImageData(0,0,960,540)});
