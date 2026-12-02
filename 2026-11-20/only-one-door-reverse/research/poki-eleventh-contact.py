from pathlib import Path
from PIL import Image, ImageDraw
import sys

root = Path(__file__).resolve().parent / "poki-live/third-eleventh"
times = [float(value) for value in sys.argv[1:]]
if not times:
    times = list(range(812, 853, 2))
sheet = Image.new("RGB", (1440, 288 * ((len(times) + 2) // 3)), "#ffffff")
draw = ImageDraw.Draw(sheet)
for index, time in enumerate(times):
    tag = str(int(time)) if time.is_integer() else str(time)
    path = root / ("guide-eleventh-" + tag + ".png")
    image = Image.open(path).convert("RGB").resize((480, 270))
    x, y = index % 3 * 480, index // 3 * 288
    sheet.paste(image, (x, y + 18))
    draw.text((x + 10, y + 2), tag, fill="black")
output = root / ("eleventh-contact-" + str(sys.argv[1] if len(sys.argv) > 1 else "detail") + ".png")
sheet.save(output)
print(output)
