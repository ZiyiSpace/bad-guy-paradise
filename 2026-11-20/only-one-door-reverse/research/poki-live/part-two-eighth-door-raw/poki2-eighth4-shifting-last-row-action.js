const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
const repeat=name=>{held.delete(name);send(name,true);};
const drive=x=>{
 if(pl.x<x-6){send('left',false);repeat('right');}
 else if(pl.x>x+6){send('right',false);repeat('left');}
 else release();
};
if(state==='start'){
 release();capture('initial');send('retry',true);mark('retry');
}else if(state==='retry'){
 send('retry',false);
 if(actor){capture('spawn');mark('top-right');}
}else if(progress[4]){
 release();
 if(state!=='successor'){capture('fifth-progress');mark('successor');}
 else if(stateAge()>1200){capture('fifth-stage-entry');stop=true;}
}else if(!actor){
 release();capture('lost-actor');mark('dead');stop=true;
}else{
 const falling=options.previousY!=null&&pl.y>options.previousY;
 if(state==='top-right'){
  drive(615);
  if(pl.x>=606&&pl.x<=627&&pl.y>=96&&falling){capture('turn-from-right');mark('second-left');}
 }else if(state==='second-left'){
  drive(528);
  if(pl.y>=144){capture('below-second');mark('third-right');}
  else if(pl.x<=534&&pl.y<=84){capture('caught-top');mark('top-right');}
 }else if(state==='third-right'){
  drive(615);
  if(pl.x>=582&&pl.y>=174){capture('below-third');mark('fourth-gap');}
  else if(pl.x>=612&&pl.y<=114){capture('caught-second');mark('top-right');}
 }else if(state==='fourth-gap'){
  drive(582);
  if(pl.y>=219){capture('below-fourth');mark('fifth-align');}
 }else if(state==='fifth-align'){
  drive(300);
  if(pl.x>=285&&pl.x<=309&&pl.y>=219&&falling){capture('fifth-low-exit');mark('fifth-left');}
 }else if(state==='fifth-left'){
  drive(255);
  if(pl.x<=267&&pl.y>=282){capture('below-fifth-and-sixth');mark('seventh-align');}
 }else if(state==='seventh-align'){
  drive(615);
  if(pl.x>=603&&pl.x<=627&&pl.y>=294&&falling){capture('seventh-right-shift');mark('seventh-left-align');}
 }else if(state==='seventh-left-align'){
  drive(300);
  if(pl.x>=285&&pl.x<=309&&pl.y>=294&&falling){capture('seventh-low-left-exit');mark('seventh-left');}
 }else if(state==='seventh-left'){
  drive(255);
  if(pl.y>=330){capture('below-seventh');mark('floor-left-align');}
 }else if(state==='floor-left-align'){
  drive(300);
  if(pl.x>=288&&pl.x<=312&&pl.y<=345&&!falling){capture('floor-first-hop');mark('floor-middle');}
 }else if(state==='floor-middle'){
  drive(393);
  if(pl.x>=384&&pl.x<=408&&pl.y>=354){capture('middle-floor-footing');mark('floor-door-align');}
 }else if(state==='floor-door-align'){
  drive(402);
  if(pl.x>=393&&pl.x<=414&&pl.y<=345&&!falling){capture('floor-door-hop');mark('door');}
 }else if(state==='door'){
  drive(474);
 }
 options.previousY=pl.y;
}
