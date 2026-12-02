if(count===1){send('left',true);mark('left-return');}
if(state==='left-return'&&pl&&pl.w<30&&pl.x<620){release();mark('upper-middle-stop');}
if(state==='upper-middle-stop'&&stateAge()>350){send('left',true);mark('upper-door-run');}
if((state==='upper-door-run'||state==='left-return')&&missing>7){release();mark(lastSeen&&lastSeen.x<125?'exit-transition':'death');stop=true;}
if(count%20===0)images.push({state:'frame-'+count,pixels:ctx.getImageData(0,0,960,540)});
