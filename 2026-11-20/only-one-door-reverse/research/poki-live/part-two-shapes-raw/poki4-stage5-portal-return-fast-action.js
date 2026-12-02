const visibleBoxes=[];
for(const boxY of [54,126,198,270,342,414]){
  const row=Math.round(boxY/3);
  for(let i=180;i<306;){
    if(!terrain(i,row)){i++;continue;}
    const first=i;while(i<306&&terrain(i,row))i++;
    const bx=first*3,bw=(i-first)*3;
    if(bw>=30&&bw<=42&&!(boxY<324&&bx===606))visibleBoxes.push({x:bx,y:boxY-18,w:bw,h:36});
  }
}
records.at(-1).visibleBoxes=visibleBoxes;
if(state==='start'){
  window.dispatchEvent(new KeyboardEvent('keydown',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('retry');
}
if(state==='retry'&&stateAge()>100){
  window.dispatchEvent(new KeyboardEvent('keyup',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('ready');
}
if(state==='ready'&&stateAge()>800){capture('stable-original-initial');send('left',true);mark('push-top-left');}
if(state==='push-top-left'&&pl&&pl.x<=651&&pl.y>=111){release();capture('box-second-shelf');mark('second-shelf-settle');}
if(state==='second-shelf-settle'&&stateAge()>500){send('right',true);mark('push-second-right');}
if(state==='push-second-right'&&pl&&pl.x>=852&&pl.y>=183){release();mark('third-settle');}
if(state==='third-settle'&&stateAge()>80){send('right',true);send('jump',true);mark('cross-box-right');}
if(state==='cross-box-right'&&stateAge()>180){send('jump',false);mark('cross-box-right-arrive');}
if(state==='cross-box-right-arrive'&&pl&&pl.x>=909&&pl.y>=183&&stateAge()>350){release();capture('third-box-right');mark('right-settle');}
if(state==='right-settle'&&stateAge()>150){send('left',true);mark('push-third-left');}
if(state==='push-third-left'&&pl&&pl.x<=744&&pl.y>=252){release();mark('fourth-settle');}
if(state==='fourth-settle'&&stateAge()>80){send('right',true);mark('push-fourth-right');}
if(state==='push-fourth-right'&&pl&&pl.x>=852&&pl.y>=327){release();capture('box-last-shelf');mark('last-settle');}
if(state==='last-settle'&&stateAge()>80){send('right',true);send('jump',true);mark('cross-last-box-right');}
if(state==='cross-last-box-right'&&stateAge()>180){send('jump',false);mark('last-right-arrive');}
if(state==='last-right-arrive'&&pl&&pl.x>=909&&pl.y>=327&&stateAge()>350){release();capture('last-box-right-grounded');mark('last-right-settle');}
if(state==='last-right-settle'&&stateAge()>150){send('left',true);mark('push-last-left');}
if(state==='push-last-left'&&pl&&pl.x<=624&&pl.y>=399){
  release();capture('box-on-bottom');
  const bottomBox=visibleBoxes.find(b=>b.y===396);
  if(bottomBox){
    if(pl.x+pl.w<bottomBox.x){send('right',true);mark('push-to-pit');}
    else mark('bottom-settle');
  }
  else{capture('box-not-delivered');stop=true;}
}
if(state==='bottom-settle'&&stateAge()>80){send('left',true);send('jump',true);mark('cross-bottom-box');}
if(state==='cross-bottom-box'&&stateAge()>180){send('jump',false);mark('bottom-left-arrive');}
if(state==='bottom-left-arrive'&&pl&&pl.x<=537){release();mark('bottom-left-settle');}
if(state==='bottom-left-settle'&&stateAge()>80){send('right',true);mark('push-to-pit');}
if(state==='push-to-pit'&&pl&&pl.x>=777&&pl.y>=396){capture('pit-filled-before-portal');mark('portal-contact');}
if(state==='portal-contact'&&stateAge()>350){release();capture('portal-transfer');mark('return-wait');}
if(state==='return-wait'&&stateAge()>700){capture('returned-top-without-box');send('left',true);mark('empty-to-second');}
if(state==='empty-to-second'&&pl&&pl.x<=651&&pl.y>=111&&pl.h<40){capture('empty-second-shelf');send('left',false);send('right',true);mark('empty-to-third');}
if(state==='empty-to-third'&&pl&&pl.x>=831&&pl.y>=150&&pl.h<40){capture('empty-third-descent');send('right',false);send('left',true);mark('empty-to-fourth');}
if(state==='empty-to-fourth'&&pl&&pl.x<=735&&pl.y>=222&&pl.h<40){capture('empty-fourth-descent');send('left',false);send('right',true);mark('empty-to-last');}
if(state==='empty-to-last'&&pl&&pl.x>=831&&pl.y>=294&&pl.h<40){capture('empty-last-descent');send('right',false);send('left',true);mark('empty-to-bottom');}
if(state==='empty-to-bottom'&&pl&&pl.x<=630&&pl.y>=366&&pl.h<40){capture('empty-bottom-descent');send('left',false);send('right',true);mark('empty-floor-to-door');}
if(state==='empty-floor-to-door'&&pl&&pl.x>=858&&pl.y>=390&&pl.h<40){release();capture('door-contact');mark('outcome');}
if(state==='outcome'&&stateAge()>3500){capture('stable-outcome');stop=true;}
if(pl&&(pl.w>50||pl.h>70)&&!['retry','ready','portal-contact','return-wait','outcome'].includes(state)){
  release();capture('early-particles');stop=true;
}
