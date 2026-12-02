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
if(state==='land-3'&&pl&&pl.x<=342){release();capture('last-safe-platform-alignment');mark('last-platform-wait');}
if(state==='last-platform-wait'&&pl&&pl.y>=328&&pl.y<=335&&pl.x>318&&pl.x<375){
capture('last-safe-platform-landed');send('right',true);mark('return-right');}
if(state==='return-right'&&pl&&pl.x<100){capture('second-horizontal-wrap');mark('opened-left-cage');}
if(state==='opened-left-cage'&&missing>2){release();capture('exit-transition');mark('exit-transition');}
if(state==='exit-transition'&&pl&&pl.w>8&&pl.w<35&&pl.h>18&&pl.h<45&&stateAge()>900){
capture('next-stage-initial');stop=true;}
if(!['start','prepare','ready','exit-transition'].includes(state)&&pl&&(pl.w>42||pl.h>48)){capture('death-burst');stop=true;}
