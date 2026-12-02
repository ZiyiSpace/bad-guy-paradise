if(state==='start'){
 window.dispatchEvent(new KeyboardEvent('keydown',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('retry');
}
if(state==='retry'&&stateAge()>100){
 window.dispatchEvent(new KeyboardEvent('keyup',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('ready');
}
if(state==='ready'&&stateAge()>650&&pl&&pl.x<150){capture('initial');send('right',true);mark('walk');}
if(['walk','edge-ride','top-walk','recess-enter','recess-jump','exit-right'].includes(state)&&count%12===0){send('left',false);send('right',false);send('right',true);}
if(state==='walk'&&pl&&pl.x>=370){capture('lift-right-edge');mark('edge-ride');}
if(state==='edge-ride'&&pl&&pl.w<35&&pl.y<=240){release();capture('after-center-gap');mark('center-ride');}
if(state==='center-ride'&&pl&&pl.w<35){if(count%12===0)release();steer(330);}
if(state==='center-ride'&&pl&&pl.w<35&&pl.y<135&&!options.spikesCaptured){options.spikesCaptured=true;capture('first-side-spikes');}
if(state==='center-ride'&&pl&&pl.w<35&&pl.y<=48){capture('first-lift-top');send('left',false);send('right',true);mark('top-walk');}
if(state==='top-walk'&&pl&&pl.w<35&&pl.x>=582){release();capture('second-lift-enter');mark('second-ride');}
if(state==='second-ride'&&pl&&pl.w<35){if(count%12===0)release();steer(582);}
if(state==='second-ride'&&pl&&pl.w<35&&pl.y>=144){capture('recess-attempt');release();send('right',true);mark('recess-enter');}
if(state==='recess-enter'&&pl&&pl.w<35&&pl.y>=213){send('jump',true);capture('jump-for-recess');mark('recess-jump');}
if(['recess-enter','recess-jump'].includes(state)&&pl&&pl.w<35&&pl.x>=651){release();capture('recess-arrival');mark('recess-wait');}
const secondEdge=platforms.find(p=>p.x<=540&&p.x+p.w>540);
const secondCenter=platforms.find(p=>p.x<=588&&p.x+p.w>588);
if(state==='recess-wait'&&secondEdge&&secondCenter&&secondEdge.y>=300&&Math.abs(secondEdge.y-secondCenter.y)<=3){
 capture('spike-returned-flat');send('left',true);mark('recess-leave');
}
if(state==='recess-leave'&&pl&&pl.w<35&&pl.x<=618){release();capture('recess-drop');mark('return-fall');}
if(state==='return-fall'&&pl&&pl.w<35&&pl.y>=240){send('right',true);capture('back-to-lift');mark('exit-right');}
if(state==='exit-right'&&pl&&pl.w<35&&pl.x>810&&!options.doorCaptured){options.doorCaptured=true;capture('door-approach');}
if(state==='exit-right'&&(!pl||pl.x>850)&&stateAge()>3000){release();capture('door-or-fall');mark('settle');}
if(state==='settle'&&stateAge()>1600){capture('next-stable');stop=true;}
if(['walk','edge-ride','center-ride','top-walk','second-ride','recess-enter','recess-jump','recess-wait','recess-leave','return-fall','exit-right'].includes(state)&&pl&&(pl.w>60||pl.h>70)){release();capture('particles');mark('failed');}
if(state==='failed'&&stateAge()>1400){capture('after-particles');stop=true;}
