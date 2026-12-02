from pathlib import Path
from PIL import Image
import numpy as np
import json
from collections import Counter
from scipy import ndimage

folder=Path(__file__).parent/'poki-live/third-sixteenth'
def image(t):
    return np.asarray(Image.open(folder/f'detail-{t:g}.png').convert('RGB').resize((960,540),Image.Resampling.NEAREST))
sample=image(1404)
print('colors',Counter(map(tuple,sample.reshape(-1,3).tolist())).most_common(5))
solid=np.array([43,5,2])
def mask(t):
    a=image(t)
    return ndimage.median_filter(np.max(np.abs(a.astype(int)-solid),axis=2)<12,size=3)
def bands(a):
    result=[]; active={}
    for y,row in enumerate(a):
        edges=np.flatnonzero(np.diff(np.r_[False,row,False].astype(int)))
        intervals=[(int(edges[i]),int(edges[i+1]-edges[i])) for i in range(0,len(edges),2)]
        new={}
        for x,w in intervals:
            if (x,w) in active:
                r=active[(x,w)];r[3]+=1
            else:
                r=[x,y,w,1]
            new[(x,w)]=r
        result.extend(v for k,v in active.items() if k not in new)
        active=new
    result.extend(active.values())
    return [r for r in result if r[2]>=3 and r[3]>=3]
all_rows=[]
for stage,start,end,step in [(1,1404,1427,.5),(2,1430,1459,.5),(3,1464,1479,.5),(4,1484,1511,.5),(5,1515,1604,1)]:
    offset=0;prev=None
    for t in np.arange(start,end+.01,step):
        if not (folder/f'detail-{t:g}.png').exists():continue
        a=mask(t)
        best=(0,0)
        if stage>=2 and prev is not None:
            scores=[]
            for shift in range(-216,217):
                lo=max(55,55+shift);hi=min(445,445+shift)
                one=a[lo:hi,30:930];two=prev[lo-shift:hi-shift,30:930]
                union=np.logical_or(one,two).sum()
                edges1=np.logical_xor(one[1:],one[:-1])
                edges2=np.logical_xor(two[1:],two[:-1])
                # Horizontal boundaries distinguish square pads from a repetitive shaft.
                near1=ndimage.maximum_filter1d(edges1,size=5,axis=0)
                near2=ndimage.maximum_filter1d(edges2,size=5,axis=0)
                edge_score=(np.logical_and(edges1,near2).sum()+np.logical_and(edges2,near1).sum())/max(1,edges1.sum()+edges2.sum())
                score=.4*np.logical_and(one,two).sum()/max(1,union)+.6*edge_score-abs(shift)*.000015
                scores.append((score,shift))
            best=max(scores);offset+=best[1]
        rs=bands(a)
        all_rows.append(dict(stage=stage,time=float(t),offset=offset,
            shift=best[1],similarity=round(best[0],4),rects=rs))
        prev=a
    current=[r for r in all_rows if r['stage']==stage]
    print('stage',stage,[(r['time'],r['offset'],r['shift'],r['similarity']) for r in current[::4]])
(folder/'geometry-track.json').write_text(json.dumps(all_rows,indent=2))
for stage in range(1,6):
    rows=[r for r in all_rows if r['stage']==stage]
    # A world mosaic is a measurement aid; moving parts remain separate observations.
    low=min(-r['offset'] for r in rows);high=max(540-r['offset'] for r in rows)
    canvas=Image.new('RGB',(960,high-low),'#695956')
    for r in rows:
        im=Image.fromarray(image(r['time'])).crop((0,60,960,440))
        canvas.paste(im,(0,60-r['offset']-low))
    canvas.save(folder/f'stage-{stage}-world-mosaic.png')
print('saved',len(all_rows))
