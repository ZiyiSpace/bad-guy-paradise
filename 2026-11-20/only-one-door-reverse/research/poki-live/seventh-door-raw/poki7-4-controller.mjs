const disk=await import('node:fs/promises');
let script=await disk.readFile('/tmp/poki7-2-controller.mjs','utf8');
script=script.replaceAll('poki7-2-controller','poki7-4-controller');
script=script.replace('for(let b=100;b<539;b++)','for(let b=35;b<539;b++)');
script=script.replace('if(d[n]<45&&d[n+1]<45&&d[n+2]<45)','if(d[n]<45&&d[n+1]<45&&d[n+2]<45&&!(a<126&&b<90)&&!(a>790&&b<70))');
script=script.replace("let state='spawn'","let state='drop'");
script=script.replace('    const pl=player();','    const pl=player();if(frameNo===1)send("right",true);');
const start=script.indexOf("    if(state==='spawn'");
const end=script.indexOf("    else if(state==='exit'",start);
script=script.slice(0,start)+`
    if(state==='drop'&&pl&&pl.y>170){send('right',false);send('left',true);state='shift-left';log('follow-first-left',pl);}
    else if(state==='shift-left'&&pl&&pl.x<=86){send('left',false);state='first-bounce';log('first-spring-position',pl);}
    else if(state==='first-bounce'&&pl&&pl.y>=345){send('right',true);state='steps';log('accelerate-as-first-spring-compresses',pl);}
    else if(state==='steps'&&pl&&pl.x>490){state='third';log('second-step-safe',pl);}
    else if(state==='third'&&pl){if(frameNo%12===0){send('jump',true);jumpFrame=frameNo;}if(pl.x>645){send('jump',false);state='high';log('high-step-safe',pl);}}
    else if(state==='high'&&pl&&pl.x>=716&&pl.y>=111){send('jump',true);jumpFrame=frameNo;state='exit';log('skip-hidden-final-spring',pl);}
`+script.slice(end);
await eval('(async()=>{'+script+'})()');
