#!/usr/bin/env python3
"""render-polish: the lens passes. Works on frames from any renderer (or a photo).

    python finish_lens.py in.png out.png [--sun 0.3,0.2] [--strength 1.0]
    python finish_lens.py frames/ finished/ --sun sun.json

Passes: 11 bloom, 12 halation, 13 lens flare, 16 colour grade, 17 film grain.
--sun is the light's place in the frame as x,y from the top left (0..1), or a JSON file
{"0001": [x, y], ...} keyed by the digits in each frame's name. No --sun means no flare.
--skip bloom,grain turns passes off. Needs numpy, scipy, pillow.
"""
import argparse
import json
import re
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates

LUMA = np.array([0.2126, 0.7152, 0.0722], np.float32)


def to_linear(c):
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def to_srgb(c):
    return np.where(c <= 0.0031308, c * 12.92, 1.055 * np.clip(c, 0, None) ** (1 / 2.4) - 0.055)


def blur(img, sigma):
    """Fast wide gaussian: shrink, blur, grow back."""
    step = max(1, int(sigma // 4))
    small = img[::step, ::step]
    small = gaussian_filter(small, sigma=(sigma / step, sigma / step, 0), mode='nearest')
    if step == 1:
        return small
    h, w = img.shape[:2]
    yy, xx = np.meshgrid(np.arange(h) / step, np.arange(w) / step, indexing='ij')
    return np.stack([map_coordinates(small[..., k], [yy, xx], order=1, mode='nearest') for k in range(3)], -1)


def highlights(lin, threshold):
    lum = lin @ LUMA
    keep = np.clip((lum - threshold) / max(1 - threshold, 1e-3), 0, 1)
    return lin * keep[..., None]


def screen(a, b):
    return 1 - (1 - np.clip(a, 0, 1)) * (1 - np.clip(b, 0, 1))


def bloom(lin, k, amount):
    hi = highlights(lin, 0.62)
    glow = blur(hi, 4 * k) * 0.45 + blur(hi, 18 * k) * 0.35 + blur(hi, 64 * k) * 0.3
    return screen(lin, glow * amount)


def halation(lin, k, amount):
    """Film's red-orange fringe around the hardest highlights."""
    hi = highlights(lin, 0.8)
    ring = np.clip(blur(hi, 7 * k) - hi * 0.6, 0, None)
    tint = (ring @ LUMA)[..., None] * np.array([1.0, 0.28, 0.08], np.float32)
    return screen(lin, tint * 1.6 * amount)


def flare(lin, sun, k, amount):
    h, w = lin.shape[:2]
    sx, sy = sun[0] * w, sun[1] * h
    if not (-0.15 * w <= sx <= 1.15 * w and -0.15 * h <= sy <= 1.15 * h):
        return lin
    # how much of the light is really visible: something in front of it kills the flare
    r = int(14 * k) + 2
    patch = lin[max(0, int(sy) - r):max(0, int(sy) + r), max(0, int(sx) - r):max(0, int(sx) + r)]
    seen = float(np.clip(((patch @ LUMA).mean() - 0.25) / 0.45, 0, 1)) if patch.size else 0.6
    if seen <= 0:
        return lin
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    out = np.zeros_like(lin)
    d = np.hypot(xx - sx, yy - sy)
    glow = np.exp(-(d / (0.22 * w)) ** 2) * 0.30 + np.exp(-(d / (0.035 * w)) ** 2) * 0.7
    out += glow[..., None] * np.array([1.0, 0.72, 0.42], np.float32)
    streak = np.exp(-((yy - sy) / (2.2 * k + 0.6)) ** 2) * np.exp(-((xx - sx) / (0.45 * w)) ** 2)
    out += streak[..., None] * np.array([0.55, 0.62, 1.0], np.float32) * 0.28
    cx, cy = w / 2, h / 2
    for t, rad, col in ((0.55, 0.035, (0.9, 0.5, 0.2)), (1.25, 0.075, (0.25, 0.6, 0.55)),
                        (1.55, 0.028, (0.55, 0.35, 0.9)), (1.95, 0.12, (0.35, 0.45, 0.2))):
        gx, gy = sx + (cx - sx) * t, sy + (cy - sy) * t
        g = np.clip((rad * w - np.hypot(xx - gx, yy - gy)) / (rad * w * 0.3), 0, 1)
        out += g[..., None] * np.array(col, np.float32) * 0.07
    return screen(lin, out * seen * amount)


def grade(srgb, amount):
    """Gentle S-curve, warm highlights, cool shadows, a little colour, soft vignette."""
    x = np.clip(srgb, 0, 1)
    x = x + (x * x * (3 - 2 * x) - x) * 0.28 * amount
    lum = (x @ LUMA)[..., None]
    warm = np.array([0.035, 0.010, -0.040], np.float32)
    cool = np.array([-0.020, 0.000, 0.030], np.float32)
    x = x + (warm * lum ** 2 + cool * (1 - lum) ** 2) * amount
    x = lum + (x - lum) * (1 + 0.08 * amount)
    x = 0.012 * amount + x * (1 - 0.012 * amount)
    h, w = x.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2)) / np.sqrt(2)
    return x * (1 - 0.30 * amount * np.clip(r - 0.35, 0, 1)[..., None] ** 1.6)


def grain(srgb, k, seed, amount):
    rng = np.random.default_rng(seed)
    h, w = srgb.shape[:2]
    size = max(1.0, 1.25 * k)
    sh, sw = int(h / size) + 2, int(w / size) + 2
    n = rng.standard_normal((sh, sw)).astype(np.float32)
    yy, xx = np.meshgrid(np.arange(h) / size, np.arange(w) / size, indexing='ij')
    n = map_coordinates(n, [yy, xx], order=1)
    lum = np.clip(srgb @ LUMA, 0, 1)
    weight = 0.35 + 0.65 * (4 * lum * (1 - lum))  # strongest in the mid tones
    return srgb + (n * weight * 0.022 * amount)[..., None]


def finish(src, dst, sun=None, strength=1.0, skip=(), seed=0):
    img = np.asarray(Image.open(src).convert('RGB'), np.float32) / 255.0
    k = img.shape[1] / 1080.0
    lin = to_linear(img)
    if 'bloom' not in skip:
        lin = bloom(lin, k, 0.55 * strength)
    if 'halation' not in skip:
        lin = halation(lin, k, 0.6 * strength)
    if sun and 'flare' not in skip:
        lin = flare(lin, sun, k, 0.85 * strength)
    out = to_srgb(lin)
    if 'grade' not in skip:
        out = grade(out, strength)
    if 'grain' not in skip:
        out = grain(out, k, seed, strength)
    Image.fromarray((np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8)).save(dst)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('src')
    ap.add_argument('dst')
    ap.add_argument('--sun')
    ap.add_argument('--strength', type=float, default=1.0)
    ap.add_argument('--skip', default='')
    a = ap.parse_args()
    src, dst = Path(a.src), Path(a.dst)
    track, fixed = {}, None
    if a.sun:
        if a.sun.endswith('.json'):
            track = json.loads(Path(a.sun).read_text())
        else:
            fixed = tuple(float(v) for v in a.sun.split(','))
    skip = set(filter(None, a.skip.split(',')))
    if src.is_dir():
        dst.mkdir(parents=True, exist_ok=True)
        files = sorted(p for p in src.iterdir() if p.suffix.lower() in ('.png', '.jpg', '.jpeg'))
        pairs = [(p, dst / (p.stem + '.png')) for p in files]
    else:
        dst.parent.mkdir(parents=True, exist_ok=True)
        pairs = [(src, dst)]
    for i, (s, d) in enumerate(pairs):
        key = ''.join(re.findall(r'\d+', s.stem)[-1:])
        finish(s, d, sun=track.get(key, fixed), strength=a.strength, skip=skip, seed=i + 1)
    print(f'finished {len(pairs)} frame(s) -> {dst}')


if __name__ == '__main__':
    main()
