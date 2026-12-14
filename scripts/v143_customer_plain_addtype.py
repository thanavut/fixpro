#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v143: ชื่อลูกค้าในฟอร์มงานไม่มีกรอบ (แสดงชื่ออย่างเดียว) + ปุ่ม + เพิ่มประเภทงานได้ทันทีจากฟอร์ม
ที่มา: เจ้าของร้าน "ชื่อลูกค้าในหน้านี้แก้ไขไม่ได้ไม่จำเป็นต้องมีกรอบ แค่แสดงชื่อก็พอ / เพิ่มปุ่ม + เพื่อเพิ่มประเภทงานได้ทันทีจากหน้านี้" + ภาพจริง 22:34
R1 job-customer-name: ถอนกรอบ/พื้น → ตัวหนังสือตัวหนาเปล่าๆ (ยัง readonly เดิม ชื่อมาจากปุ่มเลือกลูกค้า, placeholder ลูกค้า เหมือนเดิม)
R2 renderTypeSelector: ต่อท้าย chips ด้วยปุ่ม .jt-add "+ เพิ่ม" (CSS เดิมที่มีในแอป) เรียก openAddJobType() เดิม — modal บันทึก → saveJobTypesList → applyJobTypes → renderTypeSelector → chips รีเฟรชเอง (ปุ่มถูกเรนเดอร์ใหม่ติดมาทุกครั้ง ไม่ถูก innerHTML ลบหาย) — id/logic อื่นไม่แตะ
V bump v142→v143 ครบ 4 จุด — assert ทุกจุดก่อนเขียน คลาด = ไม่เขียนไฟล์"""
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

# --- R1: ชื่อลูกค้าไม่มีกรอบ ---
idx = rep(idx, '''        <input type="text" class="form-control" id="job-customer-name" placeholder="ลูกค้า" readonly> <!-- v142: ลบแถวป้าย "ลูกค้า *" ย้ายคำเข้า placeholder ตามสไตล์สะอาดที่เจ้าของร้านชอบ (เลือกลูกค้าจากปุ่มแล้วชื่อขึ้นในช่องนี้เหมือนเดิม) · v132: ตัดพื้นเทา (var(--bg)) ตามคำสั่งเจ้าของร้าน "ช่องชื่อลูกค้าไม่เอาพื้นเทา" — พื้นขาวเท่าช่องอื่น (.form-control ขาว) คง readonly เดิม (ชื่อมาจากปุ่มเลือกลูกค้า) -->''',
'''        <input type="text" class="form-control" id="job-customer-name" placeholder="ลูกค้า" readonly style="border:none;background:transparent;padding:2px 0;font-size:15px;font-weight:700;"> <!-- v143: ชื่อลูกค้าแก้ไขไม่ได้ (readonly มาจากปุ่มเลือกลูกค้า) เจ้าของร้านขอ "ไม่จำเป็นต้องมีกรอบ แค่แสดงชื่อก็พอ" — ถอนกรอบ/พื้น เหลือตัวหนังสือตัวหนา · v142: ลบแถวป้าย "ลูกค้า *" ย้ายคำเข้า placeholder (เลือกลูกค้าจากปุ่มแล้วชื่อขึ้นในช่องนี้เหมือนเดิม) · v132: ตัดพื้นเทา ตามคำสั่งเจ้าของร้าน "ช่องชื่อลูกค้าไม่เอาพื้นเทา" -->''',
1, 'R1 ชื่อลูกค้าไม่มีกรอบ')

# --- R2: ปุ่ม + เพิ่มประเภทงาน ท้าย chips ---
idx = rep(idx, '''      '<span class="type-label">' + esc(t.label) + '</span></div>';
  }).join('');''',
'''      '<span class="type-label">' + esc(t.label) + '</span></div>';
  }).join('') + '<button type="button" class="jt-add" onclick="openAddJobType()" title="เพิ่มประเภทงาน"><i class="fas fa-plus"></i> เพิ่ม</button>'; // v143: เจ้าของร้านขอปุ่ม + เพิ่มประเภทงานได้ทันทีจากฟอร์มงาน — เรียก openAddJobType() เดิม (บันทึก → saveJobTypesList → applyJobTypes → chips รีเฟรชเอง ปุ่มติดมาทุกครั้งที่เรนเดอร์)''',
1, 'R2 ปุ่ม + เพิ่มประเภทงาน')

# --- V: bump v142→v143 ---
idx = rep(idx, "var APP_VERSION = 'v142';", "var APP_VERSION = 'v143';", 1, 'V1 APP_VERSION')
idx = rep(idx, 'manifest.webmanifest?v=142', 'manifest.webmanifest?v=143', 1, 'V2 index manifest?v=')
sw = rep(sw, "var CACHE = 'fixpro-v142';", "var CACHE = 'fixpro-v143';", 1, 'V3 sw CACHE')
sw = rep(sw, './manifest.webmanifest?v=142', './manifest.webmanifest?v=143', 1, 'V4 sw manifest?v=')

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
checks = [("APP_VERSION = 'v143'", 1), ('manifest.webmanifest?v=143', 1),
          ('id="job-customer-name" placeholder="ลูกค้า" readonly style="border:none;background:transparent;padding:2px 0;font-size:15px;font-weight:700;"', 1),
          ('v143: ชื่อลูกค้าแก้ไขไม่ได้', 1),
          ('class="jt-add" onclick="openAddJobType()" title="เพิ่มประเภทงาน"', 1),
          ('v143: เจ้าของร้านขอปุ่ม +', 1),
          ('id="job-customer-name" placeholder="ลูกค้า" readonly>', 0),
          ("APP_VERSION = 'v142'", 0)]
for k, v in checks:
    n = idx2.count(k)
    m = 'OK ' if n == v else '!!!'
    if n != v: ok = False
    print(f'{m} index {k}: {n} (คาด {v})')
for k, v in {"fixpro-v143": 1, 'manifest.webmanifest?v=143': 1}.items():
    n = sw2.count(k)
    m = 'OK ' if n == v else '!!!'
    if n != v: ok = False
    print(f'{m} sw {k}: {n} (คาด {v})')
if not ok:
    sys.exit(1)
print('DONE v143')
