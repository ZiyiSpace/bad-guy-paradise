if(state==='start'){release();capture('entry');mark('gap-after-switch-back');}
if(pl&&pl.w<=45&&pl.h>=18&&pl.h<=45){
  const wall=rowMasks.find(r=>r.y===108)?.ranges.find(r=>r[0]>400&&r[1]-r[0]>=66&&r[1]-r[0]<=78);
  const edge=wall?wall[0]:786;
  const roof=rowMasks.find(r=>r.y===108)?.ranges.find(r=>r[1]-r[0]>=30&&r[1]-r[0]<=42);
  const bump=rowMasks.find(r=>r.y===360)?.ranges.find(r=>r[1]-r[0]>=42&&r[1]-r[0]<=51);
  if(state==='left-approach'){
    send('left',true);
    if(pl.x<=186){send('jump',true);mark('left-jump');}
  }else if(state==='left-jump'){
    steer(78);send('jump',stateAge()<120);
    if(stateAge()>650){release();capture('left-land');mark('push');}
  }else if(state==='push'){
    send('right',true);send('left',false);
    if(pl.x>=294){release();capture('pushed-bump');mark('push-wait');}
  }else if(state==='push-wait'){
    release();if(stateAge()>150)mark('bump-jump');
  }else if(state==='bump-jump'){
    steer(bump?bump[0]+18:366);send('jump',stateAge()<120);
    if(stateAge()>550&&pl.y>=327&&pl.y<=333&&bump&&pl.x>=bump[0]+8){
      release();capture('bump-top');mark('bump-wait');
    }
  }else if(state==='bump-wait'){
    release();if(stateAge()>140){send('right',true);send('jump',true);mark('square-jump');}
  }else if(state==='square-jump'){
    steer(402);send('jump',stateAge()<120);
    if(stateAge()>450&&pl.y>=291&&pl.y<=297){
      release();capture('square-top');mark('square-wait');
    }
  }else if(state==='square-wait'){
    release();if(stateAge()>140){send('right',true);send('jump',true);mark('square-exit');}
  }else if(state==='square-exit'){
    send('right',true);send('jump',stateAge()<100);
    if(stateAge()>500&&pl.y>=363&&pl.y<=369){
      release();capture('button-cleared');mark('stairs');
    }
  }else if(state==='stairs'){
    steer(edge-24);
    if(pl.x>=edge-44){release();mark('climb');}
  }else if(state==='climb'){
    steer(edge-24);send('jump',count%14<2);
    if(pl.y<=112){release();capture('stairs-top');mark('roof-edge');}
  }else if(state==='roof-edge'){
    send('left',true);send('right',false);
    if(pl.x<=edge-104){release();send('left',true);send('jump',true);mark('roof-jump');}
  }else if(state==='roof-jump'){
    send('jump',stateAge()<120);
    send('left',!!roof&&pl.x>roof[1]+2);
    if(pl.y>140){release();capture('roof-switch');send('right',true);mark('roof-fall');}
  }else if(state==='roof-fall'){
    send('right',true);send('left',false);
    if(pl.y>=363&&pl.y<=369&&stateAge()>800){
      release();capture('roof-land');mark('gap-run');
    }
  }else if(state==='gap-run'){
    send('right',true);send('left',false);
    const under=rowMasks.find(r=>r.y===408)?.ranges.find(r=>r[0]<=pl.x+6&&r[1]>pl.x+6);
    if(under&&under[1]<900&&pl.x>=under[1]-60){
      release();capture('gap-stand');mark('gap-wait');
    }
  }else if(state==='gap-wait'){
    release();if(stateAge()>200){send('jump',true);mark('gap-jump');}
  }else if(state==='gap-jump'){
    send('jump',stateAge()<180);
    if(pl.y<=348){capture('takeoff');send('right',true);mark('gap-flight');}
    if(stateAge()>700){release();capture('no-takeoff');stop=true;}
  }else if(state==='gap-flight'){
    send('right',true);if(stateAge()>100)send('jump',false);
    if(stateAge()>500&&pl.y>=363&&pl.y<=369){
      release();capture('gap-land');mark('forward');
    }
  }else if(state==='forward'){
    send('right',true);
    const ranges=rowMasks.find(r=>r.y===108)?.ranges;
    if(ranges&&ranges.length===2&&ranges[0][0]===0&&
      ranges[0][1]>=30&&ranges[0][1]<=42&&ranges[1][0]>=924&&ranges[1][1]===960){
      capture('second-arena-entry');mark('gap-after-switch-back');
    }
   }else if(state==='gap-after-switch-back'){
    const under=rowMasks.find(r=>r.y===408)?.ranges.find(r=>
      r[0]<=pl.x+6&&r[1]>pl.x+6);
    if(under){
      const target=under[0]+150;
      steer(target);
      if(Math.abs(pl.x-target)<=9){
        release();capture('after-gap-switch-stand');mark('gap-after-switch-low');
      }
    }
  }else if(state==='gap-after-switch-low'){
    release();
    const low=rowMasks.find(r=>r.y===324)?.ranges.some(r=>
      r[0]<pl.x&&r[1]>pl.x-150&&r[1]-r[0]>=30);
    if(low){capture('after-gap-saw-low');mark('gap-after-switch-clear');}
  }else if(state==='gap-after-switch-clear'){
    release();
    const low=rowMasks.find(r=>r.y===324)?.ranges.some(r=>
      r[0]<pl.x&&r[1]>pl.x-150&&r[1]-r[0]>=30);
    const high=rowMasks.find(r=>r.y===288)?.ranges.some(r=>
      r[0]<pl.x&&r[1]>pl.x-150&&r[1]-r[0]>=30&&r[1]-r[0]<=78);
    if(!low&&high&&stateAge()>150)mark('gap-after-switch-press');
  }else if(state==='gap-after-switch-press'){
    const under=rowMasks.find(r=>r.y===408)?.ranges.find(r=>
      r[0]<=pl.x+6&&r[1]>pl.x+6);
    if(under){
      const target=under[0]+90;
      steer(target);
      if(Math.abs(pl.x-target)<=9){
        release();capture('after-gap-switch-stepped');mark('gap-after-switch-effect');
      }
    }
  }else if(state==='gap-after-switch-effect'){
    release();capture('after-gap-switch-effect');mark('gap-saw-run');
   }else if(state==='gap-corridor-low'){
    release();
    const low=rowMasks.find(r=>r.y===324)?.ranges.some(r=>
      r[0]>pl.x+30&&r[0]<pl.x+180&&r[1]-r[0]>=30&&r[1]-r[0]<=78);
    if(low){capture('corridor-saw-low');mark('gap-corridor-rise');}
  }else if(state==='gap-corridor-rise'){
    release();
    const low=[288,324].some(y=>rowMasks.find(r=>r.y===y)?.ranges.some(r=>
      r[0]>pl.x+30&&r[0]<pl.x+180&&r[1]-r[0]>=30&&r[1]-r[0]<=78));
    const high=rowMasks.find(r=>r.y===216)?.ranges.some(r=>
      r[0]>pl.x+30&&r[0]<pl.x+180&&r[1]-r[0]>=30&&r[1]-r[0]<=78);
    if(!low&&high){capture('corridor-saw-clear');mark('gap-saw-run');}
  }else if(state==='gap-saw-run'){
    const warning=rowMasks.find(r=>r.y===288)?.ranges.some(r=>
      (r[0]+r[1])/2>pl.x+50&&(r[0]+r[1])/2<pl.x+120&&
      r[1]-r[0]>=30&&r[1]-r[0]<=78);
    if(warning){release();capture('corridor-saw-stand');mark('gap-corridor-low');}
    else send('right',true);send('left',false);
    const under=rowMasks.find(r=>r.y===408)?.ranges.find(r=>r[0]<=pl.x+6&&r[1]>pl.x+6);
    if(under&&under[1]<900&&pl.x>=under[1]-36){
      release();capture('saw-gap-stand');mark('gap-saw-wait');
    }
    if(stateAge()>6500){release();capture('saw-forward-limit');stop=true;}
  }else if(state==='gap-saw-wait'){
    release();
    const lowSaw=rowMasks.find(r=>r.y===324)?.ranges.some(r=>
      r[0]>pl.x+30&&r[0]<pl.x+180&&r[1]-r[0]>=30);
    if(lowSaw&&stateAge()>200){capture('saw-low-phase');mark('gap-saw-rise-wait');}
  }else if(state==='gap-saw-rise-wait'){
    release();
    const lowSaw=rowMasks.find(r=>r.y===324)?.ranges.some(r=>
      r[0]>pl.x+30&&r[0]<pl.x+180&&r[1]-r[0]>=30);
    if(!lowSaw&&stateAge()>150){send('jump',true);mark('gap-saw-jump');}
  }else if(state==='gap-saw-jump'){
    send('jump',stateAge()<180);
    if(pl.y<=348){capture('saw-takeoff');send('right',true);mark('gap-saw-flight');}
    if(stateAge()>700){release();capture('saw-no-takeoff');stop=true;}
  }else if(state==='gap-saw-flight'){
    send('right',true);if(stateAge()>300)send('jump',false);
    if(stateAge()>500&&pl.y>=351&&pl.y<=369){
      capture('saw-gap-land');mark('gap-saw-run');
    }
  }
}
if(!pl&&stateAge()>1500){release();capture('death-or-transition');stop=true;}

if(state.startsWith('gap-')&&stateAge()>100&&
  rowMasks.find(r=>r.y===108)?.ranges.some(r=>r[0]===0&&r[1]>=135&&r[1]<=141)&&
  rowMasks.find(r=>r.y===108)?.ranges.some(r=>r[0]>=567&&r[0]<=573&&r[1]-r[0]>=33&&r[1]-r[0]<=39)){
  release();capture('source-retry-entrance');stop=true;
}
