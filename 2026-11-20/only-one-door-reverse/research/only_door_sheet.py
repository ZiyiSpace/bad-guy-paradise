import subprocess
import sys
import io
from PIL import Image, ImageDraw

chapter, start, stop, interval = map(int, sys.argv[1:5])
times = list(range(start, stop, interval))
for batch in range(0, len(times), 20):
    selected = times[batch:batch+20]
    sheet = Image.new("RGB", (2560, ((len(selected)+3)//4)*388), "#111111")
    draw = ImageDraw.Draw(sheet)
    for i, t in enumerate(selected):
        r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", str(t),
                            "-i", f"/tmp/only-door-ch{chapter}.mp4", "-frames:v", "1",
                            "-vf", "scale=640:360", "-f", "image2pipe", "-vcodec", "png", "-"],
                            capture_output=True, check=True)
        im = Image.open(io.BytesIO(r.stdout))
        x, y = (i%4)*640, (i//4)*388
        sheet.paste(im, (x, y))
        draw.text((x+10, y+365), f"CH{chapter} {t//60:02}:{t%60:02} ({t}s)", fill="white")
    path = f"/tmp/only-door-ch{chapter}-{start}-{stop}-{interval}-{batch//20}.jpg"
    sheet.save(path)
    print(path)
