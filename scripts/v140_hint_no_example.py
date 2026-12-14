#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v140: ตัด "เช่น ..." ออกจากช่องแนะนำกรอก (placeholder) ทุกจุดในแอป
ที่มา: เจ้าของร้าน "ในช่องแนะนำกรอก ไม่ต้องมี เช่น..." — grep ครบ 5 ช่อง (ไม่มี placeholder แบบสร้างใน JS):
  cust-mapurl: "วางลิงก์ที่แชร์จาก Google Maps เช่น https://maps.app.goo.gl/..." → "วางลิงก์ที่แชร์จาก Google Maps"
  job-brand:   "ยี่ห้อ เช่น Panasonic" → "ยี่ห้อ"
  job-model:   "รุ่น เช่น DH-6NS1" → "รุ่น"
  job-symptom: "อาการเสียที่ลูกค้าแจ้ง เช่น แอร์ไม่เย็น" → "อาการเสียที่ลูกค้าแจ้ง"
  job-parts-name: "อะไหล่อะไร เช่น คอมเพรสเซอร์" → "อะไหล่อะไร"
(ช่อง รายละเอียด "รายละเอียด วิธีซ่อม อะไหล่..." ไม่มีคำว่า เช่น — ไม่แตะ) · id ทุกช่องคงเดิม
+ bump v139→v140 ครบ 4 จุด — ทุกการแทน assert จำนวนก่อนเขียน คลาด = ไม่เขียนไฟล์"""
import pathlib, sys, re

D = pathlib.Path('/home/z/my-project/fixpro')
idx_p = D / 'index.html'
sw_p = D / 'sw.js'
idx = idx_p.read_text(encoding='utf-8')
sw = sw_p.read_text(encoding='utf-8')
fail = []
total = 0

def rep(text, old, new, expect, label):
    global total
    n = text.count(old)
    if n != expect:
        fail.append(f'{label}: พบ {n} จุด คาด {expect}')
        return text
    total += n
    return text.replace(old, new)

# --- R1-R5: ตัด "เช่น ..." ออกจาก placeholder ทั้ง 5 ช่อง ---
idx = rep(idx, 'placeholder="วางลิงก์ที่แชร์จาก Google Maps เช่น https://maps.app.goo.gl/..."',
               'placeholder="วางลิงก์ที่แชร์จาก Google Maps"', 1, 'R1 cust-mapurl')
idx = rep(idx, 'placeholder="ยี่ห้อ เช่น Panasonic"', 'placeholder="ยี่ห้อ"', 1, 'R2 job-brand')
idx = rep(idx, 'placeholder="รุ่น เช่น DH-6NS1"', 'placeholder="รุ่น"', 1, 'R3 job-model')
idx = rep(idx, 'placeholder="อาการเสียที่ลูกค้าแจ้ง เช่น แอร์ไม่เย็น"', 'placeholder="อาการเสียที่ลูกค้าแจ้ง"', 1, 'R4 job-symptom')
idx = rep(idx, 'placeholder="อะไหล่อะไร เช่น คอมเพรสเซอร์"', 'placeholder="อะไหล่อะไร"', 1, 'R5 job-parts-name')

# --- R6: บันทึกที่มาในคอมเมนต์เดิมของแถวยี่ห้อ/รุ่น ---
idx = rep(idx, '<!-- v138: ลบแถวป้าย ยี่ห้อ/รุ่น ย้ายคำเข้า placeholder ตามคำสั่งเจ้าของร้าน (ฟอร์มสั้นลงไม่ต้องเลื่อนมาก) · id คงเดิม -->',
               '<!-- v138: ลบแถวป้าย ยี่ห้อ/รุ่น ย้ายคำเข้า placeholder ตามคำสั่งเจ้าของร้าน (ฟอร์มสั้นลงไม่ต้องเลื่อนมาก) · v140: ตัด "เช่น ..." ออกจาก placeholder ทุกช่องทั้งแอป (ยี่ห้อ/รุ่น/อาการเสีย/อะไหล่/ลิงก์แผนที่) ตามคำสั่งเจ้าของร้าน "ในช่องแนะนำกรอก ไม่ต้องมี เช่น..." · id คงเดิม -->',
1, 'R6 คอมเมนต์ที่มา')

# --- V: bump v139→v140 ---
idx = rep(idx, "var APP_VERSION = 'v139';", "var APP_VERSION = 'v140';", 1, 'V1 APP_VERSION')
idx = rep(idx, 'manifest.webmanifest?v=139', 'manifest.webmanifest?v=140', 1, 'V2 index manifest?v=')
sw = rep(sw, "var CACHE = 'fixpro-v139';", "var CACHE = 'fixpro-v140';", 1, 'V3 sw CACHE')
sw = rep(sw, './manifest.webmanifest?v=139', './manifest.webmanifest?v=140', 1, 'V4 sw manifest?v=')

if fail:
    print('!!! ASSERT FAILED — ไม่เขียนไฟล์:')
    for f in fail:
        print('  -', f)
    sys.exit(1)

idx_p.write_text(idx, encoding='utf-8')
sw_p.write_text(sw, encoding='utf-8')
print(f'เขียนไฟล์สำเร็จ (แทน {total} จุด)')

idx2 = idx_p.read_text(encoding='utf-8')
sw2 = sw_p.read_text(encoding='utf-8')
ok = True
checks = [("APP_VERSION = 'v140'", 1), ('manifest.webmanifest?v=140', 1),
          ('placeholder="ยี่ห้อ"', 1), ('placeholder="รุ่น"', 1),
          ('placeholder="อาการเสียที่ลูกค้าแจ้ง"', 1), ('placeholder="อะไหล่อะไร"', 1),
          ('placeholder="วางลิงก์ที่แชร์จาก Google Maps"', 1),
          ('v140: ตัด "เช่น ..." ออกจาก placeholder', 1),
          ("APP_VERSION = 'v139'", 0)]
leftover = re.findall(r'placeholder="[^"]*เช่น', idx2)
checks.append(('placeholder ที่ยังมีคำว่า เช่น (regex)', 0))
for k, v in checks:
    n = len(leftover) if 'regex' in k else idx2.count(k)
    m = 'OK ' if n == v else '!!!'
    if n != v: ok = False
    print(f'{m} index {k}: {n} (คาด {v})')
if leftover:
    print('  เหลือ:', leftover)
for k, v in {"fixpro-v140": 1, 'manifest.webmanifest?v=140': 1}.items():
    n = sw2.count(k)
    m = 'OK ' if n == v else '!!!'
    if n != v: ok = False
    print(f'{m} sw {k}: {n} (คาด {v})')
if not ok:
    sys.exit(1)
print('DONE v140')
