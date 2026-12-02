const rect=source.getBoundingClientRect(),mx=195*rect.width/960,my=423*rect.height/540;
const evt=(type,down)=>source.dispatchEvent(new MouseEvent(type,{clientX:mx,clientY:my,button:0,buttons:down?1:0,bubbles:true}));
if(state==='start'){capture('before-back');evt('mousemove',false);evt('mousedown',true);mark('back-down');}
if(state==='back-down'&&count>=arrivalFrame+6){evt('mouseup',false);evt('click',false);mark('back-up');}
if(state==='back-up'&&stateAge()>1800){capture('after-back');stop=true;}
