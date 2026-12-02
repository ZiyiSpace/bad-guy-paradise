if(count===1)mark('wait-roof');
if(state==='wait-roof'&&stateAge()>180&&pl){
 const roof=[543,471,399,327,255,183].reduce((a,b)=>Math.abs(a-pl.x)<Math.abs(b-pl.x)?a:b);
 mark('hop-'+(roof-72));send('jump',true);send('left',true);
}
if(state.startsWith('hop-')){
 const target=Number(state.slice(4)),age=count-arrivalFrame;
 send('left',!!pl&&pl.x>target+8);send('right',false);
 if(stateAge()>450)send('jump',false);
 if(pl&&pl.x>=target-9&&pl.x<=target+22&&pl.y===295&&pl.h===29&&stateAge()>250){release();mark('land-'+target);}
}
if(/^land-\d+$/.test(state)&&stateAge()>140){
 const previous=Number(state.slice(5));
 if(previous>183){mark('hop-'+(previous-72));send('jump',true);send('left',true);}
 else{mark('penultimate-roof');stop=true;}
}
if((missing===3||pl&&pl.w>35)&&count>25&&lastSeen){release();mark('failed');stop=true;}
