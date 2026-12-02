if(state==='start'&&count>15&&pl&&pl.w<30&&pl.y<180){mark('walk-left-corridor');send('left',true);}
if(state==='walk-left-corridor'&&pl?.x<65){mark('left-corridor-near-edge');}
if(state==='left-corridor-near-edge'&&pl?.x>790){release();mark('right-side-arrival');stop=true;}
if(pl?.w>55&&progress[4]&&state!=='start'){release();mark('death-particles');stop=true;}
if(missing>90&&state!=='start'){release();mark('left-exit-unresolved');stop=true;}
