"""Freeze visible shape masks from retained successful original captures."""
import json
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
RAW = Path(__file__).resolve().parent / "poki-live/part-two-eighth-door-raw"
RGB = (40, 75, 140)
sources = {
    1: "poki2-eighth1-pretrigger-bounce-0-initial.png",
    2: "poki2-eighth2-independent-entry-0-released-entry.png",
    3: "poki2-eighth3-middle-return-0-initial.png",
    4: "poki2-eighth4-shifting-last-row-1-spawn.png",
}
out = {}
for stage, name in sources.items():
    image = Image.open(RAW / name).convert("RGB")
    rectangles = {}
    if stage == 1:
        rectangles = {f"tip-{i}": (x,180,36,15) for i,x in enumerate([210,390,570,750])}
    elif stage == 2:
        rectangles = {f"raise-{i}": (x-18,y,36,15) for i,(x,y) in enumerate(
            [(912,396),(192,324),(804,252),(336,180),(624,108)])}
    elif stage == 3:
        rectangles = {f"lower-{i}": (x-18,381,36,15) for i,x in enumerate([840,732,624,516,408,300,192])}
        for i,(x,w,y) in enumerate([(0,174,252),(174,108,216),(282,108,180),(390,108,144),
                                   (498,108,108),(606,108,72),(714,108,36),(822,138,0)]):
            rectangles[f"teeth-{i}"] = (x,y,w,12)
    else:
        rectangles = {f"row-{y}": (246,y,468,6)
                      for y in [108,144,180,216,252,288,324,396]}
        rectangles["crusher-tip"] = (246,147,468,9)
        rectangles["row-324-shifted"] = (282,324,432,6)
    out[stage] = {}
    if stage == 1:
        rectangles.update({f"tooth-{i}":(x,180,36,12) for i,x in enumerate([210,390,570])})
    for key,(x,y,w,h) in rectangles.items():
        if key.startswith("tooth-"):
            i=int(key[-1])
            suffixes=["4-cross-end-0","9-cross-end-1","14-cross-end-2"]
            image=Image.open(RAW/f"poki2-eighth1-pretrigger-bounce-{suffixes[i]}.png").convert("RGB")
        if key == "crusher-tip":
            image=Image.open(RAW/"poki2-eighth4-shifting-last-row-32-floor-door-hop.png").convert("RGB")
        if key == "row-324-shifted":
            image=Image.open(RAW/"poki2-eighth4-shifting-last-row-23-seventh-low-left-exit.png").convert("RGB")
        runs = []
        for row in range(h):
            col = 0
            while col < w:
                if image.getpixel((x+col,y+row)) != RGB:
                    col += 1
                    continue
                start = col
                while col < w and image.getpixel((x+col,y+row)) == RGB:
                    col += 1
                runs.append([start,row,col-start,1])
        out[stage][key] = {"bounds":[x,y,w,h],"pixels":runs}
        image=Image.open(RAW/name).convert("RGB")
path = ROOT / "only-one-door-replica/outputs/js/part-two-bounce-pixels.js"
path.write_text("/* Frozen original visible blue shape masks. */\n(function(root){var pixels="+
                json.dumps(out,separators=(",",":"))+";\n"+
                "if(typeof module==='object'&&module.exports)module.exports=pixels;"+
                "else root.partTwoBouncePixels=pixels;})(typeof globalThis!=='undefined'?globalThis:this);\n")
print(path)
