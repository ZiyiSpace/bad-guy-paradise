if(state==='start'){capture('initial');send('left',true);mark('approach-0');}
const edges=[804,630,450,270],targets=[660,480,300,120];
const walking=/^approach-(\d)$/.exec(state),jumping=/^jump-(\d)$/.exec(state),landing=/^land-(\d)$/.exec(state);
if(walking&&pl&&pl.x<=edges[Number(walking[1])]){capture('edge-jump-'+walking[1]);send('jump',true);mark('jump-'+walking[1]);}
if(jumping&&pl){
 const i=Number(jumping[1]);if(pl.x<=targets[i])send('left',false);
 if(stateAge()>220){send('jump',false);mark('land-'+i);}
}
if(landing&&pl&&pl.w<30){
 const i=Number(landing[1]);steer(targets[i]);
 if(pl.y>=330&&pl.y<=336){capture('landed-'+i);send('right',false);send('left',true);mark(i===3?'exit':'approach-'+(i+1));}
}
if(!['start','transition'].includes(state)){
 if(pl&&pl.w>65){release();capture('collision');mark('death');stop=true;}
 if(!pl&&lastSeen){release();capture('player-disappeared');mark(lastSeen.x<145?'transition':'death');if(state==='death')stop=true;}
}
if(state==='transition'&&stateAge()>5000){capture('successor');mark('successor-observe');stop=true;}
