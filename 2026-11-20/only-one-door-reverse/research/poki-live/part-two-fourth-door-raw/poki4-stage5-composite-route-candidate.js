if(state==='start'){send('retry',true);mark('prepare');}
if(state==='prepare'&&stateAge()>100){send('retry',false);mark('ready');}
if(state==='ready'&&pl&&pl.w<30&&pl.h<45&&stateAge()>800){capture('initial');send('right',true);mark('trigger');}
if(state==='trigger'&&pl&&pl.w<30&&pl.x>=120){release();capture('stop-walking');mark('ride');}
if(state==='ride'&&pl&&pl.w<30&&pl.h<45&&pl.x>=651){capture('before-lower-right-gear');send('right',true);send('jump',true);mark('lower-hop');}
if(state==='lower-hop'&&pl&&pl.w<30&&pl.h<45&&pl.x>=738){release();capture('after-lower-hop');mark('center-ride');}
if(state==='center-ride'&&pl&&pl.w<30&&pl.h<45){
  const board=coloredObjects.filter(q=>q.w>140&&q.w/q.h>1.25&&q.area>2000&&q.area<8000).sort((a,b)=>b.w-a.w)[0];
  if(board){if(count%12===0){send('left',false);send('right',false);}steer(board.x+board.w/2-6);}
  else release();
  if(pl.y<250&&board&&board.x<735&&stateAge()>3000){release();capture('upper-return');mark('upper-1');}
}
const upperGear=(n)=>{
  const peaks=[];
  for(let i=24;i<218;){
    if(!terrain(i,61)||!terrain(i,71)){i++;continue;}
    const first=i;while(i<218&&terrain(i,61)&&terrain(i,71))i++;
    if(i-first>=2&&i-first<=12)peaks.push((first+i-1)*1.5);
  }
  records.at(-1).upperGearPeaks=peaks;
  if(n===2&&peaks.length){
    peaks.sort((a,b)=>Math.abs(a-(options.midGear??480))-Math.abs(b-(options.midGear??480)));
    options.midGear=peaks[0];return peaks[0];
  }
  const limits={1:[680,760],2:[420,620],3:[150,360]}[n],groups=[];
  for(let x=Math.floor(limits[0]/3);x<Math.floor(limits[1]/3);){
    if(!terrain(x,61)){x++;continue;}
    const first=x;while(x<Math.floor(limits[1]/3)&&terrain(x,61))x++;
    if(x-first>=3&&x-first<=12)groups.push((first+x)*1.5);
  }
  return groups[0]??{1:732,2:552,3:null}[n];
};
if(/^upper-[12]$/.test(state)&&pl&&pl.w<30&&pl.h<45){
  const n=Number(state.at(-1)),gear=upperGear(n);
  if(n===3&&gear===null&&pl.x<300){capture('left-gear-disappeared');mark('door-ride');}
  else if(gear!==null&&pl.x<=gear+39){options.routeGear=gear;capture('before-upper-gear-'+n+'-at-'+Math.round(gear));send('left',true);send('jump',true);mark('upper-hop-'+n);}
}
if(state==='upper-3'&&pl&&pl.w<30&&pl.h<45){
  const gear=upperGear(2);
  if(gear>pl.x&&gear-pl.x<48){options.routeGear=gear;capture('before-middle-return-dodge-at-'+Math.round(gear));send('right',true);send('jump',true);mark('return-dodge');}
}
if(state==='return-dodge'&&pl&&pl.w<30&&pl.h<45){
  const gear=upperGear(2);
  if(pl.y<145)send('jump',false);
  if(pl.x>=gear+39){release();capture('after-middle-return-dodge');mark('return-recenter');}
}
if(state==='return-recenter'&&pl&&pl.w<30&&pl.h<45){
  const gear=upperGear(2);
  const board=coloredObjects.filter(q=>q.w>140&&q.w/q.h>1.25&&q.area>2000&&q.area<8000).sort((a,b)=>b.w-a.w)[0];
  if(board&&board.x<=105&&pl.x>300){release();capture('final-board-stopped');send('left',true);mark('approach-last-gear');}
  else if(board&&gear<board.x+board.w/2-36){
    if(count%12===0){send('left',false);send('right',false);}steer(board.x+board.w/2-6);
    if(Math.abs(pl.x-(board.x+board.w/2-6))<10){release();capture('return-recentered');mark('door-ride');}
  }
}
if(state==='approach-last-gear'&&pl&&pl.w<30&&pl.h<45&&pl.x<=303){capture('before-final-gear');send('jump',true);mark('last-gear-hop');}
if(state==='last-gear-hop'&&pl&&pl.w<30&&pl.h<45){
  if(pl.y<145)send('jump',false);
  if(pl.x<=219){release();capture('after-final-gear');mark('land-after-last-gear');}
}
if(state==='land-after-last-gear'&&pl&&pl.w<30&&pl.h<45&&pl.y>=150&&stateAge()>350){send('left',true);mark('approach-door-gap');}
if(state==='approach-door-gap'&&pl&&pl.w<30&&pl.h<45&&pl.x<=114){capture('before-door-gap');send('jump',true);mark('door-hop');}
if(state==='door-hop'&&pl&&pl.w<30&&pl.h<45&&pl.y<145)send('jump',false);
if(state==='door-hop'&&pl&&pl.w<30&&pl.h<45&&pl.x<=48){release();capture('at-door');mark('door-result');}
if(state==='door-result'&&stateAge()>4000){capture('post-win-successor');stop=true;}
if(/^upper-hop-[123]$/.test(state)&&pl&&pl.w<30&&pl.h<45&&pl.x<=options.routeGear-45){const n=state.at(-1);release();capture('after-upper-hop-'+n);mark('recenter-'+n);}
if(/^recenter-[123]$/.test(state)&&pl&&pl.w<30&&pl.h<45){
  const n=Number(state.at(-1)),gear=upperGear(n)??228;
  const board=coloredObjects.filter(q=>q.w>140&&q.w/q.h>1.25&&q.area>2000&&q.area<8000).sort((a,b)=>b.w-a.w)[0];
  if(board&&board.x+board.w/2<gear-30){
    if(count%12===0){send('left',false);send('right',false);}steer(board.x+board.w/2-6);
    if(Math.abs(pl.x-(board.x+board.w/2-6))<10){release();capture('recentered-'+n);mark(n<3?'upper-'+(n+1):'door-ride');}
  }
}
if(state==='door-ride'&&pl&&pl.w<30&&pl.h<45&&pl.x<100){capture('approach-left-door');send('left',true);mark('door-entry');}
if(state==='door-entry'&&stateAge()>1200){release();capture('door-entry-result');mark('successor-observe');}
if(state==='successor-observe'&&stateAge()>1600){capture('stable-successor');stop=true;}
if(['trigger','lower-hop','upper-hop-1','upper-hop-2','upper-hop-3','return-dodge','approach-last-gear','last-gear-hop','approach-door-gap','door-hop','door-entry'].includes(state)&&count%12===0){
  if(held.has('left')){send('left',false);send('left',true);}
  if(held.has('right')){send('right',false);send('right',true);}
}
if(!['start','prepare','ready','death-animation','door-result','door-entry','successor-observe'].includes(state)&&pl&&pl.w>100&&pl.h>70){release();mark('death-animation');capture('death-animation');}
if(state==='death-animation'&&stateAge()>1500){capture('stable-failure');stop=true;}
