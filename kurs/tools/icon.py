# App-Symbol der neuen Version: Fjord mit roter Hütte auf grünem Grund.
# Aufruf: python3 tools/icon.py  → icons/*.png und (optional) android/res/mipmap-*
from PIL import Image, ImageDraw
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def icon(n, pad=0):
    s = 1024; im = Image.new('RGB', (s, s), '#1d6b5b'); d = ImageDraw.Draw(im)
    k = 1 - 2 * pad
    def P(x, y): return (s * pad + x * k, s * pad + y * k)
    d.ellipse([P(640, 210), P(780, 350)], fill='#f3d98b')                      # Sonne
    d.polygon([P(0, 690), P(250, 330), P(470, 640), P(620, 420), P(1024, 760), P(1024, 1024), P(0, 1024)], fill='#2f8a75')
    d.polygon([P(250, 330), P(320, 430), P(280, 410), P(240, 445), P(195, 410)], fill='#ffffff')  # Schnee
    d.polygon([P(0, 780), P(1024, 740), P(1024, 1024), P(0, 1024)], fill='#a9d6c9')            # Wasser
    d.polygon([P(0, 860), P(1024, 830), P(1024, 1024), P(0, 1024)], fill='#7cbfae')
    d.rectangle([P(560, 640), P(760, 770)], fill='#b8322a')                     # Hütte
    d.polygon([P(540, 650), P(660, 560), P(780, 650)], fill='#3a2a22')
    d.rectangle([P(640, 700), P(680, 770)], fill='#f6efe3')
    return im.resize((n, n), Image.LANCZOS)

os.makedirs(f'{ROOT}/icons', exist_ok=True)
for n in (180, 192, 512): icon(n).save(f'{ROOT}/icons/icon-{n}.png')
icon(512, pad=0.1).save(f'{ROOT}/icons/icon-maskable-512.png')
if len(sys.argv) > 1:
    R = sys.argv[1]
    for name, n in [('mdpi', 48), ('hdpi', 72), ('xhdpi', 96), ('xxhdpi', 144), ('xxxhdpi', 192)]:
        os.makedirs(f'{R}/mipmap-{name}', exist_ok=True); icon(n).save(f'{R}/mipmap-{name}/ic_launcher.png')
