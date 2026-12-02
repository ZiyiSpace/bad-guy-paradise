from pathlib import Path
from PIL import Image, ImageDraw
from scipy import ndimage
import numpy as np
import json
from collections import Counter

folder=Path(__file__).parent/'poki-live/third-sixteenth'
observations=json.loads((folder/'detail-log.json').read_text())
rows=[]
for observation in observations:
    path=Path(observation['path'])
    a=np.asarray(Image.open(path).convert('RGB').resize((960,540),Image.Resampling.NEAREST))
    mask=a.max(axis=2)<25
    mask[:60]=False;mask[470:]=False
    labels,n=ndimage.label(mask)
    candidates=[]
    for label,slices in enumerate(ndimage.find_objects(labels),1):
        if slices is None:continue
        sy,sx=slices;w=sx.stop-sx.start;h=sy.stop-sy.start
        pixels=int((labels[slices]==label).sum())
        if pixels>8 and 1<=w<=60 and 1<=h<=80:
            candidates.append(dict(x=sx.start,y=sy.start,w=w,h=h,pixels=pixels))
    rows.append(dict(time=observation['time'],candidates=candidates,
        colors=Counter(map(tuple,a.reshape(-1,3).tolist())).most_common(3)))
(folder/'player-track.json').write_text(json.dumps(rows,indent=2))
for stage,(start,end,step) in enumerate([(1404,1430,1),(1431,1460,1),(1464,1480,1),
                                      (1484,1513,1),(1514,1605,2)],1):
    selected=[r for r in rows if start<=r['time']<=end and (r['time']-start)%step==0]
    for batch in range(0,len(selected),28):
        sheet=Image.new('RGB',(1600,((min(28,len(selected)-batch)+3)//4)*245),'#222')
        draw=ImageDraw.Draw(sheet)
        for i,r in enumerate(selected[batch:batch+28]):
            im=Image.open(folder/f"detail-{r['time']:g}.png")
            im.thumbnail((400,225));x=i%4*400;y=i//4*245
            sheet.paste(im,(x,y));draw.text((x+4,y+228),str(r['time']),fill='white')
        sheet.save(folder/f'stage-{stage}-contact-{batch//28}.png')
    print(stage,len(selected),'frames',
          [(r['time'],r['candidates']) for r in selected[::max(1,len(selected)//6)]])
print('total',len(rows),'colors',rows[1]['colors'])
