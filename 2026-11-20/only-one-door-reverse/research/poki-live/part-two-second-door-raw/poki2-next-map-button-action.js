const mouse=(type,x,y,pressed=false)=>{
 const rect=source.getBoundingClientRect();
 source.dispatchEvent(new MouseEvent(type,{clientX:rect.left+x*rect.width/960,
 clientY:rect.top+y*rect.height/540,button:0,buttons:pressed?1:0,bubbles:true}));
};
if(state==='start'){capture('before-map-button');mouse('mousemove',102,36);mouse('mousedown',102,36,true);mark('map-down');}
if(state==='map-down'&&count>=arrivalFrame+6){mouse('mouseup',102,36);mouse('click',102,36);mark('map-up');}
if(state==='map-up'&&stateAge()>1500){capture('map-result');stop=true;}
