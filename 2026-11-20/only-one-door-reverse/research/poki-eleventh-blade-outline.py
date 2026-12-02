"""Trace visible guide pixels and fit the symmetry of the occluded lower half."""
from pathlib import Path
import sys, json
sys.path.insert(0, "/tmp/level-devil-contours")
import cv2
import numpy as np
from PIL import Image, ImageDraw

root = Path(__file__).resolve().parent
image = np.asarray(Image.open(root / "poki-live/third-eleventh/guide-eleventh-921.2.png").convert("RGB").resize((960, 540)))
red = np.linalg.norm(image.astype(float) - np.array([114,41,49]), axis=2) < 28
radius, cx, cy = 60, 372, 252
sample_y, sample_x = np.mgrid[184:250,310:431]
comparisons = []
for count in (6,8,10):
    angle = np.pi*2/count
    for centre_x in range(366,385):
        dx,dy=sample_x-centre_x,sample_y-cy
        tx=np.rint(centre_x+dx*np.cos(angle)-dy*np.sin(angle)).astype(int)
        ty=np.rint(cy+dx*np.sin(angle)+dy*np.cos(angle)).astype(int)
        valid=(ty<250)&(ty>=184)&(tx>=310)&(tx<431)
        valid &= ~((tx>=425)&(ty>=245))
        a,b=red[sample_y,sample_x][valid],red[ty[valid],tx[valid]]
        iou=float((a&b).sum()/max(1,(a|b).sum()))
        comparisons.append({"blades":count,"x":centre_x,"iou":iou})
best=max(comparisons,key=lambda x:x["iou"])
cx=best["x"]
yy, xx = np.mgrid[-radius:radius+1, -radius:radius+1]
votes=np.zeros(xx.shape);samples=np.zeros(xx.shape)
for index in range(best["blades"]):
    angle=index*np.pi*2/best["blades"]
    tx=np.rint(cx+xx*np.cos(angle)-yy*np.sin(angle)).astype(int)
    ty=np.rint(cy+xx*np.sin(angle)+yy*np.cos(angle)).astype(int)
    valid=(ty<250)&(ty>=180)&(tx>=305)&(tx<435)&~((tx>=425)&(ty>=245))
    votes[valid]+=red[ty[valid],tx[valid]]
    samples[valid]+=1
mask=((votes>=samples/2)&(samples>0)).astype(np.uint8)
mask[xx*xx+yy*yy<16]=1
contours, hierarchy = cv2.findContours(mask*255, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)
outer = max(contours, key=cv2.contourArea)
outer = cv2.approxPolyDP(outer, 0.65, True).reshape(-1,2)
vertices = ((outer - radius) / radius).round(5).tolist()
data = {"scope":"Visible guide pixels, not original assets. Occluded lower half inferred by measured eightfold rotational symmetry.",
        "frame":921.2,"centre":[cx,cy],"radius":radius,"vertices":vertices,
        "symmetryComparison":sorted(comparisons,key=lambda x:-x["iou"])[:10],
        "unverified":["Centre and symmetry fit to other guide frames","Exact original blade contour and animation phase"]}
(root / "poki-third-eleventh-blade-outline.json").write_text(json.dumps(data,indent=2))
preview = Image.new("RGB",(720,400),"#6e817f")
draw = ImageDraw.Draw(preview)
draw.polygon([(180+x*150,200+y*150) for x,y in vertices],fill="#722931")
preview.paste(Image.fromarray(image[180:253,300:445]).resize((435,219)),(285,80))
preview.save(root / "poki-live/third-eleventh/blade-outline-comparison.png")
print({"vertices":len(vertices),"area":cv2.contourArea(outer.astype(np.float32)),"output":str(root / "poki-third-eleventh-blade-outline.json")})
