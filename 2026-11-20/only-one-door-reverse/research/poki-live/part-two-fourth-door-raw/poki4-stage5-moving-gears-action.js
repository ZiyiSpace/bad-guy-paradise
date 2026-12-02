if(state==='start'){send('retry',true);mark('prepare');}
if(state==='prepare'&&stateAge()>100){send('retry',false);mark('ready');}
if(state==='ready'&&pl&&pl.w<30&&pl.h<45&&stateAge()>800){capture('initial');send('right',true);mark('trigger');}
if(state==='trigger'&&pl&&pl.w<30&&pl.x>=120){release();capture('stop-walking');mark('ride');}
if(state==='ride'&&pl&&pl.w<30&&pl.h<45&&pl.x>=651){capture('before-lower-right-gear');send('right',true);send('jump',true);mark('lower-hop');}
if(state==='lower-hop'&&stateAge()>470){release();capture('after-lower-hop');mark('center-ride');}
if(state==='center-ride'&&pl&&pl.w<30&&pl.h<45){
  const board=coloredObjects.filter(q=>q.w>80&&q.area>2000).sort((a,b)=>b.area-a.area)[0];
  if(board){if(count%12===0){send('left',false);send('right',false);}steer(board.x+board.w/2-6);}
  if(pl.y<250&&board&&board.x<735&&stateAge()>3000){release();capture('upper-return');mark('upper-1');}
}
const upperGear=(n)=>{
  const limits={1:[680,760],2:[420,620],3:[150,360]}[n],groups=[];
  for(let x=Math.floor(limits[0]/3);x<Math.floor(limits[1]/3);){
    if(!terrain(x,61)){x++;continue;}
    const first=x;while(x<Math.floor(limits[1]/3)&&terrain(x,61))x++;
    if(x-first>=3&&x-first<=12)groups.push((first+x)*1.5);
  }
  return groups[0]??{1:732,2:552,3:228}[n];
};
if(/^upper-[123]$/.test(state)&&pl&&pl.w<30&&pl.h<45){
  const n=Number(state.at(-1)),gear=upperGear(n);
  if(pl.x<=gear+39){capture('before-upper-gear-'+n+'-at-'+Math.round(gear));send('left',true);send('jump',true);mark('upper-hop-'+n);}
}
if(/^upper-hop-[123]$/.test(state)&&stateAge()>470){const n=state.at(-1);release();capture('after-upper-hop-'+n);mark('recenter-'+n);}
if(/^recenter-[123]$/.test(state)&&pl&&pl.w<30&&pl.h<45){
  const n=Number(state.at(-1)),gear=upperGear(n);
  const board=coloredObjects.filter(q=>q.w>80&&q.area>2000).sort((a,b)=>b.area-a.area)[0];
  if(board&&board.x+board.w/2<gear-30){
    if(count%12===0){send('left',false);send('right',false);}steer(board.x+board.w/2-6);
    if(Math.abs(pl.x-(board.x+board.w/2-6))<10){release();capture('recentered-'+n);mark(n<3?'upper-'+(n+1):'door-ride');}
  }
}
if(state==='door-ride'&&pl&&pl.w<30&&pl.h<45&&pl.x<100){capture('approach-left-door');send('left',true);mark('door-entry');}
if(state==='door-entry'&&stateAge()>1200){release();capture('door-entry-result');mark('successor-observe');}
if(state==='successor-observe'&&stateAge()>1600){capture('stable-successor');stop=true;}
if(!['start','prepare','ready','death-animation','door-entry','successor-observe'].includes(state)&&pl&&pl.w>100&&pl.h>70){release();mark('death-animation');capture('death-animation');}
if(state==='death-animation'&&stateAge()>1500){capture('stable-failure');stop=true;}
