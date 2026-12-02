const pulse=(code,key,keyCode,down)=>window.dispatchEvent(new KeyboardEvent(down?'keydown':'keyup',{code,key,keyCode,which:keyCode,bubbles:true}));
if(state==='start'){capture('map-before-space');pulse('Space',' ',32,true);mark('space-down');}
if(state==='space-down'&&count>=arrivalFrame+8){pulse('Space',' ',32,false);mark('space-up');}
if(state==='space-up'&&stateAge()>1800){capture('map-after-space');stop=true;}
