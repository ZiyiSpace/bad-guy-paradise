const door=records.at(-1).doorPixels;
if(count>=8&&state==='start'&&pl&&pl.w<40){send('left',true);mark('return-door-to-player');}
if(state==='return-door-to-player'&&door&&door.x<190)mark('door-meets-player');
if((missing>8||(pl&&pl.w>100))&&state!=='await-outcome'){
  release();mark('await-outcome');
}
if(state==='await-outcome'&&stateAge()>2500){mark('outcome-needs-visible-confirmation');stop=true;}
