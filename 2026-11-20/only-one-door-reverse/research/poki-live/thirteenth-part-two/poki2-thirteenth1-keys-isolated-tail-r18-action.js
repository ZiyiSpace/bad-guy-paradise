if(count===1){capture('resume');mark('tail');}
if(progress[1]){release();capture('successor');mark('successor');stop=true;}
else if(!pl||pl.w>60){release();capture('actor-lost');mark('actor-lost');stop=true;}
else{
  send('right',true);
  if(state==='tail'&&pl.x>=882){capture('door-contact');mark('door-contact');}
}
