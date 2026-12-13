#!/usr/bin/env python3
"""v134 pre-scan: หาสีทุกเฉดเขียวใน index.html (hex/rgb/rgba/named) ด้วย hue band 90-170°
รวมถึงไฟล์ manifest.webmanifest + sw.js — รายงาน line:col + สี + บริบทสั้น"""
import re, colorsys, sys, pathlib

D = pathlib.Path('/home/z/my-project/scripts/v134')
FILES = ['index.html', 'manifest.webmanifest', 'sw.js']

HEX = re.compile(r'#([0-9a-fA-F]{6}|[0-9a-fA-F]{8}|[0-9a-fA-F]{3}|[0-9a-fA-F]{4})\b')
RGB = re.compile(r'rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*([\d.]+))?\s*\)')
NAMED_GREENS = {'green', 'lime', 'olive', 'forestgreen', 'seagreen', 'mediumseagreen',
                'limegreen', 'darkgreen', 'lightgreen', 'palegreen', 'springgreen',
                'mediumspringgreen', 'lawngreen', 'greenyellow', 'teal', 'darkturquoise',
                'emerald', 'mintcream', 'honeydew', 'darkolivegreen'}

def hex2rgb(h):
    h = h.lstrip('#')
    if len(h) in (3, 4):
        h = ''.join(c * 2 for c in h[:len(h) - (1 if len(h) == 4 else 0)]) or h
        if len(h) == 3:
            h = ''.join(c * 2 for c in h)
    if len(h) == 4:
        h = h[:3] * 2 if len(h) == 4 and h[3] in 'fF' else h[:3] + ''.join(c * 2 for c in h[3:])[:2]
        h = h[:6]
    if len(h) >= 6:
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    return None

def classify(r, g, b):
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    hue = h * 360
    band = None
    if 85 <= hue <= 175 and s > 0.10:      # เขียว/เขียวอมฟ้า
        band = 'GREEN'
    elif 60 <= hue < 85 and s > 0.10:      # เหลืองอมเขียว (yellowgreen)
        band = 'YELLOWGREEN'
    return hue, l, s, band

for fn in FILES:
    p = D / fn
    if not p.exists():
        continue
    text = p.read_text(encoding='utf-8', errors='replace')
    lines = text.split('\n')
    hits = []
    for ln_no, line in enumerate(lines, 1):
        low = line.lower()
        for m in HEX.finditer(line):
            rgb = hex2rgb(m.group(1))
            if rgb:
                hue, l, s, band = classify(*rgb)
                if band:
                    hits.append((ln_no, m.start(), m.group(0), band, round(hue)))
        for m in RGB.finditer(line):
            r, g, b = int(m.group(1)), int(m.group(2)), int(m.group(3))
            hue, l, s, band = classify(r, g, b)
            if band:
                hits.append((ln_no, m.start(), m.group(0), band, round(hue)))
        for name in NAMED_GREENS:
            if re.search(r'\b' + name + r'\b', low):
                hits.append((ln_no, low.find(name), name, 'NAMED', ''))
    print(f'===== {fn}: {len(hits)} green-band hits =====')
    seen = set()
    for ln_no, col, tok, band, hue in hits:
        key = (ln_no, tok)
        if key in seen:
            continue
        seen.add(key)
        snippet = lines[ln_no - 1].strip()
        if len(snippet) > 130:
            # โชว์ช่วงรอบตำแหน่ง col
            a = max(0, col - 45); b_ = min(len(snippet), col + len(tok) + 45)
            snippet = ('...' if a else '') + snippet[a:b_] + ('...' if b_ < len(snippet) else '')
        print(f'  L{ln_no}:{col} [{band} h={hue}] {tok}  | {snippet}')
print('DONE')
