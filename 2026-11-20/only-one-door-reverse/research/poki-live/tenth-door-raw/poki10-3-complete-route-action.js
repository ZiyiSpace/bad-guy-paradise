const rec=records.at(-1),pixels=rec.doorPixels;
if(rec.progress[3]){release();mark('fourth-stage-confirmed');stop=true;}
if(!stop&&state==='start'&&count>3&&pl){
  if(pl.y<110){send('right',true);mark('top-right');}
  else if(pl.y<182){send('left',true);mark('second-left');}
  else if(pl.y<254){send('right',true);mark('third-right');}
  else if(pl.y<338){send('left',true);mark('fourth-left');}
  else {release();mark('bottom-arrival');}
}
if(state==='top-right'&&pl&&pl.y>=110){send('right',false);send('left',true);mark('second-left');}
if(state==='second-left'&&pl&&pl.y>=182){send('left',false);send('right',true);mark('third-right');}
if(state==='third-right'&&pl&&pl.y>=254){send('right',false);send('left',true);mark('fourth-left');}
if(state==='fourth-left'&&pl&&pl.y>=338){release();mark('bottom-arrival');}
if(state==='bottom-arrival'&&stateAge()>250){send('right',true);mark('approach-middle-spike');}
if(state==='approach-middle-spike'&&pl&&pl.x>=428){
  send('jump',true);mark('jump-middle-spike');
}
if(state==='jump-middle-spike'&&pl&&pl.x>=523){send('right',false);mark('middle-spike-cleared');}
if(state==='middle-spike-cleared'&&pl&&pl.y>=401){
  send('jump',false);mark('second-jump-preparation');
}
if(state==='second-jump-preparation'&&stateAge()>300){send('right',true);mark('approach-spike-door');}
if(state==='approach-spike-door'&&pl&&pl.x>=644){
  send('jump',true);mark('jump-to-door');
}
if(state==='jump-to-door'&&pl&&pixels&&pl.x>=pixels.x+7){
  send('right',false);mark('airborne-at-door');
}
if(state==='airborne-at-door'&&stateAge()>250)send('jump',false);
if(missing>5&&state!=='await-successor'){
  release();mark('await-successor');
}
if(state==='await-successor'&&stateAge()>2200){mark('outcome-needs-visible-confirmation');stop=true;}
