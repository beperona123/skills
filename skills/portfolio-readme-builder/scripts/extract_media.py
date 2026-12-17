#!/usr/bin/env python3
"""Pull README screenshots and a GIF out of a gameplay video (needs ffmpeg + Pillow).

Two steps, always in this order:

1) Look first. Build timestamped contact sheets, view them, choose moments:
       python extract_media.py sheet --video trailer.mp4 --out sheets/ [--step 2] [--start 0] [--end 70]
   Add --crop-top N if the video carries an overlay (player name, session id, watermark) in the top rows.

2) Extract what you chose:
       python extract_media.py extract --video trailer.mp4 --out docs/media \
           --still 01-garage.jpg@36.5 --still 02-beach.jpg@52.5 \
           --gif gameplay.gif@63.3+5 --crop-top 16 --gif-width 560 --fps 10 --colors 128

--video may be a local file or an HLS/MP4 URL (ffmpeg reads both). Stills are cropped, saved as progressive JPEG and
re-compressed until they fit --still-kb. The GIF uses a two-pass palette and is checked against --gif-kb.
Never pick two moments from the same shot for different slots, and never publish frames with titles, logos
burned into the video, debug text or personal data: check every chosen frame by eye.
"""
import argparse
import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw


def ff(cmd):
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y'] + cmd, check=True)


def probe(video):
    out = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                          'stream=width,height:format=duration', '-of', 'csv=p=0', video],
                         capture_output=True, text=True, check=True).stdout.split()
    w, h = out[0].split(',')[:2]
    return int(w), int(h), float(out[-1].split(',')[-1])


def crop_filter(w, h, top):
    return f'crop={w}:{h - top}:0:{top}' if top else 'null'


def cmd_sheet(a):
    w, h, dur = probe(a.video)
    end = min(a.end or dur, dur)
    os.makedirs(a.out, exist_ok=True)
    times, t = [], a.start
    while t < end:
        times.append(t)
        t += a.step
    cols, rows, tw = 3, 4, 480
    th = round(tw * (h - a.crop_top) / w)
    per = cols * rows
    for s in range(0, len(times), per):
        sheet = Image.new('RGB', (tw * cols, th * rows))
        d = ImageDraw.Draw(sheet)
        for i, tt in enumerate(times[s:s + per]):
            with tempfile.TemporaryDirectory() as tmp:
                png = os.path.join(tmp, 'f.png')
                ff(['-ss', str(tt), '-i', a.video, '-frames:v', '1', '-vf', f'{crop_filter(w, h, a.crop_top)},scale={tw}:-1', png])
                im = Image.open(png).convert('RGB')
            x, y = (i % cols) * tw, (i // cols) * th
            sheet.paste(im, (x, y))
            d.rectangle((x + 4, y + 4, x + 92, y + 22), fill=(0, 0, 0))
            d.text((x + 8, y + 8), f'{tt:6.1f}s', fill=(255, 255, 255))
        path = os.path.join(a.out, f'sheet_{s // per + 1}.jpg')
        sheet.save(path, quality=85)
        print(path)


def save_still(video, name, t, out_dir, top, kb, w, h):
    with tempfile.TemporaryDirectory() as tmp:
        png = os.path.join(tmp, 'f.png')
        ff(['-ss', str(t), '-i', video, '-frames:v', '1', '-vf', crop_filter(w, h, top), png])
        im = Image.open(png).convert('RGB')
    out = os.path.join(out_dir, name)
    for q in (88, 84, 80, 76, 72, 68, 64):
        im.save(out, quality=q, optimize=True, progressive=True)
        if os.path.getsize(out) <= kb * 1024:
            break
    print(f'{name}: {im.size}, q={q}, {os.path.getsize(out) // 1024} KB @ {t}s')


def save_gif(video, spec, out_dir, a, w, h):
    name, rng = spec.split('@')
    start, dur = (float(x) for x in rng.split('+'))
    out = os.path.join(out_dir, name)
    chain = f'{crop_filter(w, h, a.crop_top)},fps={a.fps},scale={a.gif_width}:-1:flags=lanczos'
    graph = (f'{chain},split[a][b];[a]palettegen=max_colors={a.colors}:stats_mode=diff[p];'
             f'[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle')
    ff(['-ss', str(start), '-t', str(dur), '-i', video, '-filter_complex', graph, '-loop', '0', out])
    kb = os.path.getsize(out) // 1024
    print(f'{name}: {kb} KB, {dur}s @ {start}s, {a.fps} fps' + ('  OVER BUDGET: lower --gif-width/--fps/--colors or shorten' if kb > a.gif_kb else ''))


def cmd_extract(a):
    w, h, _ = probe(a.video)
    os.makedirs(a.out, exist_ok=True)
    for s in a.still:
        name, t = s.split('@')
        save_still(a.video, name, float(t), a.out, a.crop_top, a.still_kb, w, h)
    for g in a.gif:
        save_gif(a.video, g, a.out, a, w, h)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('sheet')
    s.add_argument('--video', required=True)
    s.add_argument('--out', required=True)
    s.add_argument('--step', type=float, default=2.0)
    s.add_argument('--start', type=float, default=0.0)
    s.add_argument('--end', type=float, default=0.0)
    s.add_argument('--crop-top', type=int, default=0)
    s.set_defaults(fn=cmd_sheet)
    e = sub.add_parser('extract')
    e.add_argument('--video', required=True)
    e.add_argument('--out', required=True)
    e.add_argument('--still', action='append', default=[], help='file.jpg@seconds')
    e.add_argument('--gif', action='append', default=[], help='file.gif@start+duration')
    e.add_argument('--crop-top', type=int, default=0, help='rows to cut from the top (overlay/watermark)')
    e.add_argument('--still-kb', type=int, default=250)
    e.add_argument('--gif-kb', type=int, default=2560)
    e.add_argument('--gif-width', type=int, default=560)
    e.add_argument('--fps', type=int, default=10)
    e.add_argument('--colors', type=int, default=128)
    e.set_defaults(fn=cmd_extract)
    args = ap.parse_args()
    try:
        args.fn(args)
    except FileNotFoundError as exc:
        sys.exit(f'missing tool: {exc}. Install ffmpeg (and ffprobe) and make sure it is on PATH.')
