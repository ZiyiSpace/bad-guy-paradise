from pathlib import Path
import json
from PIL import Image,ImageDraw
root=Path(__file__).parent/'poki-live/third-second-door'
times=json.loads(Path('/tmp/poki-guide-times.json').read_text())
sheet=Image.new('RGB',(1440,((len(times)+2)//3)*128),'white')
draw=ImageDraw.Draw(sheet)
for i,t in enumerate(times):
    image=Image.open(root/f'guide-fourth-{t}.png').crop((0,280,1920,620)).resize((480,85))
    x,y=(i%3)*480,(i//3)*128
    sheet.paste(image,(x,y+20));draw.text((x+4,y+4),str(t),fill='black')
sheet.save('/tmp/seventh-fourth-guide-sheet.png')
print('/tmp/seventh-fourth-guide-sheet.png')
