if(state==='start'){send('space',true);mark('prepare');}
if(state==='prepare'&&count>arrivalFrame+2){release();mark('ready');}
if(state==='ready'&&pl&&pl.x>25&&pl.x<95&&pl.y>315&&pl.y<355&&pl.w>8&&pl.h>18){
capture('initial');send('left',true);mark('exit-left-window');}
if(state==='exit-left-window'&&pl&&pl.x>850){capture('horizontal-wrap');mark('right-platform');}
const launch={ 'right-platform':866,'land-1':686,'land-2':506 };
const landing={ 'jump-1':730,'jump-2':550,'jump-3':370 };
const names=['right-platform','land-1','land-2'];
if(launch[state]!==undefined&&pl&&pl.x<=launch[state]){
send('jump',true);capture(state+'-takeoff');mark('jump-'+(names.indexOf(state)+1));}
if(landing[state]!==undefined&&pl&&pl.x<=landing[state]){
const n=Number(state.slice(-1));send('jump',false);capture(state+'-ending');mark('land-'+n);}
if(state==='land-3'&&pl&&pl.x<=260){release();capture('safe-final-gap');mark('gap-loop');}
if(state==='gap-loop'&&pl&&lastSeen&&pl.y<40&&lastSeen.y>400){
capture('final-vertical-wrap');send('left',true);mark('door-left');}
if(state==='door-left'&&pl&&pl.x<=190){release();capture('door-alignment');mark('door-wait');}
if(state==='door-wait'&&missing>2){capture('exit-transition');mark('exit-transition');}
if(state==='exit-transition'&&pl&&pl.w>8&&pl.w<35&&pl.h>18&&pl.h<45&&stateAge()>900){
capture('next-stage-initial');stop=true;}
if(!['start','prepare','ready','exit-transition'].includes(state)&&pl&&(pl.w>42||pl.h>48)){capture('death-burst');stop=true;}
