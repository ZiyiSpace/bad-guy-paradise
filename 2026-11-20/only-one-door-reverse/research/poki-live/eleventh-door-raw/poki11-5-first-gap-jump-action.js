if(state==='start'&&pl&&pl.w<30&&pl.y<180){mark('run-to-gap');send('right',true);}
if(state==='run-to-gap'&&pl?.x>=184){send('jump',true);mark('jump-into-room');}
if(state==='jump-into-room'&&pl?.x>=300){mark('mid-air-crossing');}
if(state==='mid-air-crossing'&&pl?.y>=480){mark('near-bottom-of-void');}
if(pl?.w>55&&progress[4]&&state!=='start'){release();mark('death-particles');stop=true;}
if(missing>40&&count>20){release();mark('player-gone');stop=true;}
