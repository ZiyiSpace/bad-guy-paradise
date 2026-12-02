if(state==='start'){
 window.dispatchEvent(new KeyboardEvent('keydown',{code:'ArrowRight',key:'ArrowRight',keyCode:39,which:39,bubbles:true}));mark('map-arrow-down');
}
if(state==='map-arrow-down'&&count>=arrivalFrame+3){
 window.dispatchEvent(new KeyboardEvent('keyup',{code:'ArrowRight',key:'ArrowRight',keyCode:39,which:39,bubbles:true}));mark('map-arrow-up');
}
if(state==='map-arrow-up'&&count>=arrivalFrame+3){capture('map-after-arrow-next');mark('map-selected-observe');stop=true;}
