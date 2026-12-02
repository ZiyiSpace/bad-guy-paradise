const rec=records.at(-1),pixels=rec.doorPixels;
if(rec.progress[4]){release();mark('fifth-stage-confirmed');stop=true;}
if(!stop&&pl&&pixels&&count>3){
  const target=pixels.x+7;
  if(pl.y<145&&pl.x<260)send('right',true);
  else steer(target);
  if(state==='start')mark('follow-moving-door');
  if(state==='follow-moving-door'&&lastSeen&&lastSeen.y-pl.y>15&&lastSeen.y>280)mark('first-auto-bounce');
  if(state==='first-auto-bounce'&&pixels.x>640)mark('right-half-door-follow');
}
if(missing>8&&state!=='await-outcome'){release();mark('await-outcome');}
if(state==='await-outcome'&&stateAge()>2200){mark('outcome-needs-visible-confirmation');stop=true;}
