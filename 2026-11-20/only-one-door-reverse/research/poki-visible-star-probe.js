(function visibleStarProbe(d, options) {
  const mask=new Uint8Array(320*180),color=options.solidRgb;
  const blocked=options.starTerrain||[];
  for(let y=0;y<180;y++)for(let x=0;x<320;x++){
    const n=(y*320+x)*4;
    if(d[n]!==color[0]||d[n+1]!==color[1]||d[n+2]!==color[2])continue;
    if(y<25&&(x<48||(x>=138&&x<=184)||x>260))continue;
    if(blocked.some(b=>x*3>=b[0]&&x*3<b[0]+b[2]&&y*3>=b[1]&&y*3<b[1]+b[3]))continue;
    mask[y*320+x]=1;
  }
  const centers=[];
  for(let at=0;at<mask.length;at++){
    if(!mask[at])continue;
    const todo=[at];mask[at]=0;
    let l=320,r=-1,t=180,b=-1,count=0;
    while(todo.length){
      const n=todo.pop(),x=n%320,y=Math.floor(n/320);
      l=Math.min(l,x);r=Math.max(r,x);t=Math.min(t,y);b=Math.max(b,y);count++;
      for(const [dx,dy]of [[-1,0],[1,0],[0,-1],[0,1]]){
        const nx=x+dx,ny=y+dy,next=ny*320+nx;
        if(nx>=0&&nx<320&&ny>=0&&ny<180&&mask[next]){
          mask[next]=0;todo.push(next);
        }
      }
    }
    const w=r-l+1,h=b-t+1;
    if(count>=25&&w>=9&&w<=14&&h>=9&&h<=14)
      centers.push({x:(l+r+1)*1.5,y:(t+b+1)*1.5,w:w*3,h:h*3});
  }
  const fit=points=>{
    let best=null;
    for(let i=0;i<points.length;i++)for(let j=i+1;j<points.length;j++)for(let k=j+1;k<points.length;k++){
      const a=points[i],b=points[j],c=points[k];
      const ax=b.x-a.x,ay=b.y-a.y,bx=c.x-a.x,by=c.y-a.y;
      const determinant=2*(ax*by-ay*bx);
      if(Math.abs(determinant)<10)continue;
      const aa=ax*ax+ay*ay,bb=bx*bx+by*by;
      const x=a.x+(by*aa-ay*bb)/determinant,y=a.y+(ax*bb-bx*aa)/determinant;
      const radius=Math.hypot(a.x-x,a.y-y);
      if(radius<90||radius>155)continue;
      const good=points.filter(p=>Math.abs(Math.hypot(p.x-x,p.y-y)-radius)<3);
      const error=good.reduce((sum,p)=>sum+Math.abs(Math.hypot(p.x-x,p.y-y)-radius),0)/good.length;
      if(!best||good.length>best.count||good.length===best.count&&error<best.error)
        best={x,y,radius,count:good.length,error};
    }
    return best;
  };
  return {centers,left:fit(centers.filter(p=>p.x<480)),right:fit(centers.filter(p=>p.x>480))};
})
