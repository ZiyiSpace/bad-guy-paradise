if(state==='start')mark('observe-only');
if(count===1)capture('first-visible-frame');
if(count>=20){capture('sample-fence-result');stop=true;}
