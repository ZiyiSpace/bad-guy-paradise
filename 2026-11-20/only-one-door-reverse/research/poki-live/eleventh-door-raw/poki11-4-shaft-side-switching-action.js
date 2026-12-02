if(state==='start'&&count>10){mark('enter-shaft-to-right');send('right',true);}
if(state==='enter-shaft-to-right'&&pl?.x>=190){release();mark('upper-right-side');}
if((state==='enter-shaft-to-right'||state==='upper-right-side')&&pl?.y>=204){send('right',false);send('left',true);mark('switch-to-lower-left');}
if(state==='switch-to-lower-left'&&pl?.x<=145){release();mark('lower-left-side');}
if(state==='lower-left-side'&&pl?.y>=400){send('right',true);mark('bottom-corridor');}
if(state==='bottom-corridor'&&pl?.x>=480){release();mark('bottom-before-ladder');stop=true;}
if(pl?.w>55&&progress[3]&&state!=='start'){release();mark('death-particles');stop=true;}
