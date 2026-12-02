const disk=await import('node:fs/promises');
let script=await disk.readFile('/tmp/poki7-2-controller.mjs','utf8');
script=script.replaceAll('poki7-2-controller','poki7-4-end-controller');
script=script.replace('for(let b=100;b<539;b++)','for(let b=35;b<539;b++)');
script=script.replace('if(d[n]<45&&d[n+1]<45&&d[n+2]<45)','if(d[n]<45&&d[n+1]<45&&d[n+2]<45&&!(a<126&&b<90)&&!(a>790&&b<70))');
script=script.replace("let state='spawn'","let state='back'");
script=script.replace('    const pl=player();','    const pl=player();if(frameNo===1)send("left",true);');
const start=script.indexOf("    if(state==='spawn'");
const end=script.indexOf("    else if(state==='exit'",start);
script=script.slice(0,start)+`
    if(state==='back'&&pl&&pl.x<=545){send('left',false);send('right',true);send('jump',true);jumpFrame=frameNo;state='advance';log('return-and-jump-from-third-spring',pl);}
    else if(state==='advance'&&pl&&pl.x>=645){send('jump',false);state='high';log('high-step-safe',pl);}
    else if(state==='high'&&pl&&pl.x>=716&&pl.y>=111){send('jump',true);jumpFrame=frameNo;state='exit';log('skip-hidden-final-spring',pl);}
`+script.slice(end);
await eval('(async()=>{'+script+'})()');
