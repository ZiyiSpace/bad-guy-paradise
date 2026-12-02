import sys
from pathlib import Path
from PIL import Image, ImageDraw

times = [int(t) for t in sys.argv[1:]]
root = Path(__file__).parent / 'poki-live/third-second-door'
sheet = Image.new('RGB', (960, ((len(times) + 2) // 3) * 196), '#fff')
draw = ImageDraw.Draw(sheet)
for i, time in enumerate(times):
    image = Image.open(root / f'guide-fourth-{time}.png')
    image.thumbnail((320, 180))
    x, y = (i % 3) * 320, (i // 3) * 196
    sheet.paste(image, (x, y + 16))
    draw.text((x + 4, y + 2), str(time), fill='black')
path = Path('/tmp/poki-guide-contact.png')
sheet.save(path)
print(path)
