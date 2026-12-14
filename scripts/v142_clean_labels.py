#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v142: ทำสไตล์สะอาด (ที่เจ้าของร้านชอบ: ไม่มีป้ายเหนือช่อง คำอยู่ในช่อง กระชับ) ต่ออีก 7 จุดที่สำรวจเหลือ
ที่มา: เจ้าของร้าน "ออกแบบให้สะอาดแบบนี้แหละผมชอบ มีตรงไหนที่อยากให้สะอาดแบบนี้อีกไหม"
ฟอร์มงาน (3 จุด): ลบป้าย "ลูกค้า *" → placeholder ชื่อลูกค้า→ลูกค้า · ลบแถวป้าย 💰ค่าซ่อม/🚗ค่าบริการถึงบ้าน/🎁ส่วนลด → placeholder ค่าซ่อม/ค่าบริการ/ส่วนลด (แถวเงินกริดคู่เหลือแถวเดียว — ใบเสร็จ/ข้อมูลยังใช้คำเต็ม ค่าบริการถึงบ้าน) · ลบป้าย "รูปภาพ" (ปุ่ม ถ่ายภาพ/เลือกจากคลัง บอกตัวเองครบ)
ตั้งค่าร้าน (3 จุด): ลบป้าย ชื่อร้าน/ชื่อช่าง → placeholder ชื่อร้าน (ตัดตัวอย่าง ช่างวุฒิ แอร์เซอร์วิส) · ลบป้าย เบอร์โทรติดต่อ → placeholder เบอร์โทร (เดิม 08x-xxx-xxxx) · ลบป้าย ข้อความท้ายใบเสร็จ → placeholder ข้อความท้ายใบเสร็จ (ตัดตัวอย่าง รับประกันงาน 30 วัน)
จัดการประเภทงาน (1 จุด): ลบป้าย ชื่อประเภทงาน ที่ซ้ำกับ placeholder เป๊ะ
เก็บไว้ตามเหตุผล (ไม่ใช่ความรก): วันที่/นัดหมายถัดไป (input type=date placeholder ไม่แสดง) · ประเภทงาน/สถานะ (หัวข้อของแถวปุ่ม ไม่ใช่ป้ายเหนือช่องกรอก) · ยอดรวมเก็บเงิน (กล่องแสดงผล) · Firebase/Cloudinary (ชื่อช่องต้องตรงคอนโซล)
id/logic ทุกช่องคงเดิม saveJob/saveShopConfig/cancelCardEdit/updateJobTotalPreview ไม่แตะ · bump v141→v142 ครบ 4 จุด — assert จำนวนทุกจุดก่อนเขียน คลาด = ไม่เขียนไฟล์"""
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

# --- A: ฟอร์มงาน ---
idx = rep(idx, '''        <label class="form-label">ลูกค้า <span class="req">*</span></label>
        <input type="text" class="form-control" id="job-customer-name" placeholder="ชื่อลูกค้า" readonly> <!-- v132: ตัดพื้นเทา (var(--bg)) ตามคำสั่งเจ้าของร้าน "ช่องชื่อลูกค้าไม่เอาพื้นเทา" — พื้นขาวเท่าช่องอื่น (.form-control ขาว) คง readonly เดิม (ชื่อมาจากปุ่มเลือกลูกค้า) -->''',
'''        <input type="text" class="form-control" id="job-customer-name" placeholder="ลูกค้า" readonly> <!-- v142: ลบแถวป้าย "ลูกค้า *" ย้ายคำเข้า placeholder ตามสไตล์สะอาดที่เจ้าของร้านชอบ (เลือกลูกค้าจากปุ่มแล้วชื่อขึ้นในช่องนี้เหมือนเดิม) · v132: ตัดพื้นเทา (var(--bg)) ตามคำสั่งเจ้าของร้าน "ช่องชื่อลูกค้าไม่เอาพื้นเทา" — พื้นขาวเท่าช่องอื่น (.form-control ขาว) คง readonly เดิม (ชื่อมาจากปุ่มเลือกลูกค้า) -->''',
1, 'A1 ลบป้าย ลูกค้า')

idx = rep(idx, '''      <div class="form-group"> <!-- v132: 💰 ค่าซ่อม + 🚗 ค่าบริการถึงบ้าน + 🎁 ส่วนลด แถวเดียวกันแบ่งเท่ากัน 3 ช่อง (ย้าย 2 ช่องจากหลังแถวอะไหล่ — เงิน 3 ช่องเก็บรวมกันก่อนถึงยอดรวม) — label แยกแถวตัวเอง (grid คู่) ให้ช่องกรอกตรงแนวเดียวกันแม้ label ตัวหนังสือยาวไม่เท่ากัน · id คงเดิมทุกช่อง updateJobTotalPreview/saveJob/openEditJob/resetJobModal ไม่ต้องแก้ (v130: ค่าซ่อมช่องเดียวแทนลิสต์รายการซ่อม v53 · v127: คำ ค่าเดินทาง → ค่าบริการถึงบ้าน) -->
        <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;">
          <label class="form-label" style="margin-bottom:0;">💰 ค่าซ่อม</label>
          <label class="form-label" style="margin-bottom:0;">🚗 ค่าบริการถึงบ้าน</label>
          <label class="form-label" style="margin-bottom:0;">🎁 ส่วนลด</label>
        </div>
        <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;margin-top:4px;">
          <input type="number" class="form-control" id="job-cost" placeholder="0" min="0" inputmode="decimal" oninput="updateJobTotalPreview()">
          <input type="number" class="form-control" id="job-travel" placeholder="0" min="0" oninput="updateJobTotalPreview()">
          <input type="number" class="form-control" id="job-discount" placeholder="0" min="0" inputmode="decimal" oninput="updateJobTotalPreview()">
        </div>
      </div>''',
'''      <div class="form-group"> <!-- v132: 💰 ค่าซ่อม + 🚗 ค่าบริการถึงบ้าน + 🎁 ส่วนลด แถวเดียวกันแบ่งเท่ากัน 3 ช่อง (ย้าย 2 ช่องจากหลังแถวอะไหล่ — เงิน 3 ช่องเก็บรวมกันก่อนถึงยอดรวม) · id คงเดิมทุกช่อง updateJobTotalPreview/saveJob/openEditJob/resetJobModal ไม่ต้องแก้ (v130: ค่าซ่อมช่องเดียวแทนลิสต์รายการซ่อม v53 · v127: คำ ค่าเดินทาง → ค่าบริการถึงบ้าน) · v142: ลบแถวป้าย 3 ใบ ย้ายคำเข้า placeholder ตามสไตล์สะอาด — placeholder กระชับ ค่าซ่อม/ค่าบริการ/ส่วนลด (ใบเสร็จ/ข้อมูลงานยังใช้คำเต็ม ค่าบริการถึงบ้าน) -->
        <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;">
          <input type="number" class="form-control" id="job-cost" placeholder="ค่าซ่อม" min="0" inputmode="decimal" oninput="updateJobTotalPreview()">
          <input type="number" class="form-control" id="job-travel" placeholder="ค่าบริการ" min="0" oninput="updateJobTotalPreview()">
          <input type="number" class="form-control" id="job-discount" placeholder="ส่วนลด" min="0" inputmode="decimal" oninput="updateJobTotalPreview()">
        </div>
      </div>''',
1, 'A2 ลบแถวป้ายเงิน 3 ใบ')

idx = rep(idx, '''        <label class="form-label"><i class="fas fa-camera" style="color:var(--primary);"></i> รูปภาพ</label>
        <div style="display:flex;gap:8px;">''',
'''        <div style="display:flex;gap:8px;"> <!-- v142: ลบป้าย "รูปภาพ" (ไอคอนกล้องในป้ายซ้ำกับในปุ่ม) — ปุ่ม ถ่ายภาพ/เลือกจากคลัง บอกตัวเองครบแล้ว -->''',
1, 'A3 ลบป้าย รูปภาพ')

# --- B: ตั้งค่าร้าน ---
idx = rep(idx, '''              <label class="form-label">ชื่อร้าน / ชื่อช่าง</label>
              <input type="text" class="form-control" id="cfg-shop-name" placeholder="ช่างวุฒิ แอร์เซอร์วิส">''',
'''              <input type="text" class="form-control" id="cfg-shop-name" placeholder="ชื่อร้าน"> <!-- v142: ลบป้าย "ชื่อร้าน / ชื่อช่าง" ย้ายคำเข้า placeholder (ตัวอย่างเดิม ช่างวุฒิ แอร์เซอร์วิส ออกตามสไตล์ไม่ใส่ตัวอย่าง) -->''',
1, 'B1 ลบป้าย ชื่อร้าน')
idx = rep(idx, '''              <label class="form-label">เบอร์โทรติดต่อ</label>
              <input type="tel" class="form-control" id="cfg-tech-phone" placeholder="08x-xxx-xxxx">''',
'''              <input type="tel" class="form-control" id="cfg-tech-phone" placeholder="เบอร์โทร"> <!-- v142: ลบป้าย "เบอร์โทรติดต่อ" ย้ายคำเข้า placeholder (เดิม 08x-xxx-xxxx) -->''',
1, 'B2 ลบป้าย เบอร์โทรติดต่อ')
idx = rep(idx, '''              <label class="form-label">ข้อความท้ายใบเสร็จ</label>
              <input type="text" class="form-control" id="cfg-receipt-footer" placeholder="รับประกันงาน 30 วัน">''',
'''              <input type="text" class="form-control" id="cfg-receipt-footer" placeholder="ข้อความท้ายใบเสร็จ"> <!-- v142: ลบป้าย ย้ายคำเข้า placeholder (ตัวอย่างเดิม รับประกันงาน 30 วัน ออกตามสไตล์ไม่ใส่ตัวอย่าง) -->''',
1, 'B3 ลบป้าย ข้อความท้ายใบเสร็จ')

# --- C: modal จัดการประเภทงาน ---
idx = rep(idx, '''        <label class="form-label">ชื่อประเภทงาน</label>
        <input type="text" id="jt-edit-label" class="form-control" maxlength="40" placeholder="ชื่อประเภทงาน">''',
'''        <input type="text" id="jt-edit-label" class="form-control" maxlength="40" placeholder="ชื่อประเภทงาน"> <!-- v142: ลบป้ายที่ซ้ำกับ placeholder -->''',
1, 'C1 ลบป้าย ชื่อประเภทงาน')

# --- V: bump v141→v142 ---
idx = rep(idx, "var APP_VERSION = 'v141';", "var APP_VERSION = 'v142';", 1, 'V1 APP_VERSION')
idx = rep(idx, 'manifest.webmanifest?v=141', 'manifest.webmanifest?v=142', 1, 'V2 index manifest?v=')
sw = rep(sw, "var CACHE = 'fixpro-v141';", "var CACHE = 'fixpro-v142';", 1, 'V3 sw CACHE')
sw = rep(sw, './manifest.webmanifest?v=141', './manifest.webmanifest?v=142', 1, 'V4 sw manifest?v=')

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
checks = [("APP_VERSION = 'v142'", 1), ('manifest.webmanifest?v=142', 1),
          ('id="job-customer-name" placeholder="ลูกค้า"', 1),
          ('id="job-cost" placeholder="ค่าซ่อม"', 1), ('id="job-travel" placeholder="ค่าบริการ"', 1),
          ('id="job-discount" placeholder="ส่วนลด"', 1),
          ('id="cfg-shop-name" placeholder="ชื่อร้าน"', 1), ('id="cfg-tech-phone" placeholder="เบอร์โทร"', 1),
          ('id="cfg-receipt-footer" placeholder="ข้อความท้ายใบเสร็จ"', 1),
          ('v142: ลบป้าย', 5), ('v142: ลบแถวป้าย "', 1), ('v142: ลบแถวป้าย 3 ใบ', 1),
          ('<label class="form-label" style="margin-bottom:0;">', 0),
          ('placeholder="0"', 0), ('placeholder="ชื่อลูกค้า"', 0),
          ('placeholder="ช่างวุฒิ แอร์เซอร์วิส"', 0), ('placeholder="08x-xxx-xxxx"', 0),
          ('placeholder="รับประกันงาน 30 วัน"', 0),
          ('<label class="form-label">ลูกค้า', 0), ('รูปภาพ</label>', 0), ('ชื่อประเภทงาน</label>', 0),
          ('APP_VERSION = \'v141\'', 0)]
for k, v in checks:
    n = idx2.count(k)
    m = 'OK ' if n == v else '!!!'
    if n != v: ok = False
    print(f'{m} index {k}: {n} (คาด {v})')
n_fl = idx2.count('<label class="form-label"')
print(('OK ' if n_fl == 13 else '!!!') + f' form-label เหลือใน HTML: {n_fl} (คาด 13 — ก่อนแก้ 22 แท็ก ลบ 9 ใบ: ลูกค้า 1 + เงิน 3 + รูปภาพ 1 + ตั้งค่า 3 + ประเภทงาน 1 → คง วันที่/นัดหมาย/ประเภทงาน/ยอดรวม/สถานะ 5 + Firebase 6 + Cloudinary 2)')
if n_fl != 13: ok = False
for k, v in {"fixpro-v142": 1, 'manifest.webmanifest?v=142': 1}.items():
    n = sw2.count(k)
    m = 'OK ' if n == v else '!!!'
    if n != v: ok = False
    print(f'{m} sw {k}: {n} (คาด {v})')
if not ok:
    sys.exit(1)
print('DONE v142')
