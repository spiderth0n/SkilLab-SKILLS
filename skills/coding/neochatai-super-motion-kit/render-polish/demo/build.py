#!/usr/bin/env python3
"""Render the demo: before, after, and the passes switched on one group at a time.

    python build.py --blender "<path to blender>" --out renders/

Writes before_after.jpg and passes.jpg into --out. About 3 minutes on a mid-range GPU.
"""
import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument('--blender', default=os.environ.get('BLENDER') or shutil.which('blender'))
ap.add_argument('--out', default=str(HERE / 'renders'))
args = ap.parse_args()
if not args.blender:
    sys.exit('Blender not found: pass --blender or set BLENDER.')
out = Path(args.out).resolve()
out.mkdir(parents=True, exist_ok=True)

LENS = ('bloom', 'halation', 'flare', 'grade', 'grain')
NUMBER = dict(bloom=11, halation=12, flare=13, grade=16, grain=17)
STEPS = ((0, 'before'), (1, '01 cracks'), (2, '02 grass'), (4, '03-04 leaves'), (5, '05 wear'),
         (6, '06 glass'), (7, '07 soft shadows'), (8, '08 sky'), (9, '09 haze'), (10, '10 focus'),
         (13, '11-13 glow, flare'), (17, '14-17 film look'))
W, H = 540, 960
renders = {}


def render(upto, size=(W, H)):
    key = (upto, size)
    if key not in renders:
        png = out / f'scene_{upto:02d}_{size[0]}.png'
        r = subprocess.run([args.blender, '-b', '--factory-startup', '--python', str(HERE / 'scene.py'), '--',
                            '--upto', str(upto), '--res', f'{size[0]}x{size[1]}', '--out', str(png)],
                           capture_output=True, text=True)
        sun = next((l.split()[1:3] for l in r.stdout.splitlines() if l.startswith('SUN ')), None)
        if r.returncode or not sun or not png.exists():
            sys.exit(r.stdout[-3000:] + r.stderr[-3000:])
        renders[key] = (png, ','.join(sun))
    return renders[key]


def step(n, size=(W, H)):
    """The picture with passes 1..n: 11-13, 16 and 17 are added by the lens script."""
    in_scene = n if n <= 10 else (10 if n <= 13 else 15)
    png, sun = render(in_scene, size)
    if n <= 10:
        return Image.open(png).convert('RGB')
    skip = ','.join(k for k in LENS if NUMBER[k] > n)
    done = out / f'step_{n:02d}_{size[0]}.png'
    subprocess.run([sys.executable, str(HERE.parent / 'scripts' / 'finish_lens.py'), str(png), str(done),
                    '--sun', sun, '--skip', skip], check=True)
    return Image.open(done).convert('RGB')


def font(px):
    for name in ('arialbd.ttf', 'DejaVuSans-Bold.ttf', 'Helvetica.ttc'):
        try:
            return ImageFont.truetype(name, px)
        except OSError:
            pass
    return ImageFont.load_default(px)


def label(img, text, px):
    d = ImageDraw.Draw(img)
    f = font(px)
    w = d.textlength(text, font=f)
    d.rectangle((0, img.height - px * 2, w + px * 1.4, img.height), fill=(12, 14, 24))
    d.text((px * 0.7, img.height - px * 1.55), text, font=f, fill=(255, 255, 255))
    return img


pair = Image.new('RGB', (1612, 1422), (255, 255, 255))
for i, (n, text) in enumerate(((0, 'BEFORE'), (17, 'AFTER, 17 passes'))):
    pair.paste(label(step(n, (1080, 1920)).resize((800, 1422), Image.LANCZOS), text, 30), (i * 812, 0))
pair.save(out / 'before_after.jpg', quality=90)

cw, ch = 360, 640
sheet = Image.new('RGB', (cw * 6 + 30, ch * 2 + 6), (255, 255, 255))
for i, (n, text) in enumerate(STEPS):
    cell = label(step(n).resize((cw, ch), Image.LANCZOS), text, 20)
    sheet.paste(cell, ((i % 6) * (cw + 6), (i // 6) * (ch + 6)))
sheet.save(out / 'passes.jpg', quality=90)
print('wrote', out / 'before_after.jpg', 'and', out / 'passes.jpg')
