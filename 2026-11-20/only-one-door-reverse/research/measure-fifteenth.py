from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np
from scipy import ndimage
import json
from collections import Counter

folder=Path(__file__).parent/'poki-live/third-fifteenth'
rows=[]
for path in sorted(folder.glob('detail-*.png'),key=lambda p:float(p.stem[7:])):
    image=Image.open(path).convert('RGB').resize((960,540),Image.Resampling.NEAREST)
    a=np.asarray(image)
    mask=a.max(axis=2)<25
    mask[:60]=False
    mask[470:]=False
    labels,n=ndimage.label(mask)
    candidates=[]
    for label,slices in enumerate(ndimage.find_objects(labels),1):
        if slices is None:continue
        sy,sx=slices
        w=sx.stop-sx.start;h=sy.stop-sy.start
        pixels=int((labels[slices]==label).sum())
        if pixels>6 and w>=2 and h>=2:
            candidates.append(dict(x=sx.start,y=sy.start,w=w,h=h,pixels=pixels))
    rows.append(dict(time=float(path.stem[7:]),candidates=candidates,
                     colors=Counter(image.getdata()).most_common(4)))
(folder/'player-track.json').write_text(json.dumps(rows,indent=2))
for stage,(start,end) in enumerate([(1292,1317),(1318,1331),(1333,1348),(1352,1378),(1379,1394)],1):
    selected=[r for r in rows if start<=r['time']<=end and r['time']%1==0]
    sheet=Image.new('RGB',(1600,((len(selected)+3)//4)*245),'#222')
    draw=ImageDraw.Draw(sheet)
    for i,r in enumerate(selected):
        image=Image.open(folder/f"detail-{r['time']:g}.png")
        image.thumbnail((400,225))
        x=i%4*400;y=i//4*245
        sheet.paste(image,(x,y))
        draw.text((x+4,y+228),str(r['time']),fill='white')
    sheet.save(folder/f'contact-{stage}.png')
    print(stage,[(r['time'],r['candidates']) for r in selected])
print('colors',rows[5]['colors'])
