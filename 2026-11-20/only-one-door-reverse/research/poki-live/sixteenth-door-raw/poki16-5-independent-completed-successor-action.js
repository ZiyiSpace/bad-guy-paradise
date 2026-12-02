if(state==='start'){capture('next-stage-initial');mark('observe-successor');}
if(state==='observe-successor'&&count>=arrivalFrame+6){stop=true;}
