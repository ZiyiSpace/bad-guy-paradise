if(state==='start'){
  capture('before-reset');
  window.dispatchEvent(new KeyboardEvent('keydown',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));
  mark('retry');
}
if(state==='retry'&&stateAge()>100){
  window.dispatchEvent(new KeyboardEvent('keyup',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));
  mark('settle');
}
if(state==='settle'&&stateAge()>2500){capture('stable-original-fourth-reset');stop=true;}
