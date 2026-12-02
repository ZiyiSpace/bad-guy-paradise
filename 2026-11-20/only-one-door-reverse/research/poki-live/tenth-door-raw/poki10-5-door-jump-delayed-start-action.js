const door=records.at(-1).doorPixels;
if(count>=8&&state==='start'&&pl&&pl.w<40&&records.at(-1).progress.every(Boolean)){
  send('left',true);mark('drive-door-left');
}
if(state==='drive-door-left'&&door&&door.x<646){send('jump',true);mark('door-jumps-spike');}
if(state==='door-jumps-spike'&&door&&door.x<530){release();mark('door-cleared-spike');stop=true;}
if(state!=='start'&&pl&&pl.w>100){release();mark('door-jump-failed');stop=true;}
