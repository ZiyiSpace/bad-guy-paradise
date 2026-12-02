from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np
from scipy import ndimage
import json
import math

root=Path(__file__).parent
folder=root/'poki-live/third-fifteenth'
def image(time):
    return np.asarray(Image.open(folder/f'detail-{time}.png').convert('RGB').resize((960,540),Image.Resampling.NEAREST))
def painted(a):
    return np.max(np.abs(a.astype(int)-np.array([68,11,9])),axis=2)<10
def bands(mask):
    out=[];previous={}
    for y,row in enumerate(mask):
        runs=[];start=None
        for x in range(len(row)+1):
            on=x<len(row) and row[x]
            if on and start is None:start=x
            if not on and start is not None:runs.append((start,x));start=None
        current={}
        for lo,hi in runs:
            if (lo,hi) in previous:
                i=previous[(lo,hi)];out[i][3]+=1
            else:i=len(out);out.append([lo,y,hi-lo,1])
            current[(lo,hi)]=i
        previous=current
    return out
data={}
a=image(1371)
data['stair']={'origin':[564,182],'bodies':bands(painted(a[182:288,564:786]))}
data['ceilingTeeth']={'origin':[174,77],'pixels':bands(painted(a[77:89,174:786]))}
a=image(1382)
labels,n=ndimage.label(painted(a))
components=[]
for label,s in enumerate(ndimage.find_objects(labels),1):
    if s is None:continue
    sy,sx=s
    if sx.stop-sx.start<40 and sy.stop-sy.start<60 and 200<sy.start<480:
        components.append([sx.start,sy.start,sx.stop-sx.start,sy.stop-sy.start])
print('row',components)
first=components[0]
x,y,w,h=first
mask=painted(a[y:y+h,x:x+w])
data['fallingDoor']={'bounds':first,'pixels':bands(mask)}
# Extract the visible silhouette as an actual pixel contour for collision and drawing.
points=set((int(x),int(y)) for y,x in zip(*np.where(mask)))
edges=set()
for x,y in points:
    for a,b in [((x,y),(x+1,y)),((x+1,y),(x+1,y+1)),
                ((x+1,y+1),(x,y+1)),((x,y+1),(x,y))]:
        if (b,a) in edges:edges.remove((b,a))
        else:edges.add((a,b))
contours=[]
while edges:
    a,b=edges.pop();chain=[a,b]
    while chain[-1]!=chain[0]:
        e=next((e for e in edges if e[0]==chain[-1]),None)
        if not e:break
        edges.remove(e);chain.append(e[1])
    if len(chain)<10:continue
    simple=[]
    for i,p in enumerate(chain[:-1]):
        prev=chain[i-1] if i else chain[-2];nxt=chain[i+1]
        if (p[0]-prev[0])*(nxt[1]-p[1])!=(p[1]-prev[1])*(nxt[0]-p[0]):
            simple.append([p[0]-w/2,p[1]-h/2])
    contours.append(simple)
data['fallingDoor']['contours']=contours
source=json.loads((root/'poki-live/third-fourteenth/measured-geometry.json').read_text())['curvedBlade']['contours']
target=painted(image(1372)[180:288,174:270])
best=None
for count in [1,4,6,8]:
    for scale in [1,1.2,1.4]:
        for cx in [188,194,200]:
            for cy in [264,270,276]:
                for phase in range(24):
                    angle=phase*math.pi/12
                    candidate=[]
                    for arm in range(count):
                        theta=angle+arm*math.tau/count
                        c=math.cos(theta)*scale;s=math.sin(theta)*scale
                        candidate.extend([[[x*c-y*s,x*s+y*c] for x,y in contour] for contour in source])
                    raster=Image.new('1',(96,108))
                    draw=ImageDraw.Draw(raster)
                    for contour in candidate:
                        draw.polygon([(cx+x-174,cy+y-180) for x,y in contour],fill=1)
                    mask=np.asarray(raster,dtype=bool)
                    union=int((mask|target).sum())
                    score=float((mask&target).sum()/union) if union else 0
                    if best is None or score>best['visibleMaskIoU']:
                        best=dict(arms=count,scale=scale,center=[cx,cy],angle=angle,
                                  visibleMaskIoU=score,contours=candidate)
data['spider']=best
print('visible blade fit',{k:v for k,v in best.items() if k!='contours'})
(folder/'measured-geometry.json').write_text(json.dumps(data,indent=2))
out=root.parent.parent/'only-one-door-replica/outputs/js/part-three-fifteenth-geometry.js'
out.write_text("/* Visible video pixel contours. Native source equivalence remains pending. */\n"
    "(function(root){var data="+json.dumps(data,separators=(',',':'))+
    ";if(typeof module==='object'&&module.exports)module.exports=data;"
    "else root.partThreeFifteenthGeometry=data;})(globalThis);\n")
print(out,'stair bodies',len(data['stair']['bodies']),'door contour',[len(c) for c in contours])
