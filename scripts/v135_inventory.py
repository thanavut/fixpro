#!/usr/bin/env python3
"""v135 ก่อนออกแบบ: สำรวจสีส้มแบรนด์ (จาก v134) ทุกจุดใน index.html พร้อมเลขบรรทัด+บริบท
เพื่อจัดกลุ่มตามหน้าที่: คงส้มแบรนด์ / เปลี่ยนเป็นสีตามฟังก์ชัน (เสร็จ/รายได้=เขียว, LINE, Excel, รอ=เหลือง ฯลฯ)"""
import re, pathlib

p = pathlib.Path('/home/z/my-project/fixpro/index.html')
lines = p.read_text(encoding='utf-8').splitlines()

PATTERNS = [
    '#E64A19', '#e64a19', '#FF7043', '#BF360C', '#FF8A65', '#FBE9E7', '#2E1B12',
    'rgba(230,74,25', 'rgba(255,112,67', 'rgba(191,54,12',
]

hits = {}
for i, ln in enumerate(lines, 1):
    for pat in PATTERNS:
        if pat in ln:
            hits.setdefault(pat, []).append(i)

total = 0
for pat in PATTERNS:
    rows = hits.get(pat, [])
    total += len(rows)
    print(f'== {pat} : {len(rows)} จุด ==')
    for n in rows:
        txt = lines[n-1].strip()
        if len(txt) > 150:
            txt = txt[:150] + '…'
        print(f'  L{n}: {txt}')
    print()

print(f'รวมทั้งหมด {total} จุด')
