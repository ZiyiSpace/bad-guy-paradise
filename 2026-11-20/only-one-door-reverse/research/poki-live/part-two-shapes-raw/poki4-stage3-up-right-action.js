if(state==='start'){capture('on-lower-lip');send('right',true);send('jump',true);mark('mount-cap');}
if(state==='mount-cap'&&stateAge()>180){send('jump',false);mark('on-cap');}
if(state==='on-cap'&&pl&&pl.x>=726){release();capture('cap-arrival');mark('settle');}
if(state==='settle'&&stateAge()>700){send('right',true);send('jump',true);capture('jump-toward-upper-shape');mark('upper-jump');}
if(state==='upper-jump'&&stateAge()>180){send('jump',false);mark('upper-arrive');}
if(state==='upper-arrive'&&stateAge()>1300){release();capture('upper-shape-response');mark('pause');}
if(state==='pause'&&stateAge()>700){capture('stable-upper-result');stop=true;}
