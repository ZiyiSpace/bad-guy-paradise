const arrow=(target,down)=>target.dispatchEvent(new KeyboardEvent(down?'keydown':'keyup',{code:'ArrowRight',key:'ArrowRight',keyCode:39,which:39,bubbles:true}));
if(state==='start'){capture('arrow-before');arrow(document,true);mark('document-arrow');}
if(state==='document-arrow'&&count>=arrivalFrame+25){arrow(document,false);capture('document-arrow-result');arrow(source,true);mark('canvas-arrow');}
if(state==='canvas-arrow'&&count>=arrivalFrame+25){arrow(source,false);capture('canvas-arrow-result');stop=true;}
