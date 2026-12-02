const space=down=>window.dispatchEvent(new KeyboardEvent(down?'keydown':'keyup',{code:'Space',key:' ',keyCode:32,which:32,bubbles:true}));
if(state==='start'){capture('selected-second-door');space(true);mark('enter-second');}
if(state==='enter-second'&&count>=arrivalFrame+5){space(false);mark('await-second');}
if(state==='await-second'&&pl&&pl.w<30){capture('second-door-first-stage');mark('second-door-ready');stop=true;}
