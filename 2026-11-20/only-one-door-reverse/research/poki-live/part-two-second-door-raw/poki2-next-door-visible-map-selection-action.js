if(state==='start'){
 const rect=source.getBoundingClientRect(),x=rect.left+214/960*rect.width,y=rect.top+349/540*rect.height;
 for(const type of ['mousemove','mousedown','mouseup','click'])source.dispatchEvent(new MouseEvent(type,{clientX:x,clientY:y,button:0,buttons:type==='mousedown'?1:0,bubbles:true}));
 mark('select-next');
}
if(state==='select-next'&&count>=arrivalFrame+6){capture('selected-next-door-map');mark('selected-observe');stop=true;}
