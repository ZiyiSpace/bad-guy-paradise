from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
import json
from collections import Counter

root=Path(__file__).parent/'poki-live/third-fourteenth'
rows=[]
for path in sorted(root.glob('detail-*.png'),key=lambda p:float(p.stem[7:])):
    a=np.asarray(Image.open(path).convert('RGB'))
    mask=a.max(axis=2)<32
    mask[:90]=False
    mask[900:]=False
    ys,xs=np.where(mask)
    points=set(zip(xs.tolist(),ys.tolist()))
    candidates=[]
    while points:
        start=points.pop();connected=[start];todo=[start]
        while todo:
            x,y=todo.pop()
            for neighbor in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                if neighbor in points:
                    points.remove(neighbor);todo.append(neighbor);connected.append(neighbor)
        x0=min(p[0] for p in connected);x1=max(p[0] for p in connected)
        y0=min(p[1] for p in connected);y1=max(p[1] for p in connected)
        if 8<=x1-x0<=80 and 8<=y1-y0<=80 and len(connected)>50:
            candidates.append(dict(x=x0/2,y=y0/2,w=(x1-x0+1)/2,h=(y1-y0+1)/2,pixels=len(connected)))
    rows.append(dict(time=float(path.stem[7:]),candidates=candidates))
(root/'player-track.json').write_text(json.dumps(rows,indent=2))
for start,end in [(1170,1198),(1203,1219),(1224,1239),(1274,1288)]:
    selected=[r for r in rows if start<=r['time']<=end]
    sheet=Image.new('RGB',(1600,((len(selected)+3)//4)*245),'#222')
    draw=ImageDraw.Draw(sheet)
    for i,r in enumerate(selected):
        img=Image.open(root/f"detail-{r['time']:g}.png");img.thumbnail((400,225))
        x=i%4*400;y=i//4*245
        sheet.paste(img,(x,y));draw.text((x+4,y+228),str(r['time']),fill='white')
    sheet.save(root/f'detail-contact-{start}.png')
    print(start,[(r['time'],r['candidates']) for r in selected])
print('colors',Counter(Image.open(root/'guide-fourteenth-1240.png').resize((960,540)).convert('RGB').getdata()).most_common(5))
