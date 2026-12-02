from pathlib import Path
from PIL import Image
import numpy as np
import json

root=Path(__file__).parent/'poki-live/third-thirteenth'
groups={'first':(1055,1070.5,90),'fourth':(1121,1133,300),'fifth':(1136,1155.5,150)}
results={}
for name,(start,end,max_change) in groups.items():
    paths=sorted((p for p in root.glob('detail-*.png') if p.stem[7:].replace('.','').isdigit()
        and start<=float(p.stem[7:])<=end),key=lambda p:float(p.stem[7:]))
    masks=[]
    for p in paths:
        a=np.asarray(Image.open(p).convert('RGB').resize((320,180),Image.Resampling.NEAREST))
        masks.append((a[:,:,0]<106)&(a[:,:,1]<45)&(a[:,:,2]<45))
    offset=0;offsets=[0]
    for i in range(1,len(masks)):
        previous,current=masks[i-1],masks[i]
        best=None
        for delta in range(-max_change//3,max_change//3+1):
            lo=max(20,20-delta);hi=min(155,155-delta)
            if hi-lo<45:continue
            a=previous[lo+delta:hi+delta,12:308]
            b=current[lo:hi,12:308]
            union=np.count_nonzero(a|b)
            score=np.count_nonzero(a^b)/max(100,union)+abs(delta)*.00001
            if best is None or score<best[0]:best=(score,delta)
        offset+=best[1];offsets.append(offset)
    origin=min(0,min(offsets))
    offsets=[y-origin for y in offsets]
    height=max(offsets)+180
    canvas=np.zeros((height,320),dtype=bool)
    seen=np.zeros_like(canvas)
    for mask,y in zip(masks,offsets):
        # New lower strips reveal the world; existing cells retain the earlier
        # visible geometry instead of turning animated gaps into filled walls.
        valid=np.ones_like(mask)
        valid[:25]=False
        valid[145:]=False
        region=canvas[y:y+180];known=seen[y:y+180]
        region[valid&~known]=mask[valid&~known]
        known[valid]=True
    # Side walls are always visibly solid. Screens reveal lower rows later.
    canvas[:,:10]=True;canvas[:,310:]=True
    # Video annotations create small holes within wide solid silhouettes.
    # Fill only short enclosed holes, keeping the visible corridors open.
    for row in canvas:
        starts=np.where(~row & np.roll(row,1))[0]
        ends=np.where(~row & np.roll(row,-1))[0]
        for x,e in zip(starts,ends):
            if 0<x<=e<319 and e-x<6:row[x:e+1]=True
    rectangles=[];active={}
    for y,row in enumerate(canvas):
        starts=np.where(row&~np.roll(row,1))[0].tolist()
        if row[0] and (not starts or starts[0]!=0):starts.insert(0,0)
        ends=np.where(row&~np.roll(row,-1))[0].tolist()
        if row[-1] and (not ends or ends[-1]!=319):ends.append(319)
        runs=[(int(x),int(e-x+1)) for x,e in zip(starts,ends)]
        new={}
        for run in runs:
            if run in active:
                index=active[run];rectangles[index][3]+=3
            else:
                index=len(rectangles);rectangles.append([run[0]*3,y*3,run[1]*3,3])
            new[run]=index
        active=new
    im=Image.new('RGB',(960,height*3),(120,101,126))
    from PIL import ImageDraw
    draw=ImageDraw.Draw(im)
    for x,y,w,h in rectangles:draw.rectangle((x,y,x+w-1,y+h-1),fill=(87,24,25))
    im.save(root/(name+'-stitched.png'))
    results[name]={'height':height*3,'origin':origin*3,'rectangles':rectangles,
        'offsets':[[float(p.stem[7:]),int(y*3)] for p,y in zip(paths,offsets)]}
    # Structural collision bands use the visible 36px stair cadence. Teeth are
    # exported separately from upward exposed edges instead of solid tips.
    bodies=[];teeth=[];active={}
    for y in range(0,height*3,36):
        band=canvas[min(height-1,(y+21)//3)]
        runs=[];x=0
        while x<320:
            if not band[x]:x+=1;continue
            e=x+1
            while e<320 and band[e]:e+=1
            if (e-x)*3>=30:runs.append((x*3,(e-x)*3))
            x=e
        new={}
        for run in runs:
            if run in active:
                index=active[run];bodies[index][3]+=36
            else:
                index=len(bodies);bodies.append([run[0],y,run[1],36])
                if name=='fourth' and y>=180 and run[1]>60:
                    x,w=run
                    edge=x+w-36 if x==0 else x
                    previous=canvas[max(0,y//3-3),min(319,(edge+18)//3)]
                    if not previous:teeth.append([edge,y-12,36,12])
            new[run]=index
        active=new
    results[name]['bodies']=bodies
    results[name]['teeth']=teeth
    print(name,results[name]['height'],len(rectangles),results[name]['offsets'])
(root/'stitched-geometry.json').write_text(json.dumps(results,indent=2))
