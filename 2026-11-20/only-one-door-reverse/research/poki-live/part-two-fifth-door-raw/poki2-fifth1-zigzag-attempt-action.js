if(state==='start'){capture('before-retry');send('retry',true);mark('reset');}
else if(state==='reset'&&count-arrivalFrame>2){send('retry',false);mark('settle');}
else if(state==='settle'&&pl&&pl.y>=396&&count-arrivalFrame>8){capture('initial');send('jump',true);mark('rise-lower');}
else if(state==='rise-lower'&&pl&&pl.y<=369){release();capture('hover-below-ceiling');send('right',true);mark('go-right');}
else if(state==='go-right'&&pl&&pl.x>=642){release();capture('lower-turn');send('jump',true);mark('lower-rise');}
else if(state==='lower-rise'&&pl&&pl.y<=264){release();capture('below-middle-bar');send('left',true);mark('go-left');}
else if(state==='go-left'&&pl&&pl.x<=552){release();capture('middle-left-turn');send('jump',true);mark('middle-rise');}
else if(state==='middle-rise'&&pl&&pl.y<=156){release();capture('below-top-bar');send('right',true);mark('go-top-right');}
else if(state==='go-top-right'&&pl&&pl.x>=642){release();capture('top-right-turn');send('jump',true);mark('top-rise');}
else if(state==='top-rise'&&pl&&pl.y<=54){release();capture('above-top-bar');send('left',true);mark('exit-left');}
else if(state==='exit-left'&&pl&&pl.x<=261){release();capture('at-door');mark('door-wait');}
else if(['exit-left','door-wait'].includes(state)&&pl&&pl.w>24){release();capture('transition');mark('transition');}
else if(state==='transition'&&count-arrivalFrame>90){capture('next-state');stop=true;}
if(prompt>30){release();capture('death-prompt');mark('death-prompt');stop=true;}
