if(state==='start'){capture('upper-cap-stop');send('left',true);send('jump',true);mark('mount-upper');}
if(state==='mount-upper'&&stateAge()>180){send('jump',false);mark('upper-walk');}
if(state==='upper-walk'&&pl&&pl.x<=660&&pl.y>=147&&pl.y<=153){release();capture('upper-left-edge');mark('upper-settle');}
if(state==='upper-settle'&&stateAge()>550){send('left',true);send('jump',true);mark('middle-hop');}
if(state==='middle-hop'&&stateAge()>180){send('jump',false);mark('middle-push');}
if(state==='middle-push'&&pl&&pl.x<=492&&pl.y>=111&&pl.y<=120){release();capture('central-cap-pushed-left');mark('middle-settle');}
if(state==='middle-settle'&&stateAge()>650){capture('central-lip-stable');stop=true;}
if(pl&&pl.y>475){release();capture('fell');stop=true;}
