from pathlib import Path
from PIL import Image
import numpy as np
import json

root=Path(__file__).parent
folder=root/'poki-live/third-fourteenth'
solid=np.array([78,16,12])
def painted(a):return np.max(np.abs(a.astype(int)-solid),axis=2)<12
def merge(mask,xs,ys):
    result=[];previous={}
    for row in range(mask.shape[0]):
        runs=[];start=None
        for col in range(mask.shape[1]+1):
            on=col<mask.shape[1] and mask[row,col]
            if on and start is None:start=col
            if not on and start is not None:
                runs.append((start,col));start=None
        current={}
        for lo,hi in runs:
            key=(lo,hi)
            if key in previous:
                index=previous[key];result[index][3]+=ys[row+1]-ys[row]
            else:
                index=len(result);result.append([xs[lo],ys[row],xs[hi]-xs[lo],ys[row+1]-ys[row]])
            current[key]=index
        previous=current
    return result
frames={}
blade_image=np.asarray(Image.open(folder/'guide-fourteenth-1215.png').convert('RGB').resize((960,540),Image.Resampling.NEAREST))
blade=painted(blade_image[220:325,260:390])
points=set((int(x),int(y)) for y,x in zip(*np.where(blade)))
components=[]
while points:
    start=points.pop();todo=[start];component={start}
    while todo:
        x,y=todo.pop()
        for n in [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]:
            if n in points:points.remove(n);component.add(n);todo.append(n)
    components.append(component)
pixels=max(components,key=len)
cx=(min(x for x,y in pixels)+max(x for x,y in pixels)+1)/2
cy=(min(y for x,y in pixels)+max(y for x,y in pixels)+1)/2
edges=set()
for x,y in pixels:
    for a,b in [((x,y),(x+1,y)),((x+1,y),(x+1,y+1)),
                ((x+1,y+1),(x,y+1)),((x,y+1),(x,y))]:
        if (b,a) in edges:edges.remove((b,a))
        else:edges.add((a,b))
contours=[]
while edges:
    a,b=edges.pop();chain=[a,b]
    while chain[-1]!=chain[0]:
        next_edge=next((e for e in edges if e[0]==chain[-1]),None)
        if next_edge is None:break
        edges.remove(next_edge);chain.append(next_edge[1])
    if len(chain)<20:continue
    simple=[]
    for i,p in enumerate(chain[:-1]):
        prev=chain[i-1] if i else chain[-2];nxt=chain[i+1]
        if (p[0]-prev[0])*(nxt[1]-p[1])!=(p[1]-prev[1])*(nxt[0]-p[0]):
            simple.append([p[0]-cx,p[1]-cy])
    contours.append(simple)
frames['curvedBlade']={'contours':contours,'sourceCenter':[cx+260,cy+220]}
for time in [1240,1255,1265]:
    a=np.asarray(Image.open(folder/f'guide-fourteenth-{time}.png').convert('RGB').resize((960,540),Image.Resampling.NEAREST))
    xs=[0,30]+list(range(66,931,36))+[960]
    ys=[0]+[round(5+n*35.5,1) for n in range(16) if 5+n*35.5<540]+[540]
    mask=np.zeros((len(ys)-1,len(xs)-1),dtype=bool)
    for j in range(len(ys)-1):
        for i in range(len(xs)-1):
            cx=int((xs[i]+xs[i+1])//2);cy=int((ys[j]+ys[j+1])//2)
            sample=a[max(0,cy-5):cy+5,max(0,cx-5):cx+5]
            mask[j,i]=painted(sample).mean()>.75
    bodies=merge(mask,xs,ys)
    cover=np.zeros((540,960),dtype=bool)
    for x,y,w,h in bodies:cover[int(y):int(y+h),x:x+w]=True
    remaining=painted(a)&~cover
    remaining[:85]=False;remaining[430:]=False
    remaining[:,850:]=False
    # Source teeth are twelve pixels deep. Ignore video overlays and door art.
    teeth=[]
    for x,y,w,h in [
        (30,193,12,12),(246,142,36,18),(390,82,48,30),(390,142,36,18),
        (246,241,36,12),(234,259,18,36),(354,271,36,18),(558,100,36,12),
        (546,154,36,36),(594,190,18,36),(682,100,24,12),(718,100,24,12),
        (594,324,18,72),(538,274,24,18),(210,345,36,18),(114,378,36,18)
    ]:
        region=remaining[y:y+h,x:x+w]
        bands=merge(region,list(range(w+1)),list(range(h+1)))
        if bands:teeth.append({'x':x,'y':y,'w':w,'h':h,'pixels':bands})
    frames[str(time)]={'bodies':bodies,'teeth':teeth}
output=root.parent.parent/'only-one-door-replica/outputs/js/part-three-fourteenth-geometry.js'
output.write_text("/* Measured visible guide tiles; input and motion equivalence pending. */\n"
    "(function(root){var data="+json.dumps(frames,separators=(',',':'))+
    ";if(typeof module==='object'&&module.exports)module.exports=data;"
    "else root.partThreeFourteenthGeometry=data;})(globalThis);\n")
(folder/'measured-geometry.json').write_text(json.dumps(frames,indent=2))
print(output)
for time,data in frames.items():
    if 'bodies' in data:print(time,len(data['bodies']),len(data['teeth']),data['bodies'])
    else:print(time,data['sourceCenter'],[len(c) for c in data['contours']])
