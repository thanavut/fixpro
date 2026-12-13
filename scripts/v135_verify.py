#!/usr/bin/env python3
"""v135 ตรวจยืนยันระดับ occurrence (นับครั้งจริง ไม่ใช่ per-line) + จัดหมวดทุกจุดส้มที่เหลือตามหน้าที่"""
import re, pathlib

P = pathlib.Path('/home/z/my-project/fixpro')
idx = (P / 'index.html').read_text(encoding='utf-8')
lines = idx.splitlines()

def occ(text, pat):
    return text.count(pat)

print('=== จำนวนครั้งจริงของค่าใหม่ (เขียวฟังก์ชัน) ===')
for pat in ['#2E7D32', '#43A047', '#E8F5E9', '#06C755', '#04AC4A', '#00b900', '#217346',
            '#10b981', '#059669', 'rgba(46,125,50', 'rgba(6,199,85', 'rgba(0,185,0',
            'rgba(16,185,129', 'rgba(25,118,210']:
    print(f'  {pat}: {occ(idx, pat)}')

print('\n=== ทุกบรรทัดที่ยังมีส้มแบรนด์ (พร้อมจำนวนครั้งในบรรทัด) ===')
ORANGE = ['#E64A19', '#e64a19', '#FF7043', '#BF360C', '#FF8A65', 'rgba(230,74,25', 'rgba(255,112,67', 'rgba(191,54,12']
rows = []
for i, ln in enumerate(lines, 1):
    for pat in ORANGE:
        c = occ(ln, pat)
        if c:
            rows.append((i, pat, c))
tot = 0
for i, pat, c in rows:
    tot += c
    t = lines[i-1].strip()
    if len(t) > 130:
        t = t[:130] + '…'
    print(f'  L{i} x{c} [{pat}] {t}')
print(f'  รวม {tot} จุดส้มที่เหลือ (บรรทัด {len(rows)} บรรทัด)')

# จัดหมวด: บรรทัดที่อนุญาตให้เป็นส้มได้ (แบรนด์-การกด/โต้ตอบ/ใบเสร็จ/token)
KEEP = {
    10: 'meta theme-color (แบรนด์)',
    63: 'comment :root อธิบายระบบ v135 (มีเลขส้มในข้อความ)',
    64: 'token --primary (ส้มแบรนด์)',
    65: 'token --primary-l',
    66: 'token --primary-d',
    68: 'token --accent',
    69: 'token --accent-l',
    102: 'token dark --primary-bg',
    132: 'focus ring ช่องกรอก (การโต้ตอบ)',
    150: 'btn-primary:active เงา (ปุ่มหลัก)',
    371: 'map-btn-go เงา (ปุ่มนำทาง)',
    440: 'search focus (โต้ตอบ)',
    543: 'FAB เงา (ปุ่มหลัก)',
    810: 'rowFlash ไฮไลต์แถว (โต้ตอบ)',
    918: 'btn-primary:hover เงา',
    928: 'map-btn:hover เงา',
    942: 'focus ring มือถือ',
    1028: 'brand icon header เงา',
    1042: 'btn-primary เงา',
    1048: 'FAB pulse (2 ค่าในบรรทัด)',
    1049: 'FAB pulse (2 ค่าในบรรทัด)',
    1053: 'mobile nav active',
    1116: 'การ์ดสถิติ .orange = ส้มของหน้าที่ส้ม (งานค้าง)',
    1122: 'type-card selected ring',
    1123: 'search focus glow (2 ค่า)',
    1127: '::selection',
    1149: 'aurora light ส้มเบา (0.07)',
    1161: 'aurora dark ส้มเบา (0.10)',
    1286: None,  # ต้องไม่เหลือ (เปลี่ยนเป็นเขียวแล้ว)
    157: None, 600: None, 609: None, 919: None, 1115: None, 4849: None, 4858: None,
    4575: 'BRAND ใบเสร็จภาพ PNG (#e64a19 — เอกสารแบรนด์)',
    1510: None, 1508: None, 156: None, 598: None, 606: None, 4879: None,
}
bad = []
for i, pat, c in rows:
    if KEEP.get(i) is None:
        bad.append((i, pat, c, lines[i-1].strip()[:120]))
print()
if bad:
    print('!!! บรรทัดต้องสงสัย (มีส้มในตำแหน่งที่ควรเปลี่ยนแล้ว):')
    for i, pat, c, t in bad:
        print(f'  L{i} [{pat}] {t}')
else:
    print('ผ่าน: จุดส้มที่เหลือทุกจุดอยู่ในหมวด "แบรนด์-การกด/โต้ตอบ/token/การ์ดส้ม/ใบเสร็จ" ตามแผน')

# ยืนยันว่าเขียวฟังก์ชันเข้าที่ถูกบรรทัด
print('\n=== บรรทัดเขียวสำคัญ (spot check) ===')
for i in [78, 237, 227, 671, 842, 847, 1115, 156, 598, 606, 1508, 1510, 4849, 4858, 4879, 1286]:
    print(f'  L{i}: {lines[i-1].strip()[:120]}')
