const disk=await import('node:fs/promises');
let script=await disk.readFile('/tmp/poki7-2-controller.mjs','utf8');
script=script.replaceAll('poki7-2-controller','poki7-3-controller');
script=script.replace('  const player=()=>{','  let lastPixels; const player=()=>{');
script=script.replace('    let x=960,right=-1,y=540,bottom=-1;','    lastPixels=d; let x=960,right=-1,y=540,bottom=-1;');
script=script.replace("  let state='spawn'",`  const spring=()=>{const d=lastPixels;for(let y=340;y<400;y++)for(let x=211;x<750;x++){const n=(y*960+x)*4;if(d[n]>150&&d[n]<235&&d[n+1]>50&&d[n+1]<120&&d[n+2]<65){const start=x;while(x<750){const i=(y*960+x)*4;if(!(d[i]>150&&d[i]<235&&d[i+1]>50&&d[i+1]<120&&d[i+2]<65))break;x++;}if(x-start>=48&&x-start<=60)return{x:start,w:x-start};}}return null;};
  let state='spawn'`);
const start=script.indexOf("    if(state==='spawn'");
const end=script.indexOf("    else if(state==='exit'",start);
script=script.slice(0,start)+`
    if(state==='spawn'&&pl&&pl.x<150&&pl.y>250){log('spawn',pl);send('right',true);state='approach';}
    else if(state==='approach'&&pl&&pl.x>=220){state='follow';log('board-moving-spring',pl);}
    else if(state==='follow'&&pl){const pad=spring();if(pad){const delta=pad.x+pad.w/2-(pl.x+pl.w/2);send('right',delta>6);send('left',delta<-6);if(pad.x>=680&&pl.y<245){send('left',false);send('right',true);state='exit';log('final-bounce-to-door',pl);}}}
`+script.slice(end);
await eval('(async()=>{'+script+'})()');
