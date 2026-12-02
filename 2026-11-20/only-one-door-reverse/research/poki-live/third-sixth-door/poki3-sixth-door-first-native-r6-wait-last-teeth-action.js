// Follow the moving floor using only its visible row and the visible actor.
if(state==='start'){
  release();capture('entry');window.__sixthBlock=0;
  window.__sixthLanding=0;mark('gap-sixth-follow');
}
const blocks=[138,354,570,786];
const base=rowMasks.find(r=>r.y===216)?.ranges.find(r=>r[0]<850);
if(state==='gap-sixth-follow'&&pl&&pl.w<=24&&pl.h<=35&&base){
  const block=blocks[window.__sixthBlock];
  send('jump',false);send('left',false);
  if(window.__sixthBlock===3&&pl.x>=750){
    release();window.__sixthTeethSeen=false;window.__sixthTeethGone=0;
    capture('last-block-trigger');mark('gap-sixth-teeth-wait');
  }else if(block!==undefined&&window.__sixthBlock!==3&&pl.x>=block-66){
    release();capture('jump-start-'+window.__sixthBlock);
    mark('gap-sixth-jump');
  }else{
    send('right',base[1]-pl.x>=(window.__sixthBlock===0?42:90));
    if(block===undefined&&pl.x>=882){
      release();capture('exit-contact');mark('gap-sixth-exit');
    }
  }
}
if(state==='gap-sixth-teeth-wait'){
  release();
  const teeth=rowMasks.find(r=>r.y===171)?.ranges.some(r=>r[0]>=780&&r[0]<840);
  if(teeth)window.__sixthTeethSeen=true;
  window.__sixthTeethGone=!teeth&&window.__sixthTeethSeen?window.__sixthTeethGone+1:0;
  if(window.__sixthTeethGone>=2){
    capture('last-block-teeth-gone');mark('gap-sixth-jump');
  }
}
if(state==='gap-sixth-jump'&&pl&&pl.w<=24&&pl.h<=35){
  send('right',true);send('left',false);send('jump',true);
  if(stateAge()>=66&&pl.x>=blocks[window.__sixthBlock]+6){
    release();capture('jump-target-'+window.__sixthBlock);mark('gap-sixth-brake');
  }
}
if(state==='gap-sixth-brake'){
  send('right',false);send('left',false);send('jump',stateAge()<66);
  if(stateAge()>=66){release();mark('gap-sixth-land');}
}
if(state==='gap-sixth-land'){
  release();
  window.__sixthLanding=pl&&pl.w<=24&&pl.h<=35&&Math.abs(pl.y-150)<=6?
    window.__sixthLanding+1:0;
  if(window.__sixthLanding>=2){
    capture('block-landing-'+window.__sixthBlock);
    window.__sixthLanding=0;mark('gap-sixth-block-wait');
  }
}
if(state==='gap-sixth-block-wait'){
  release();
  if(base&&base[1]>=blocks[window.__sixthBlock]+110){
    capture('floor-ready-'+window.__sixthBlock);
    window.__sixthBlock++;mark('gap-sixth-follow');
  }
}
if(state==='gap-sixth-exit'){
  send('right',true);send('jump',false);send('left',false);
  if(!pl||pl.w>24||pl.h>35){release();capture('exit-absent');mark('gap-sixth-absent');}
}
if((!pl||pl.w>24||pl.h>35)&&stateAge()>500&&state!=='gap-sixth-absent'){
  release();capture('absent');mark('gap-sixth-absent');
}
if(state==='gap-sixth-absent'&&stateAge()>1000){
  release();capture('absent-settled');stop=true;
}
