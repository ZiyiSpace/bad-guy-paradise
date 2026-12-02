if(state==='initial'){
 if(!pl)return{keys:['space'],state:'restart'};
 return{state:'approach',keys:['left']};
}
if(state==='restart')return pl?{state:'approach',keys:['left']}:{keys:[]};
if(state==='approach'){
 if(!pl)return{state:'failed',stop:true};
 return pl.x<629?{state:'entry-jump',keys:['left','jump']}:{keys:['left']};
}
if(state==='entry-jump'){
 if(!pl)return{state:'failed',stop:true};
 return pl.x<555?{state:'entry-land',keys:[]}:{keys:['left','jump']};
}
if(state==='entry-land'){
 if(!pl)return{state:'failed',stop:true};
 if(age>.5)return{state:'entry-result',stop:true};
 return{keys:[]};
}
return{stop:true};
