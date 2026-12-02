if(count===1){release();mark('settle');}
if(state==='settle'&&stateAge()>250){send('right',true);send('jump',true);mark('return-stair-jump');}
if(state==='return-stair-jump'){send('right',true);if(count-arrivalFrame>3)send('jump',false);}
if(state==='return-stair-jump'&&pl&&pl.w<30&&pl.x>399){release();mark('return-stair-stop');}
if(state==='return-stair-stop'&&stateAge()>1700){release();mark('return-result');stop=true;}
if(missing>8){release();mark('death');stop=true;}
if(count%10===0)images.push({state:'frame-'+count,pixels:ctx.getImageData(0,0,960,540)});
