if(count===8){send('right',true);mark('walk-toward-door');}
if(pl&&state==='walk-toward-door'&&pl.x>700){release();mark('near-door');}
if((pl&&pl.y>420)||missing>6){release();mark('visible-failure-or-transition');stop=true;}
