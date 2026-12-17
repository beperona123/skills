#!/usr/bin/env python3
"""Check a portfolio README (or a pair, e.g. README.md + README.en.md) before it ships. Standard library + optional Pillow.

    python verify_readme.py README.md README.en.md [--online] [--banner-size 1200x340] [--media-dir docs/media]

Errors (exit 1): missing local file/image, broken #anchor, personal path (C:\\Users\\..., /Users/x, /home/x),
mojibake ("??" / U+FFFD / "?" glued inside a word), banner with the wrong size, language links that do not point to each other,
unfilled {{placeholders}}, leftover template GUIDE comments.
Warnings: images over 300 KB (GIF over 2.5 MB), media folder over 5 MB, TODO markers, no demo media, headings missing
compared with the standard skeleton, http links that do not answer 200 (with --online; some sites block scripts: check by hand).
It cannot judge whether a claim is true: that part is on you (see SKILL.md, "Fact check").
"""
import argparse
import os
import re
import sys
import urllib.parse
import urllib.request

PERSONAL = re.compile(r'[A-Za-z]:\\Users\\|/Users/[A-Za-z0-9._-]+/|/home/[A-Za-z0-9._-]+/|\\\\Users\\\\')
MOJIBAKE = re.compile(r'\?\?|\ufffd|[A-Za-zÀ-ÿ]\?[A-Za-zÀ-ÿ]|Ã[£§©³¡ª]')
LINK = re.compile(r'!?\[[^\]]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)')
SKELETON = ['about', 'gallery', 'systems', 'how to play', 'architecture', 'technical decisions', 'documentation']
SKELETON_PT = ['sobre', 'galeria', 'sistemas', 'como jogar', 'arquitetura', 'decisões técnicas', 'documenta']
HTML_IMG = re.compile(r'<img\s[^>]*?src="([^"]+)"', re.I)
CODE_ID = re.compile(r'`[^`]*(?:\.verse|\.py|_device|_manager|_Device|[A-Z][a-z]+[A-Z]\w*)[^`]*`|M\d{2}')


def slug(h):
    return re.sub(r'[^\w\- ]', '', h.strip().lower(), flags=re.U).replace(' ', '-')


def check(path, a, errors, warns):
    text = open(path, encoding='utf-8').read()
    body = re.sub(r'```.*?```', '', text, flags=re.S)
    base = os.path.dirname(os.path.abspath(path))
    heads = [m.group(2) for m in re.finditer(r'^(#{1,6})\s+(.*)$', body, flags=re.M)]
    anchors = {slug(h) for h in heads}
    images = []
    seen = set()
    for ref in LINK.findall(body) + HTML_IMG.findall(body):
        if ref in seen:
            continue
        seen.add(ref)
        if ref.startswith('#'):
            if ref[1:] not in anchors:
                errors.append(f'{path}: broken anchor {ref}')
        elif ref.startswith(('http://', 'https://')):
            if a.online:
                try:
                    req = urllib.request.Request(ref, headers={'User-Agent': 'Mozilla/5.0'})
                    code = urllib.request.urlopen(req, timeout=20).status
                except Exception as e:
                    code = getattr(e, 'code', type(e).__name__)
                if code != 200:
                    warns.append(f'{path}: {code} for {ref[:90]} (some sites block scripts: open it by hand)')
        elif not ref.startswith('mailto:'):
            p = urllib.parse.unquote(ref.split('#')[0])
            full = os.path.join(base, p)
            if not os.path.exists(full):
                errors.append(f'{path}: missing file {p}')
            elif re.search(r'\.(png|jpe?g|gif|webp|svg)$', p, re.I):
                images.append(full)
    for n, line in enumerate(text.split('\n'), 1):
        if PERSONAL.search(line):
            errors.append(f'{path}:{n}: personal path -> {line.strip()[:80]}')
        if MOJIBAKE.search(re.sub(r'https?://\S+|`[^`]*`', '', line)):
            errors.append(f'{path}:{n}: possible mojibake -> {line.strip()[:80]}')
        if '{{' in line and '}}' in line:
            errors.append(f'{path}:{n}: unfilled placeholder -> {line.strip()[:80]}')
        if '<!-- GUIDE' in line:
            errors.append(f'{path}:{n}: template guidance comment left in -> {line.strip()[:60]}')
        if 'TODO' in line:
            warns.append(f'{path}:{n}: TODO marker -> {line.strip()[:80]}')
    for img in images:
        kb = os.path.getsize(img) // 1024
        limit = 2560 if img.lower().endswith('.gif') else 300
        if kb > limit and not img.lower().endswith('.svg'):
            warns.append(f'{os.path.relpath(img, base)}: {kb} KB (budget {limit} KB)')
    first_img = next((i for i in images), None)
    if first_img and a.banner_size and first_img.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
        try:
            from PIL import Image
            got = 'x'.join(map(str, Image.open(first_img).size))
            if got != a.banner_size:
                errors.append(f'{path}: first image {os.path.relpath(first_img, base)} is {got}, banner should be {a.banner_size}')
        except ImportError:
            warns.append('Pillow missing: banner size not checked')
    if not any(i.lower().endswith(('.gif', '.png', '.jpg', '.jpeg', '.webp')) for i in images[1:]):
        warns.append(f'{path}: no demo media besides the banner')
    sect = None
    for n, line in enumerate(text.split('\n'), 1):
        m = re.match(r'^##\s+(.*)$', line)
        if m:
            h = m.group(1).lower()
            sect = 'plain' if re.search(r'sistemas|systems|decis|decisions', h) else None
            continue
        if sect == 'plain' and CODE_ID.search(line):
            warns.append(f'{path}:{n}: code name or quest ID in a plain-language section -> {line.strip()[:70]}')
    low = [h.lower() for h in heads]
    wanted = SKELETON_PT if any('sobre' in h or 'índice' in h or 'indice' in h for h in low) else SKELETON
    for w in wanted:
        if not any(w in h for h in low):
            warns.append(f'{path}: no heading containing "{w}" (standard skeleton)')
    return text


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('readmes', nargs='+')
    ap.add_argument('--online', action='store_true', help='also GET every http(s) link')
    ap.add_argument('--banner-size', default='1200x340', help='expected size of the first image; "" to skip')
    ap.add_argument('--media-dir', help='folder whose total size is checked (budget 5 MB)')
    a = ap.parse_args()
    errors, warns, texts = [], [], {}
    for p in a.readmes:
        texts[p] = check(p, a, errors, warns)
    if len(a.readmes) == 2:
        (p1, t1), (p2, t2) = texts.items()
        for src, dst, t in ((p1, p2, t1), (p2, p1, t2)):
            if os.path.basename(dst) not in t:
                errors.append(f'{src}: no link to the other language file {os.path.basename(dst)}')
    if a.media_dir and os.path.isdir(a.media_dir):
        total = sum(os.path.getsize(os.path.join(b, f)) for b, _, fs in os.walk(a.media_dir) for f in fs)
        if total > 5 * 1024 * 1024:
            warns.append(f'{a.media_dir}: {total // 1024} KB total (budget 5120 KB)')
    for w in warns:
        print('WARN ', w)
    for e in errors:
        print('ERROR', e)
    print(f'-- {len(errors)} error(s), {len(warns)} warning(s)')
    sys.exit(1 if errors else 0)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main()
