if(state==='start'){
  window.dispatchEvent(new KeyboardEvent('keydown',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('retry');
}
if(state==='retry'&&stateAge()>100){
  window.dispatchEvent(new KeyboardEvent('keyup',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('ready');
}
if(state==='ready'&&stateAge()>650){capture('initial');send('left',true);mark('upper-approach');}
if(state==='upper-approach'&&pl&&pl.x<580){capture('upper-takeoff');send('jump',true);mark('upper-jump');}
if(state==='upper-jump'&&stateAge()>220){send('jump',false);mark('cross-upper');}
if(state==='cross-upper'&&pl&&pl.x<420){capture('upper-cleared');mark('left-shaft');}
if(state==='left-shaft'&&pl&&pl.x<180){send('left',false);capture('shaft-entry');mark('fall-shaft');}
if(state==='fall-shaft'&&pl&&pl.y>340){send('right',true);capture('lower-return');mark('lower-approach');}
if(state==='lower-approach'&&pl&&pl.x>550){send('right',false);capture('lower-trap-approach');mark('observe-lower');}
if(state==='observe-lower'&&stateAge()>1200){capture('lower-observed');stop=true;}
if(!['ready','retry','start'].includes(state)&&pl&&(pl.w>60||pl.h>70)){release();capture('particles');mark('failed');}
if(state==='failed'&&stateAge()>800)stop=true;
