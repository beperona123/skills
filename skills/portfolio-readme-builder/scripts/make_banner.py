#!/usr/bin/env python3
"""Compose the 1200x340 README banner from key art + a transparent logo, and derive the badge palette.

    python make_banner.py --art keyart.jpg --logo logo.png --out docs/media/banner.jpg \
        --crop-top 150 --focus-y 400 --logo-side right --logo-width 340 --palette-out docs/media/_build/palette.json

The art is scaled to the banner width and a 1200x340 strip starting at --crop-top (art pixels) is kept.
The logo goes on the right (or left/center), vertically centered on --focus-y (art pixels; e.g. the eyes of a
character) unless --logo-y (banner pixels) is given. A soft halo and drop shadow keep it readable.

If the art already has a logo baked in that would show up in the strip, paint it out with
--erase x0,y0,x1,y1 (art pixels): the box is filled row by row with the color of the clean columns just right of it.
Prefer a --crop-top that avoids the baked-in logo when the framing allows it.

Palette (written to --palette-out and printed): background (never pure black), accent_1 (the most saturated bright color,
taken from the logo when given, otherwise from the art) and accent_2 (a bright low-saturation neutral, e.g. skin, bone, ice).
Override with --accent-1/--accent-2 when you know the brand colors. Needs only Pillow.
"""
import argparse
import colorsys
import io
import json
import os
import urllib.request

from PIL import Image, ImageDraw, ImageFilter

W, H = 1200, 340


def load(spec):
    if spec.startswith(('http://', 'https://')):
        with urllib.request.urlopen(spec, timeout=30) as r:
            return Image.open(io.BytesIO(r.read()))
    return Image.open(spec)


def erase(img, box):
    x0, y0, x1, y1 = box
    px, fill = img.load(), Image.new('RGB', img.size)
    fp = fill.load()
    sx = min(x1, img.width - 24)
    for y in range(y0, y1):
        samples = [px[x, y] for x in range(sx, sx + 24)]
        c = tuple(sum(s[i] for s in samples) // len(samples) for i in range(3))
        for x in range(x0, x1):
            fp[x, y] = c
    mask = Image.new('L', img.size, 0)
    ImageDraw.Draw(mask).rectangle((x0 + 2, y0 + 2, x1 - 12, y1 - 6), fill=255)
    return Image.composite(fill, img, mask.filter(ImageFilter.GaussianBlur(4)))


def median(px):
    return tuple(sorted(c)[len(c) // 2] for c in zip(*px))


def palette(art, banner, a, logo_img=None):
    hexs = lambda c: '#%02x%02x%02x' % tuple(int(v) for v in c)
    small = art.convert('RGB').resize((200, round(200 * art.height / art.width)))
    pix = list(small.getdata())
    hsv = [(colorsys.rgb_to_hsv(*(v / 255 for v in p)), p) for p in pix]
    vivid = [p for (h, s, v), p in hsv if s > 0.6 and v > 0.6]
    neutral = [p for (h, s, v), p in hsv if s < 0.2 and v > 0.65]
    dark = sorted(banner.convert('RGB').resize((120, 34)).getdata(), key=sum)
    dark = median(dark[: len(dark) // 3])
    dark = tuple(max(d, m) for d, m in zip(dark, (11, 8, 10)))
    brand = []   # the logo is the brand color: prefer its opaque, saturated pixels over the art
    if logo_img is not None:
        lg = logo_img.convert('RGBA').resize((200, max(1, round(200 * logo_img.height / logo_img.width))))
        brand = [p[:3] for p in lg.getdata() if p[3] > 200 and colorsys.rgb_to_hsv(*(v / 255 for v in p[:3]))[1] > 0.5]
    out = {
        'background': hexs(dark),
        'accent_1': a.accent_1 or (hexs(median(brand)) if brand else hexs(median(vivid)) if vivid else '#d6ae90'),
        'accent_2': a.accent_2 or (hexs(median(neutral)) if neutral else '#c6bbbf'),
    }
    if a.palette_out:
        os.makedirs(os.path.dirname(os.path.abspath(a.palette_out)), exist_ok=True)
        json.dump(out, open(a.palette_out, 'w'), indent=2)
    print('palette', out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--art', required=True, help='path or URL of the key art')
    ap.add_argument('--logo', help='transparent PNG logo (omit when the art already has the title you want)')
    ap.add_argument('--out', required=True)
    ap.add_argument('--crop-top', type=int, default=0, help='top of the strip, in art pixels')
    ap.add_argument('--focus-y', type=int, help='art pixel row the logo should align with')
    ap.add_argument('--logo-side', choices=['left', 'right', 'center'], default='right')
    ap.add_argument('--logo-width', type=int, default=340)
    ap.add_argument('--logo-y', type=int, help='logo center in banner pixels (overrides --focus-y)')
    ap.add_argument('--margin', type=int, default=28)
    ap.add_argument('--erase', help='x0,y0,x1,y1 box in art pixels to paint out')
    ap.add_argument('--quality', type=int, default=88)
    ap.add_argument('--accent-1')
    ap.add_argument('--accent-2')
    ap.add_argument('--palette-out')
    a = ap.parse_args()

    art = load(a.art).convert('RGB')
    if a.erase:
        art = erase(art, tuple(int(v) for v in a.erase.split(',')))
    scale = W / art.width
    scaled = art.resize((W, round(art.height * scale)), Image.LANCZOS)
    top = round(a.crop_top * scale)
    if top + H > scaled.height:
        raise SystemExit(f'--crop-top too low: strip would end at {top + H}px but the scaled art is {scaled.height}px tall')
    banner = scaled.crop((0, top, W, top + H)).convert('RGBA')

    logo_src = Image.open(a.logo).convert('RGBA') if a.logo else None
    if a.logo:
        logo = logo_src
        lw = a.logo_width
        logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
        if a.logo_y is not None:
            cy = a.logo_y
        elif a.focus_y is not None:
            cy = round((a.focus_y - a.crop_top) * scale)
        else:
            cy = H // 2
        lx = {'right': W - lw - a.margin, 'left': a.margin, 'center': (W - lw) // 2}[a.logo_side]
        ly = cy - logo.height // 2
        halo = Image.new('RGBA', banner.size, (0, 0, 0, 0))
        ImageDraw.Draw(halo).ellipse((lx - 50, ly - 30, lx + lw + 50, ly + logo.height + 30), fill=(0, 0, 0, 150))
        banner.alpha_composite(halo.filter(ImageFilter.GaussianBlur(30)))
        shadow = Image.new('RGBA', banner.size, (0, 0, 0, 0))
        shadow.paste((0, 0, 0, 255), (lx + 3, ly + 4), logo.getchannel('A'))
        banner.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(5)))
        banner.alpha_composite(logo, (lx, ly))
        print(f'logo {lw}px at ({lx},{ly})')

    out = banner.convert('RGB')
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    out.save(a.out, quality=a.quality, optimize=True, progressive=True)
    print(f'{a.out}: {out.size}, {os.path.getsize(a.out) // 1024} KB')
    palette(art, out, a, logo_src)


if __name__ == '__main__':
    main()
