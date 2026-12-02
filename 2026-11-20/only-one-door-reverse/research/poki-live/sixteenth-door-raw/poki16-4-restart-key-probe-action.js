if(state==='start'){
source.dispatchEvent(new KeyboardEvent('keydown',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));
source.dispatchEvent(new KeyboardEvent('keyup',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));
mark('restart-key');capture('before-restart');
}
if(state==='restart-key'&&count>arrivalFrame+25){capture('after-restart-key');stop=true;}
