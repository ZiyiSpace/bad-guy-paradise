if(count===1)mark('after-native-space');
if(count%5===0)images.push({state:'frame-'+count,pixels:ctx.getImageData(0,0,960,540)});
if(count===35){mark('visible-state-end');stop=true;}
