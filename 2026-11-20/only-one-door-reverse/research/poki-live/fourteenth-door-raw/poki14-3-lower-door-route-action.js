if(count===1){release();mark('lower-wait');}
if(state==='lower-wait'&&stateAge()>300){send('right',true);mark('lower-door-run');}
if(state==='lower-door-run')send('right',true);
if(state==='lower-door-run'&&pl&&pl.w<30&&pl.x>609){send('jump',true);mark('lower-right-jump');}
if(state==='lower-right-jump'){send('right',true);if(count-arrivalFrame>3)send('jump',false);}
if(state==='lower-right-jump'&&missing>5){release();mark('exit-transition');stop=true;}
if(missing>8){release();mark('death');stop=true;}
if(count%12===0)images.push({state:'frame-'+count,pixels:ctx.getImageData(0,0,960,540)});
