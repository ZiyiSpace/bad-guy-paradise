if(state==='start'){capture('initial');send('jump',true);mark('first-hatch');}
if(state==='first-hatch'&&pl&&pl.y<370){send('jump',false);send('left',true);capture('above-first-hatch');mark('left-to-wrap');}
if(state==='left-to-wrap'&&pl&&pl.x>850){capture('left-wrap-right');mark('align-second-hatch');}
if(state==='align-second-hatch'&&pl&&pl.x<=705){release();mark('second-hatch-settle');}
if(state==='second-hatch-settle'&&pl&&pl.y>=365&&pl.y<=370){capture('second-hatch-aligned');send('jump',true);mark('second-hatch');}
if(state==='second-hatch'&&pl&&pl.y<295){release();capture('above-second-hatch');mark('second-corridor');stop=true;}
