if(count===1){release();mark('start-wait');}
if(state==='start-wait'&&stateAge()>300){send('right',true);send('jump',true);mark('apparent-door-jump');}
if(state==='apparent-door-jump'){send('right',true);if(count-arrivalFrame>3)send('jump',false);}
if(state==='apparent-door-jump'&&pl&&pl.w<30&&pl.x>822){release();mark('apparent-door-stop');}
if(state==='apparent-door-stop'&&stateAge()>1500){release();mark('probe-result');stop=true;}
if(missing>8){release();mark('death-or-exit');stop=true;}
if(count%10===0)images.push({state:'frame-'+count,pixels:ctx.getImageData(0,0,960,540)});
