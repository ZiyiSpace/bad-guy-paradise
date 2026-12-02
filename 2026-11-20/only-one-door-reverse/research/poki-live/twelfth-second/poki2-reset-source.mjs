const t=await taskSpace(11),p=t.page('p1');
await p.cdp('Page.bringToFront');
await p.click('loc=css:canvas',{label:'focus source game canvas'});
for(const k of ['ArrowLeft','ArrowRight','ArrowUp'])await p.keyboard.up(k);
await p.keyboard.down('r');
await p.evaluate(()=>new Promise(resolve=>{
  let n=0;const step=()=>++n>=5?resolve():requestAnimationFrame(step);requestAnimationFrame(step);
}));
await p.keyboard.up('r');
await p.evaluate(()=>new Promise(resolve=>{
  let n=0;const step=()=>++n>=20?resolve():requestAnimationFrame(step);requestAnimationFrame(step);
}));
await import('/tmp/poki2-run-capture.mjs');
