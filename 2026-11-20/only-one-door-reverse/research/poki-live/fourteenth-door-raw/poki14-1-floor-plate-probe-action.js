if(count===1){mark('initial');send('right',true);}
if(state==='initial'&&pl&&pl.x>865){release();mark('plate-approach');}
if(state==='plate-approach'&&stateAge()>350){send('right',true);mark('step-on-plate');}
if(state==='step-on-plate'&&stateAge()>2400){release();mark('probe-end');stop=true;}
if(count%20===0)images.push({state:'frame-'+count,pixels:ctx.getImageData(0,0,960,540)});
