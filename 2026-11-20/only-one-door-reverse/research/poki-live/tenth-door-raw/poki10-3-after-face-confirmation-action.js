const current=records.at(-1);
if(count>3&&pl&&current.progress[3]){mark('fourth-stage-confirmed');stop=true;}
if(count>3&&pl&&current.progress[2]&&!current.progress[3]){mark('third-stage-still-visible');stop=true;}
