const mouse=(type,x,y,pressed=false)=>source.dispatchEvent(new MouseEvent(type,{clientX:x*source.getBoundingClientRect().width/960,clientY:y*source.getBoundingClientRect().height/540,button:0,buttons:pressed?1:0,bubbles:true}));
if(state==='start'){capture('before-menu');mouse('mousemove',96,36);mouse('mousedown',96,36,true);mark('menu-down');}
if(state==='menu-down'&&count>=arrivalFrame+6){mouse('mouseup',96,36);mouse('click',96,36);mark('menu-up');}
if(state==='menu-up'&&stateAge()>1200){capture('after-menu');stop=true;}
