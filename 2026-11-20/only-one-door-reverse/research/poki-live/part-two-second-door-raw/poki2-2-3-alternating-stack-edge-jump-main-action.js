if(state==='start'){
 window.dispatchEvent(new KeyboardEvent('keydown',{code:'KeyR',key:'r',keyCode:82,which:82,bubbles:true}));mark('ready');
}
if(state==='ready'&&count>=arrivalFrame+5){
 window.dispatchEvent(new KeyboardEvent('keyup',{code:'KeyR',key:'r',keyCode:82,which:82,bubbles:true}));mark('prepare');
}
if(state==='prepare'&&pl&&pl.w<30&&pl.x<260&&pl.y===222){capture('initial');send('right',true);mark('drop');}
if(state==='drop'&&pl&&pl.x>=465){release();mark('stairs-wait');}
const prev=records.slice(0,-1).findLast(r=>r.player)?.player;
const tops=[432,396,360,324,288];
if(state==='stairs-wait'&&pl){
 const top=tops.find(y=>pl.y===y-30);
 const incoming=top&&platforms.find(p=>p.y===top-36&&p.w>=12&&p.h>0&&p.x>=350&&p.x<607&&
  (p.x>500?p.x<=561:p.x+p.w>=405));
 if(incoming){capture('jump-for-top-'+(top-36));send('jump',true);mark('stairs-jump-'+(top-36));}
}
if(state.startsWith('stairs-jump-')&&count>=arrivalFrame+2){send('jump',false);}
if(state.startsWith('stairs-jump-')&&count>arrivalFrame+4&&pl&&prev&&pl.y>=prev.y&&pl.y===Number(state.split('-').at(-1))-30){
 release();capture('land-at-'+pl.y);mark(pl.y===222?'right-edge':'stairs-wait');
}
if(state==='right-edge'){send('right',true);if(pl&&pl.x>=519){send('jump',true);capture('jump-gap-to-door-bank');mark('to-door');}}
if(state==='to-door'&&count>=arrivalFrame+14){send('jump',false);}
if(!['start','ready','prepare','transition'].includes(state)){
 if(pl&&pl.w>65){release();capture('collision');mark('death');stop=true;}
 if(!pl&&lastSeen){release();capture('player-disappeared');mark(lastSeen.x>680?'transition':'death');if(state==='death')stop=true;}
}
if(state==='transition'&&stateAge()>4000){capture('successor');mark('successor-observe');stop=true;}
