const disk=await import('node:fs/promises');
let script=await disk.readFile('/tmp/poki7-2-controller.mjs','utf8');
script=script.replace("let state='spawn'","let state='aim'");
script=script.replaceAll('poki7-2-controller','poki7-5-controller');
script=script.replace('  const player=()=>{','  let lastPixels; const player=()=>{');
script=script.replace('    let x=960,right=-1,y=540,bottom=-1;','    lastPixels=d; let x=960,right=-1,y=540,bottom=-1;');
script=script.replace("  let state='aim'",`  let padIndex=0,stable=0,lastPads='';
  const bars=()=>{const d=lastPixels,out=[];for(let x=246;x<714;x++){const n=(430*960+x)*4;if(d[n]>150&&d[n]<235&&d[n+1]>50&&d[n+1]<120&&d[n+2]<65){const start=x;while(x<714){const i=(430*960+x)*4;if(!(d[i]>150&&d[i]<235&&d[i+1]>50&&d[i+1]<120&&d[i+2]<65))break;x++;}if(x-start>=30&&x-start<=45)out.push({x:start-9,w:54});}}return out;};
  let state='aim'`);
const start=script.indexOf("    if(state==='spawn'");
const end=script.indexOf("    else if(state==='exit'",start);
script=script.slice(0,start)+`
    if(state==='spawn'&&pl&&pl.x<150&&pl.y>285){log('spawn',pl);send('right',true);state='approach';}
    else if(state==='approach'&&pl&&pl.x>=212){send('jump',true);jumpFrame=frameNo;state='aim';log('jump-to-shifted-first-spring',pl);}
    else if(state==='aim'&&pl){const pads=bars();const positions=JSON.stringify(pads.map(p=>p.x));stable=positions===lastPads?stable+1:0;lastPads=positions;const pad=pads[padIndex];
      if(pad){const delta=pad.x+pad.w/2-(pl.x+pl.w/2);send('right',delta>6);send('left',delta<-6);
        if(pl.y>348)landed=true;
        if(landed&&stable>=10&&previous&&previous.y>=330&&pl.y<330){log('stable-spring-bounce-'+padIndex,pl);padIndex++;landed=false;if(padIndex===4){send('left',false);send('right',true);state='exit';log('last-bounce-to-door',pl);}}
      }
    }
`+script.slice(end);
await eval('(async()=>{'+script+'})()');
