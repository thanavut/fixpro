#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v144: แก้กรอบโผล่ตอนกดชื่อลูกค้าในฟอร์มงาน
ที่มา: เจ้าของร้าน "กดที่ชื่อลูกค้า มีกรอบขึ้นไม่เอาแบบนี้ แสดงแค่ชื่อก็พอ"
สาเหตุ: .form-control:focus (L137 + mobile L944) วาด box-shadow วงรอบ (0 0 0 3px/2px rgba) ตอนช่อง readonly ถูกแตะแล้วโฟกัส — inline style v143 ทับ border/พื้นไปแล้วแต่ยังไม่ได้ทับ box-shadow
แก้ 2 ทางซ้อนกัน: ① เพิ่ม box-shadow:none;outline:none ใน inline style (inline ชนะ :focus ที่ไม่มี !important — ตรวจแล้ว L137/L944 ไม่มี !important) ② onfocus="this.blur()" ให้ช่องโฟกัสไม่ได้เลย กรอบ/เคอร์เซอร์จึงไม่มีทางโผล่ในทุกธีม
เฉพาะช่องนี้ ไม่แตะ .form-control:focus กลาง (ช่องอื่นต้องมีขอบเข้มตอนพิมพ์ตามเดิม) · bump v143→v144 ครบ 4 จุด — assert ทุกจุดก่อนเขียน"""
import pathlib, sys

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

old_input = '''        <input type="text" class="form-control" id="job-customer-name" placeholder="ลูกค้า" readonly style="border:none;background:transparent;padding:2px 0;font-size:15px;font-weight:700;"> <!-- v143: ชื่อลูกค้าแก้ไขไม่ได้ (readonly มาจากปุ่มเลือกลูกค้า) เจ้าของร้านขอ "ไม่จำเป็นต้องมีกรอบ แค่แสดงชื่อก็พอ" — ถอนกรอบ/พื้น เหลือตัวหนังสือตัวหนา · v142: ลบแถวป้าย "ลูกค้า *" ย้ายคำเข้า placeholder (เลือกลูกค้าจากปุ่มแล้วชื่อขึ้นในช่องนี้เหมือนเดิม) · v132: ตัดพื้นเทา ตามคำสั่งเจ้าของร้าน "ช่องชื่อลูกค้าไม่เอาพื้นเทา" -->'''
new_input = '''        <input type="text" class="form-control" id="job-customer-name" placeholder="ลูกค้า" readonly onfocus="this.blur()" style="border:none;background:transparent;padding:2px 0;font-size:15px;font-weight:700;box-shadow:none;outline:none;"> <!-- v144: เจ้าของร้านแจ้ง "กดที่ชื่อลูกค้า มีกรอบขึ้นไม่เอาแบบนี้" — สาเหตุ .form-control:focus วาด box-shadow วงรอบตอนช่อง readonly ถูกแตะ → เพิ่ม box-shadow:none;outline:none ทับ (inline ชนะ :focus ที่ไม่มี !important) + onfocus blur ให้ช่องโฟกัสไม่ได้เลย กรอบจึงไม่มีทางโผล่ · v143: ถอนกรอบ/พื้น เหลือตัวหนังสือตัวหนา · v142: ลบแถวป้าย "ลูกค้า *" ย้ายคำเข้า placeholder (เลือกลูกค้าจากปุ่มแล้วชื่อขึ้นในช่องนี้เหมือนเดิม) · v132: ตัดพื้นเทา ตามคำสั่งเจ้าของร้าน "ช่องชื่อลูกค้าไม่เอาพื้นเทา" -->'''
idx = rep(idx, old_input, new_input, 1, 'R1 ปิดกรอบตอนกด')

idx = rep(idx, "var APP_VERSION = 'v143';", "var APP_VERSION = 'v144';", 1, 'V1 APP_VERSION')
idx = rep(idx, 'manifest.webmanifest?v=143', 'manifest.webmanifest?v=144', 1, 'V2 index manifest?v=')
sw = rep(sw, "var CACHE = 'fixpro-v143';", "var CACHE = 'fixpro-v144';", 1, 'V3 sw CACHE')
sw = rep(sw, './manifest.webmanifest?v=143', './manifest.webmanifest?v=144', 1, 'V4 sw manifest?v=')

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
checks = [("APP_VERSION = 'v144'", 1), ('manifest.webmanifest?v=144', 1),
          ('id="job-customer-name" placeholder="ลูกค้า" readonly onfocus="this.blur()" style="border:none;background:transparent;padding:2px 0;font-size:15px;font-weight:700;box-shadow:none;outline:none;"', 1),
          ('v144: เจ้าของร้านแจ้ง "กดที่ชื่อลูกค้า', 1),
          ('font-weight:700;"> <!-- v143:', 0),
          ("APP_VERSION = 'v143'", 0)]
for k, v in checks:
    n = idx2.count(k)
    m = 'OK ' if n == v else '!!!'
    if n != v: ok = False
    print(f'{m} index {k}: {n} (คาด {v})')
for k, v in {"fixpro-v144": 1, 'manifest.webmanifest?v=144': 1}.items():
    n = sw2.count(k)
    m = 'OK ' if n == v else '!!!'
    if n != v: ok = False
    print(f'{m} sw {k}: {n} (คาด {v})')
if not ok:
    sys.exit(1)
print('DONE v144')
