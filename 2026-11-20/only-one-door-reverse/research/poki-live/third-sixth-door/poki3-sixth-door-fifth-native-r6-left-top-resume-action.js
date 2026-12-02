// Observe the moving floor and the rising columns through canvas pixels.
const ranges=rowMasks.find(r=>r.y===378)?.ranges||[];
const floor=ranges.find(r=>r[0]>=138&&r[0]<822&&r[1]-r[0]>=100);
if(state==='start'){
  release();capture('entry');window.__sixthFifthHop=pl&&pl.x>=750?3:0;
  window.__sixthFifthBackHop=0;
  mark(pl&&pl.x<=200&&pl.y>=210&&pl.y<=240?'gap-sixth-fifth-left-button':
    pl&&pl.x>=750?'gap-sixth-fifth-right-button':'gap-sixth-fifth-ride');
}
if(state==='gap-sixth-fifth-ride'){
  release();
  const hop=window.__sixthFifthHop;
  const edge=hop<3?282+hop*144:780;
  if(pl){
    send('right',pl.x<edge&&(!floor||floor[1]-pl.x>=84));
    if(hop<3&&pl.x>=edge){
      release();capture('jump-entry-'+hop);mark('gap-sixth-fifth-jump');
    }
  }
  if(pl&&pl.x>=774&&pl.w<=24&&pl.h<=35){
    release();capture('right-approach');mark('gap-sixth-fifth-right-button');
  }
}
if(state==='gap-sixth-fifth-jump'&&pl){
  send('right',pl.x<366+window.__sixthFifthHop*144);send('jump',true);
  if(pl.x>=366+window.__sixthFifthHop*144){
    release();capture('jump-target-'+window.__sixthFifthHop);mark('gap-sixth-fifth-land');
  }
}
if(state==='gap-sixth-fifth-land'){
  release();
  if(pl&&pl.y>=324&&pl.y<=333&&stateAge()>150){
    capture('jump-land-'+window.__sixthFifthHop);window.__sixthFifthHop++;
    mark('gap-sixth-fifth-ride');
  }
}
if(state==='gap-sixth-fifth-right-button'&&pl){
  send('right',pl.x<798);
  if(pl.x>=798){release();capture('right-button-pressed');mark('gap-sixth-fifth-right-retreat');}
}
if(state==='gap-sixth-fifth-right-retreat'&&pl){
  send('left',pl.x>750);
  if(pl.x<=750){release();capture('right-retreat');mark('gap-sixth-fifth-right-lift-wait');}
}
if(state==='gap-sixth-fifth-right-lift-wait'&&pl){
  release();
  const lift=rowMasks.find(r=>r.y===270)?.ranges.find(r=>r[0]>=138&&r[0]<822&&r[1]-r[0]>=100);
  if(lift&&pl.y<=228){
    release();capture('right-lift');mark('gap-sixth-fifth-back');
  }
}
if(state==='gap-sixth-fifth-back'&&pl){
  release();
  const hop=window.__sixthFifthBackHop,edge=hop<3?678-hop*144:174;
  const base=rowMasks.find(r=>r.y===270)?.ranges.find(r=>r[0]>=138&&r[0]<822&&r[1]-r[0]>=100);
  send('left',pl.x>edge&&(!base||pl.x-base[0]>=70));
  if(hop<3&&pl.x<=edge){
    release();capture('back-jump-entry-'+hop);mark('gap-sixth-fifth-back-jump');
  }
  if(hop>=3&&pl.x<=174){
    release();capture('left-approach');mark('gap-sixth-fifth-left-button');
  }
}
if(state==='gap-sixth-fifth-back-jump'&&pl){
  send('left',pl.x>570-window.__sixthFifthBackHop*144);send('jump',true);
  if(pl.x<=570-window.__sixthFifthBackHop*144){
    release();capture('back-jump-target-'+window.__sixthFifthBackHop);mark('gap-sixth-fifth-back-land');
  }
}
if(state==='gap-sixth-fifth-back-land'){
  release();
  if(pl&&pl.w<=24&&pl.h<=35&&pl.y>=216&&pl.y<=228&&stateAge()>150){
    capture('back-jump-land-'+window.__sixthFifthBackHop);window.__sixthFifthBackHop++;
    mark('gap-sixth-fifth-back');
  }
}
if(state==='gap-sixth-fifth-left-button'&&pl){
  send('left',pl.x>150);
  if(pl.x<=150){release();capture('left-button-pressed');mark('gap-sixth-fifth-left-retreat');}
}
if(state==='gap-sixth-fifth-left-retreat'&&pl){
  send('right',pl.x<198);
  if(pl.x>=198){release();capture('left-retreat');mark('gap-sixth-fifth-left-lift-wait');}
}
if(state==='gap-sixth-fifth-left-lift-wait'){
  release();
  if(pl&&pl.y<=84){capture('top-height');mark('gap-sixth-fifth-top-ride');}
}
if(state==='gap-sixth-fifth-top-ride'){
  release();
  const base=rowMasks.find(r=>r.y===126)?.ranges.find(r=>r[0]>=138&&r[0]<822&&r[1]-r[0]>=30);
  if(pl&&base){
    const center=(base[0]+base[1])/2-6;
    send('right',pl.x<center-6||base[0]>=774);
    send('left',pl.x>center+6&&base[0]<774);
  }
}
if((!pl||pl.w>24||pl.h>35)&&stateAge()>500&&state!=='gap-sixth-fifth-absent'){
  release();capture('absent');mark('gap-sixth-fifth-absent');
}
if(state==='gap-sixth-fifth-absent'&&stateAge()>1000){
  release();capture('absent-settled');stop=true;
}
