# Strenges App-Symbol: schwarzes Quadrat, eckige Norwegen-Flagge, Monospace-Schrift "hei_"
from PIL import Image, ImageDraw, ImageFont
import os, sys
R = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'res')
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
def icon(n):
    s = 512; im = Image.new('RGB', (s, s), '#000000'); d = ImageDraw.Draw(im)
    x0, y0, w, h = 96, 112, 320, 232
    d.rectangle([x0 - 6, y0 - 6, x0 + w + 6, y0 + h + 6], outline='#ffffff', width=4)
    d.rectangle([x0, y0, x0 + w, y0 + h], fill='#ba0c2f')
    cx = x0 + int(w * 8 / 22); cy = y0 + h // 2
    d.rectangle([cx - 29, y0, cx + 29, y0 + h], fill='white'); d.rectangle([x0, cy - 29, x0 + w, cy + 29], fill='white')
    d.rectangle([cx - 15, y0, cx + 15, y0 + h], fill='#00205b'); d.rectangle([x0, cy - 15, x0 + w, cy + 15], fill='#00205b')
    f = ImageFont.truetype(FONT, 76)
    d.text((x0 - 6, 382), 'hei_', font=f, fill='#ffffff')
    return im.resize((n, n), Image.LANCZOS)
for name, n in [('mdpi', 48), ('hdpi', 72), ('xhdpi', 96), ('xxhdpi', 144), ('xxxhdpi', 192)]:
    os.makedirs(f'{R}/mipmap-{name}', exist_ok=True); icon(n).save(f'{R}/mipmap-{name}/ic_launcher.png')
icon(512).save(os.path.join(R, '..', 'icon512.png'))
