/* V2.5: original resolution-independent art for the opening five rooms.
 * Pure rendering: no edits to Runtime, geometry, inputs or scores. */
(function(root){
'use strict';
var W=960,H=540, image=typeof Image!=='undefined'?new Image():null;
if(image) image.src='assets/cloud-clocktower-background-v2.jpg';
var reduced=typeof matchMedia==='function' && matchMedia('(prefers-reduced-motion: reduce)').matches;
var visual=new WeakMap(), patterns=new WeakMap(), sceneCaches=new WeakMap();
function clamp(x,a,b){return Math.max(a,Math.min(b,x));}
function eligible(rt){return !!(rt&&rt.level&&/^1-1-[1-5]$/.test(rt.level.id)&&!rt.portalTransit&&rt.gravityAxis!=='x'&&rt.gravityDir!==-1);}
function rng(n){n=Math.sin(n*127.1+311.7)*43758.5453;return n-Math.floor(n);}
function grad(c,x,y,X,Y,stops){var g=c.createLinearGradient(x,y,X,Y);stops.forEach(function(s){g.addColorStop(s[0],s[1]);});return g;}
function path(c,d,fill,stroke,w){var p=new Path2D(d);if(fill){c.fillStyle=fill;c.fill(p);}if(stroke){c.strokeStyle=stroke;c.lineWidth=w||1;c.lineJoin='round';c.lineCap='round';c.stroke(p);} }
function ellipse(c,x,y,rx,ry,color){c.beginPath();c.ellipse(x,y,rx,ry,0,0,Math.PI*2);c.fillStyle=color;c.fill();}
function line(c,x,y,X,Y,col,w){c.beginPath();c.moveTo(x,y);c.lineTo(X,Y);c.strokeStyle=col;c.lineWidth=w;c.lineCap='round';c.stroke();}
function background(c,view,t){
 var x=view.left,y=view.top,w=view.viewWidth,h=view.viewHeight;
 c.fillStyle=grad(c,0,y,0,y+h,[[0,'#688ec4'],[.54,'#aebfd9'],[1,'#ffdfb0']]);c.fillRect(x,y,w,h);
 if(image&&image.complete&&image.naturalWidth){
  var s=Math.max(w/image.naturalWidth,h/image.naturalHeight),iw=image.naturalWidth*s,ih=image.naturalHeight*s;
  c.save();c.imageSmoothingEnabled=true;c.imageSmoothingQuality='high';
  c.drawImage(image,x+(w-iw)*.52,y+(h-ih)*.42,iw,ih);c.restore();
 }else{
  for(var j=0;j<9;j++){var bx=x+w*(j/8),by=y+h*(.4+.15*rng(j));ellipse(c,bx,by,w*.12,h*.16,'#f6e4c9');}
 }
 c.fillStyle=grad(c,0,y,0,y+h,[[0,'#243e6810'],[.48,'#fff1d514'],[1,'#d7b78c22']]);c.fillRect(x,y,w,h);

}
// Cache one high-density, seamless stone tile. Geometry still lives in world units.
function masonry(c){
 if(patterns.has(c))return patterns.get(c);
 var tile=document.createElement('canvas');tile.width=480;tile.height=288;var b=tile.getContext('2d');b.scale(3,3);
 b.fillStyle='#202b44';b.fillRect(0,0,160,96);
 for(var r=0;r<4;r++)for(var k=-1;k<5;k++){
  var x=k*40+(r%2)*20,y=r*24,n=r*17+((k+4)%4),v=rng(n);
  var color=v<.27?'#394965':v<.6?'#34435e':'#2e3c56';
  path(b,'M'+(x+2)+' '+(y+4)+' Q'+(x+2)+' '+(y+1)+' '+(x+6)+' '+(y+1)+' L'+(x+35)+' '+(y+1)+' Q'+(x+39)+' '+(y+2)+' '+(x+39)+' '+(y+6)+' L'+(x+39)+' '+(y+20)+' L'+(x+35)+' '+(y+23)+' L'+(x+4)+' '+(y+22)+' L'+(x+1)+' '+(y+19)+' Z',color);
  line(b,x+5,y+2.5,x+35,y+2.5,'#8e9eb42b',.8);line(b,x+3,y+21,x+36,y+22,'#111b304c',1.5);
  if(v>.68){line(b,x+7,y+10,x+17,y+9,'#a6b2c318',.8);line(b,x+28,y+22,x+30,y+17,'#101b303c',.9);}
 }
 for(var q=0;q<540;q++){b.fillStyle=q%2?'#b8cae018':'#14203622';b.fillRect(rng(q+100)*160,rng(q+1700)*96,.4+rng(q)*.5,.5);}
 var p=c.createPattern(tile,'repeat');if(p&&p.setTransform)p.setTransform(new DOMMatrix().scale(1/3));patterns.set(c,p);return p;
}
// Return only exposed intervals on each face; touching rectangles don't create false ledges.
function exposed(face,all,side){
 var horiz=side==='top'||side==='bottom',start=horiz?face.x:face.y,end=start+(horiz?face.w:face.h),out=[[start,end]];
 var axis=side==='top'?face.y:side==='bottom'?face.y+face.h:side==='left'?face.x:face.x+face.w;
 all.forEach(function(b){if(b===face)return;var other=side==='top'?b.y+b.h:side==='bottom'?b.y:side==='left'?b.x+b.w:b.x;
  if(Math.abs(axis-other)>.03)return;var lo=horiz?b.x:b.y,hi=lo+(horiz?b.w:b.h),next=[];
  out.forEach(function(a){if(hi<=a[0]||lo>=a[1])next.push(a);else{if(lo>a[0])next.push([a[0],lo]);if(hi<a[1])next.push([hi,a[1]]);}});out=next;
 });return out.filter(function(a){return a[1]-a[0]>.03;});
}
function terrain(c,faces){
 c.save();c.beginPath();faces.forEach(function(p){c.rect(p.x,p.y,p.w,p.h);});c.clip();
 c.fillStyle=masonry(c)||'#33435e';c.fillRect(-2,-2,W+4,H+4);
 c.fillStyle=grad(c,0,0,0,H,[[0,'#111c3655'],[.63,'#111c3608'],[.76,'#111c3638'],[1,'#0a172b85']]);c.fillRect(0,0,W,H);
 faces.forEach(function(p){
  ['top','bottom','left','right'].forEach(function(side){exposed(p,faces,side).forEach(function(a){var l=a[0],r=a[1],len=r-l;
   if(side==='top'){
    var y=p.y,cap=Math.min(6,p.h*.42);c.fillStyle=grad(c,0,y,0,y+cap,[[0,'#ffedc7'],[.24,'#d9b681'],[.75,'#b48c5f'],[1,'#72573e']]);c.fillRect(l,y,len,cap);
    c.fillStyle='#1c2949aa';c.fillRect(l,y+cap,len,2.1);
    for(var j=Math.ceil(l/46)*46;j<r;j+=46)line(c,j,y+.8,j-.6,y+cap-.5,'#725a4777',.65);
   }else if(side==='bottom'){
    var by=p.y+p.h;c.fillStyle='#12223c';c.fillRect(l,by-4,len,4);c.fillStyle='#8290aa55';c.fillRect(l,by-4,len,.8);
   }else{
    var x=side==='left'?p.x:p.x+p.w-3;c.fillStyle='#12213b77';c.fillRect(x,l,3,len);c.fillStyle='#b1a48c25';c.fillRect(side==='left'?x:x+2,l,1,len);
   }
  });});
 });c.restore();
}
function portal(c,d,rt){
 if(!d||d.hidden||d.alpha===0)return;
 c.save();c.translate(d.x,d.y);c.scale(d.w/36,d.h/36);c.globalAlpha*=d.alpha===undefined?1:d.alpha;
 var brass=grad(c,0,0,36,36,[[0,'#fff1b9'],[.32,'#c9914b'],[.55,'#f1d08a'],[1,'#986337']]);
 path(c,'M2 36 V13 Q2 1 18 1 Q34 1 34 13 V36 Z','#372d39','#422c35',1.3);
 path(c,'M3 36 V13 Q3 2 18 2 Q33 2 33 13 V36 H27 V14 Q27 8 18 8 Q9 8 9 14 V36 Z',brass,'#754b38',.7);
 path(c,'M10 35 V14 Q10 8 18 8 Q26 8 26 14 V35 Z',grad(c,9,7,26,36,[[0,'#365873'],[.42,'#7ac4d0'],[1,'#eaf9db']]));
 c.save();c.clip(new Path2D('M10 35 V14 Q10 8 18 8 Q26 8 26 14 V35 Z'));
 for(var j=0;j<5;j++){var y=34-((j*6+rt.time*8)%26);ellipse(c,12+rng(j+5)*12,y,.6,.8,'#fff7cebb');}c.restore();
 c.fillStyle='#e9c58b';c.fillRect(1,33,34,3);path(c,'M14 3 L18 0 L22 3 L18 6 Z','#fff1ba','#a87946',.6);
 if(rt.status==='won'){c.globalAlpha*=.65;path(c,'M10 35 V14 Q10 8 18 8 Q26 8 26 14 V35 Z','#fffad5');}c.restore();
}
// Continuous joint motion with large, readable shapes instead of tiny raster frames.
function actor(c,p,rt){
 var v=visual.get(p);if(!v){v={ground:!!p.onGround,land:-10};visual.set(p,v);}if(p.onGround&&!v.ground)v.land=rt.time;v.ground=!!p.onGround;
 var age=rt.statusT||0,dead=rt.status==='dead',won=rt.status==='won';if(dead&&age>.48)return;
 var run=clamp(Math.abs(p.vx||0)/400,0,1),air=!p.onGround,phase=rt.time*(9+run*7),stride=Math.sin(phase)*run;
 var land=Math.max(0,1-(rt.time-v.land)/.12)*.10,dy=air?0:Math.abs(Math.sin(phase))*run*1.0;
 var h=p.h*1.20,scale=h/36,face=p.face<0?-1:1;
 c.save();c.translate(p.x+p.w/2,p.y+p.h);c.scale(face*scale,scale);c.globalAlpha*=dead?Math.max(0,1-age/.48):won?Math.max(0,1-age/.30):1;
 if(dead){c.translate(0,-Math.sin(Math.min(1,age/.48)*Math.PI)*5);c.rotate(-age*5.8);}if(won)c.scale(1-age*.8,1-age*.8);
 c.lineJoin='round';c.lineCap='round';
 // Small ground-contact shadow, only when feet are actually supported.
 if(!air&&!dead)ellipse(c,0,.1,9.5,1.5,'#10172855');
 function leg(back){var a=(back?-stride:stride),xx=back?-3:3,ankle=air?(back?-5:4):xx+a*6,ay=air?(back?-4:-2):-1-Math.max(0,back?-a:a)*3;
  line(c,xx,-10,ankle*.7,-5,back?'#27354f':'#34435b',4.7);line(c,ankle*.7,-5,ankle,ay,'#1c293f',4.4);
  path(c,'M'+(ankle-2.8)+' '+(ay-2)+' Q'+(ankle+2)+' '+(ay-2.6)+' '+(ankle+4)+' '+(ay+.1)+' L'+(ankle+4)+' '+(ay+1)+' H'+(ankle-3)+' Z',back?'#28374d':'#4c5d72','#172237',.75);}
 leg(true);leg(false);
 c.save();c.translate(0,-dy);c.scale(1+land,.98-land);c.translate(0,0);
 // Scarf trails behind; the bright knot is the character's signature.
 var flutter= reduced?0:Math.sin(rt.time*15)*2.1;
 path(c,'M-5 -23 Q-14 '+(-24-flutter)+' -22 '+(-19-flutter-run*3)+' L-18 '+(-14-flutter)+' Q-11 -19 -3 -18 Z',grad(c,-20,-25,-3,-16,[[0,'#ef9264'],[.6,'#b94f3e'],[1,'#7b3440']]),'#733548',.9);
 var armor=grad(c,-8,-24,9,-8,[[0,'#70839d'],[.32,'#425570'],[.7,'#27354f'],[1,'#162339']]);
 path(c,'M-6 -23 Q0 -26 6 -22 L8 -12 Q3 -8 -5 -10 L-8 -15 Z',armor,'#16253a',1.1);
 path(c,'M-5 -14 L5 -14 L4 -10 L-4 -10 Z','#263248','#b39665',.8);
 path(c,'M-8 -20 Q-12 -15 -9 -10 L-5 -11 L-5 -19 Z','#344963','#192a3f',.9);
 var arm=air?-4:stride*3;line(c,6,-20,9+arm,-14,'#243349',5);ellipse(c,9+arm,-13,2.2,2.7,'#af8255');
 // Distinct helmet profile, with cream eye aperture rather than tiny pixels.
 path(c,'M-11 -25 Q-14 -34 -7 -37 Q0 -40 7 -36 Q13 -34 13 -28 L12 -23 Q6 -19 -2 -20 Q-9 -20 -11 -25 Z',grad(c,-10,-37,12,-22,[[0,'#8e9fb1'],[.26,'#526982'],[.6,'#293b56'],[1,'#1a2943']]),'#132037',1.25);
 path(c,'M-9 -32 Q-4 -37 4 -35 L7 -34 Q-2 -35 -8 -30 Z','#c1c3bc77');
 path(c,'M1 -33 Q9 -34 12 -30 L12 -24 Q8 -22 1 -23 Q-1 -27 1 -33 Z','#d7aa64','#745438',.85);
 path(c,'M3 -31 Q8 -32 10 -29 V-25 Q6 -24 3 -25 Z','#fcdfad','#5f4e49',.65);
 ellipse(c,6,-28.1,1.15,1.8,'#202a39');ellipse(c,9,-28.1,.8,1.5,'#202a39');
 path(c,'M-2 -38 Q-1 -42 3 -41 L6 -37 Z','#d1a269','#6d5147',.7);
 path(c,'M-8 -22 Q0 -24 8 -22 L5 -19 Q-2 -18 -8 -20 Z','#c85a42','#733842',.8);ellipse(c,-5,-21,2.1,1.3,'#f5a36e');
 c.restore();c.restore();
}
// Static background and settled terrain are cached at the final pixel size.
 // A changing pit is rendered from live collision faces, never a stale snapshot.
 function surface(w,h){var a=document.createElement('canvas');a.width=w;a.height=h;return a;}
 function worldTransform(c,view){
  c.beginPath();c.rect(view.x,view.y,view.drawWidth,view.drawHeight);c.clip();
  c.translate(view.x,view.y);c.scale(view.scale,view.scale);c.translate(-view.left,-view.top);
 }
 function geometryKey(faces){return faces.map(function(p){return [p.x,p.y,p.w,p.h].join(',');}).join(';');}
 function drawScene(c,rt,view,width,height){
  var key=[width,height,view.left,view.top,view.viewWidth,view.viewHeight,view.x,view.y,view.scale,image&&image.complete&&image.naturalWidth||0].join(':');
  var cache=sceneCaches.get(c);
  if(!cache||cache.key!==key){
   cache={key:key,bg:surface(width,height),ground:surface(width,height),last:null,ready:null};
   var b=cache.bg.getContext('2d');b.fillStyle='#16233a';b.fillRect(0,0,width,height);
   b.save();worldTransform(b,view);background(b,view,0);b.restore();
   sceneCaches.set(c,cache);
  }
  var faces=rt.solidPlatforms().filter(function(p){return !p.concealed&&p.kind!=='invisible'&&p.w>0&&p.h>0;});
  var current=geometryKey(faces);
  if(cache.ready===current){c.drawImage(cache.ground,0,0);return;}
  if(cache.last===current){
   var g=cache.ground.getContext('2d');g.setTransform(1,0,0,1,0,0);g.drawImage(cache.bg,0,0);
   g.save();worldTransform(g,view);terrain(g,faces);g.restore();cache.ready=current;
   c.drawImage(cache.ground,0,0);
  }else{
   // Moving/growing holes are exact this frame; don't rebuild a large cache every tick.
   c.drawImage(cache.bg,0,0);c.save();worldTransform(c,view);terrain(c,faces);c.restore();
  }
  cache.last=current;
 }
 function draw(c,rt,view,width,height,ratio,sx,sy){
 c.save();c.setTransform(1,0,0,1,0,0);drawScene(c,rt,view,width,height);
 worldTransform(c,view);portal(c,rt.door,rt);actor(c,rt.player,rt);
 (rt.particles||[]).forEach(function(p){c.save();c.globalAlpha=clamp(p.life/p.max,0,1);ellipse(c,p.x,p.y,p.r||1,p.r||1,p.color||'#ffe9b3');c.restore();});c.restore();
 c.save();c.setTransform(ratio,0,0,ratio,0,0);var mid=width/ratio/2,top=12;
 for(var i=0;i<5;i++){var x=mid+(i-2)*15;c.fillStyle=i<rt.level.stage?'#f7d798':'#1f304777';c.strokeStyle='#ffedc2';c.lineWidth=1;c.beginPath();c.moveTo(x,top);c.lineTo(x+4,top+4);c.lineTo(x,top+8);c.lineTo(x-4,top+4);c.closePath();c.fill();c.stroke();}
 if(rt.status==='dead'&&rt.statusT>=.6){c.font='600 13px system-ui';c.textAlign='center';c.fillStyle='#ffefcc';c.strokeStyle='#19263d';c.lineWidth=3;var msg='按方向键或跳跃重试';c.strokeText(msg,mid,top+32);c.fillText(msg,mid,top+32);}
 c.restore();
}
root.OODHD={eligible:eligible,draw:draw,exposed:exposed};
})(typeof globalThis!=='undefined'?globalThis:this);
