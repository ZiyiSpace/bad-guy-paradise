"""Arrange observed video frames; do not infer source engine state."""
from pathlib import Path
from PIL import Image, ImageDraw

root = Path(__file__).parent / "poki-live/third-ninth"
groups = {
    "first": [735, 735.5, 736, 736.5, 737, 737.5, 738, 738.5,
              739, 739.5, 740, 740.5, 741, 741.5, 742, 742.5,
              743, 743.5, 744, 744.5, 745, 746.5],
    "remaining": [749, 752, 755, 758, 761, 764, 767, 773,
                  776, 783, 786, 793, 796, 799, 802, 805, 808],
    "actor-entry": [747, 747.25, 747.5, 748, 748.5, 749.5, 751, 753, 754,
                    754.25, 754.5, 754.75, 756, 757, 759, 760.5, 762,
                    778, 779, 779.5, 780.5, 781, 781.5, 782, 782.5, 784, 784.5, 785],
}
for name, times in groups.items():
    width, height, columns = 480, 292, 3
    sheet = Image.new("RGB", (width * columns,
                             height * ((len(times) + columns - 1) // columns)), "white")
    draw = ImageDraw.Draw(sheet)
    for i, time in enumerate(times):
        image = Image.open(root / f"guide-tenth-{time}.png").convert("RGB")
        image.thumbnail((width, 270))
        x, y = (i % columns) * width, (i // columns) * height
        sheet.paste(image, (x, y + 22))
        draw.text((x + 6, y + 4), f"Observed video {time}s", fill="black")
    path = root / f"guide-tenth-contact-{name}.png"
    sheet.save(path)
    print(path)
