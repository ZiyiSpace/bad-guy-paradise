const actor=pl&&pl.w<30&&pl.h>=18&&pl.h<=36;
if(state==='start'){release();capture('before');send('right',true);mark('approach-burst');}
else if(['approach-burst','hop'].includes(state)&&actor&&pl.x>=595){
  release();send('left',true);capture('burst-trigger');mark('retreat');
}
else if(state==='approach-burst'&&actor&&pl.y>=219){
  const q=coloredObjects.find(q=>q.x>pl.x+pl.w&&q.x<pl.x+100&&q.y>=222&&q.y<252&&q.w>=20&&q.w<=39&&q.h<=36);
  if(q){send('jump',true);mark('hop');capture('hop');}
}
else if(state==='hop'&&stateAge()>320){send('jump',false);mark('approach-burst');}
else if(state==='retreat'&&actor&&pl.x<=276){send('jump',true);capture('return-jump');mark('return-platform');}
else if(state==='return-platform'&&actor&&pl.x<=213){send('left',false);mark('platform-land');}
else if(state==='platform-land'&&stateAge()>700){release();capture('returned-platform');mark('watch-burst');}
else if(state==='watch-burst'&&stateAge()>4500){capture('burst-finished');stop=true;}
if(['approach-burst','hop'].includes(state)){held.delete('right');send('right',true);}
if(['retreat','return-platform'].includes(state)){held.delete('left');send('left',true);}
if(!['start','watch-burst','dead'].includes(state)&&pl&&pl.w>45){release();capture('death-effect');mark('dead');}
if(state==='dead'&&stateAge()>1000)stop=true;
