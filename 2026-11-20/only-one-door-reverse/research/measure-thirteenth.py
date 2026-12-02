from pathlib import Path
from PIL import Image
import numpy as np
import json

root=Path(__file__).parent/'poki-live/third-thirteenth'
rows=[]
for path in sorted((p for p in root.glob('detail-*.png') if p.stem[7:].replace('.','').isdigit()),key=lambda p:float(p.stem.split('-')[1])):
    a=np.asarray(Image.open(path).convert('RGB'))
    mask=(a[:,:,:3].max(axis=2)<32)
    mask[:80]=False
    mask[950:]=False
    ys,xs=np.where(mask)
    if not len(xs):continue
    points=set(zip(xs.tolist(),ys.tolist()))
    candidates=[]
    while points:
        start=points.pop()
        connected=[start]
        todo=[start]
        while todo:
            x,y=todo.pop()
            for neighbor in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                if neighbor in points:
                    points.remove(neighbor)
                    todo.append(neighbor)
                    connected.append(neighbor)
        x0=min(p[0] for p in connected);x1=max(p[0] for p in connected)
        y0=min(p[1] for p in connected);y1=max(p[1] for p in connected)
        if 10<=x1-x0<=55 and 15<=y1-y0<=75 and len(connected)>50:
            candidates.append(dict(x=x0/2,y=y0/2,w=(x1-x0+1)/2,h=(y1-y0+1)/2,pixels=len(connected)))
    rows.append(dict(time=float(path.stem.split('-')[1]),candidates=candidates))
(root/'player-track.json').write_text(json.dumps(rows,indent=2))
print(json.dumps(rows,indent=2))
