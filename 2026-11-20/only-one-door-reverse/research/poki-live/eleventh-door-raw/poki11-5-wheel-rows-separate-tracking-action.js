const wheel=records.at(-1)?.regions?.[0];
if(state==='start'&&count>20&&pl&&pl.w<30&&pl.y===115&&progress[4]){mark('approach-edge');send('right',true);}
if(state==='approach-edge'&&pl?.x>=178){release();mark('wait-for-wheel');}
if(state==='wait-for-wheel'&&wheel?.cx>=112){send('jump',true);mark('jump-onto-wheel');}
if(state==='jump-onto-wheel'&&count-arrivalFrame>17){send('jump',false);mark('ride-wheel');options.riding=true;}
if(options.riding&&[160,200,240,280,320].includes(count)){mark('row-observation-'+count);}
if(options.riding&&count>330){mark('row-passages-observed');stop=true;}
if(pl?.w>55&&progress[4]&&state!=='start'){release();mark('death-particles');stop=true;}
