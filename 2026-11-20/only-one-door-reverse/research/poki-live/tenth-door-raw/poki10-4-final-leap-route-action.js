const rec=records.at(-1),pixels=rec.doorPixels;
if(rec.progress[4]){release();mark('fifth-stage-confirmed');stop=true;}
if(!stop&&pl&&pixels&&count>3&&state!=='await-outcome'){
  if(state==='final-run-to-right-ground'){
    send('left',false);send('right',pl.x<906);
  }else{
    if(pl.y<145&&pl.x<260)send('right',true);
    else steer(pixels.x+7);
    if(state==='start')mark('follow-moving-door');
    if(state==='follow-moving-door'&&lastSeen&&lastSeen.y-pl.y>15&&lastSeen.y>280)mark('first-auto-bounce');
    if(pixels.x>710&&lastSeen&&pl.y<lastSeen.y){
      send('left',false);send('right',true);mark('final-run-to-right-ground');
    }
  }
}
if((missing>8||(pl&&pl.w>40))&&state!=='await-outcome'){release();mark('await-outcome');}
if(state==='await-outcome'&&stateAge()>2500){mark('outcome-needs-visible-confirmation');stop=true;}
