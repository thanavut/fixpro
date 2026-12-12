# -*- coding: utf-8 -*-
# v131: ไอคอนแอปใหม่ — ไม่มีคำว่า "Fix" (คำสั่งเจ้าของร้าน) — ประแจขาวจับน็อตหกเหลี่ยมส้ม (#FF7043)
# บนพื้นเขียวไล่เฉดเดิมของแบรนด์ (#4CAF50→#2E7D32) — สร้างครบ 5 ไฟล์ PNG ด้วย cairosvg
import os, math
import cairosvg
from PIL import Image

REPO = "/home/z/my-project/fixpro"
ICON_DIR = os.path.join(REPO, "icons")

TOP = "#4CAF50"; BOT = "#2E7D32"; NUT = "#FF7043"

def hexagon(cx, cy, R):
    # น็อตหกเหลี่ยมแบบ flat-top (ขอบตรงด้านบน เทียบแนวช่องปากประแจ)
    pts = []
    for k in range(6):
        a = math.radians(60 * k)
        pts.append((cx + R * math.cos(a), cy + R * math.sin(a)))
    return "M " + " L ".join("%.2f %.2f" % p for p in pts) + " Z"

def circle_path(cx, cy, r):
    return f"M %.2f %.2f A %.2f %.2f 0 1 0 %.2f %.2f A %.2f %.2f 0 1 0 %.2f %.2f Z" % (
        cx + r, cy, r, r, cx - r, cy, r, r, cx + r, cy)

# เรขาคณิตประแจ: หัววง R=100 + รู r=55 + ปากช่องกว้าง 72 ตัดผ่านบนลงถึงรู + ด้ามกว้าง 84 ปลายมน
# path เดียวเจออมีทรีจริง (โค้งเป๊ะด้วยมุมตัดจริง) — ไม่ใช้ mask/evenodd กับทรงซ้อน
JAW = 36.0                    # ครึ่งความกว้างปากประแจ
TIP_Y = -math.sqrt(100**2 - JAW**2)     # จุดปลายคางปากบนวงนอก = -93.29
HOLE_Y = -math.sqrt(55**2 - JAW**2)     # ผนังปากตัดรู = -41.58
HJ_Y = math.sqrt(100**2 - 42**2)        # จุดด้ามตัดวงนอก = 90.75

def wrench_path():
    return (
        f"M -{JAW:.2f} {TIP_Y:.2f} "                       # ปลายคางซ้าย
        f"L -{JAW:.2f} {HOLE_Y:.2f} "                      # ผนังปากซ้ายลงถึงรู
        f"A 55 55 0 1 0 {JAW:.2f} {HOLE_Y:.2f} "           # โค้งรูผ่านก้นรู (ซ้าย→ล่าง→ขวา)
        f"L {JAW:.2f} {TIP_Y:.2f} "                        # ผนังปากขวาขึ้นปลายคาง
        f"A 100 100 0 0 1 42 {HJ_Y:.2f} "                  # วงนอกฝั่งขวาลงถึงจุดด้าม
        f"L 42 208 A 42 42 0 0 1 -42 208 "                 # ด้ามลง + ปลายมนโค้งก้น
        f"L -42 {HJ_Y:.2f} "                               # ด้ามขึ้นฝั่งซ้าย
        f"A 100 100 0 0 1 -{JAW:.2f} {TIP_Y:.2f} Z"        # วงนอกฝั่งซ้ายกลับปลายคาง
    )

def wrench_group(scale=1.0):
    # ประแจแกนตั้ง หัวบน (ศูนย์หัว = 0,0) → หมุน 45° หัวไปบนขวา; เลื่อนชดเชยให้จดุกลางเพราะด้ามยาวเกินหัว
    # จุดกึ่งกลางแกน (0,75) หลัง scale+rotate 45° = (-53s, 53s)
    # NB: ไม่ใส่ translate(256,256) ที่นี่ — svg_any/svg_full ครอบให้แล้ว (รอบก่อนย้ายศูนย์ซ้ำ = ประแจหลุดจอ)
    s = scale
    ox, oy = 53 * s, -53 * s
    return f'''
  <g transform="translate({ox:.2f},{oy:.2f}) rotate(45) scale({s})">
    <path d="{wrench_path()}" fill="#FFFFFF"/>
    <path d="{hexagon(0, 0, 44)} {circle_path(0, 0, 15)}" fill="{NUT}" fill-rule="evenodd"/>
  </g>'''

def svg_any(size=512, radius_ratio=0.226, scale=0.75):
    r = round(size * radius_ratio)
    # สัดส่วนเวที: วาดในกล่อง 512 แล้วทั้งกลุ่มขยาย size/512
    k = size / 512.0
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{TOP}"/><stop offset="1" stop-color="{BOT}"/>
    </linearGradient>
  </defs>
  <g transform="scale({k})">
    <rect x="0" y="0" width="512" height="512" rx="{round(512 * radius_ratio)}" fill="url(#bg)"/>
    <g transform="translate(256,256)">{wrench_group(scale)}</g>
  </g>
</svg>'''

def svg_full(size=512, scale=0.60):
    # full-bleed (maskable / apple-touch) — พื้นเต็มขอบ ไม่มีมุมโปร่ง คอนเทนต์ย่อให้อยู่โซนปลอดภัย
    k = size / 512.0
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{TOP}"/><stop offset="1" stop-color="{BOT}"/>
    </linearGradient>
  </defs>
  <g transform="scale({k})">
    <rect x="0" y="0" width="512" height="512" fill="url(#bg)"/>
    <g transform="translate(256,256)">{wrench_group(scale)}</g>
  </g>
</svg>'''

jobs = [
    ("icon-512.png",          512, svg_any(512, scale=0.75)),
    ("icon-192.png",          192, svg_any(192, scale=0.75)),
    ("icon-180.png",          180, svg_full(180, scale=0.62)),   # apple-touch: เต็มขอบ iOS มุมเอง
    ("icon-maskable-512.png", 512, svg_full(512, scale=0.62)),   # safe zone 80%
    ("icon-maskable-192.png", 192, svg_full(192, scale=0.62)),
]

os.makedirs(ICON_DIR, exist_ok=True)
for name, size, svg in jobs:
    out = os.path.join(ICON_DIR, name)
    cairosvg.svg2png(bytestring=svg.encode("utf-8"), write_to=out, output_width=size, output_height=size)
    im = Image.open(out)
    print(f"{name}: {im.size} mode={im.mode} bytes={os.path.getsize(out)}")

# ตรวจมุมโปร่งของ icon-512 (ต้องโปร่งจริง) + มุม maskable ต้องทึบ
im = Image.open(os.path.join(ICON_DIR, "icon-512.png")).convert("RGBA")
print("icon-512 corner alpha:", im.getpixel((2, 2))[3], "(0=โปร่งถูกต้อง)")
mk = Image.open(os.path.join(ICON_DIR, "icon-maskable-512.png")).convert("RGBA")
print("maskable-512 corner alpha:", mk.getpixel((2, 2))[3], "(255=ทึบถูกต้อง)")
print("DONE v131 icons")
