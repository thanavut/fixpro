#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v141: คำกระชับทั้งฟอร์ม + ฟอร์มลูกค้าย้ายหัวข้อเข้าช่องทั้งหมดที่ทำได้
ที่มา: เจ้าของร้าน "ใช้คำให้กระชับ เช่น อาการเสียที่ลูกค้าแจ้ง เป็น อาการเสีย / ช่องอื่นก็กระชับด้วย / หน้าลูกค้า ย้ายหัวข้อเข้าช่องทั้งหมดที่ทำได้ ใช้คำกระชังด้วย" + ภาพจริงฟอร์มลูกค้า 21:58 (ป้าย 5 แถวอยู่เหนือช่อง)
ฟอร์มงาน (คำกระชับ): อาการเสียที่ลูกค้าแจ้ง→อาการเสีย · รายละเอียด วิธีซ่อม อะไหล่...→รายละเอียด · อะไหล่อะไร→อะไหล่
ฟอร์มลูกค้า (ลบป้าย 5 แถว ย้ายคำเข้า placeholder + คำกระชับ — ฟอร์มสั้นลง ~5 บรรทัด):
  ชื่อ-นามสกุล * → ชื่อ-นามสกุล (กรอกว่าง saveCustomer ยังเตือน "กรุณากรอกชื่อลูกค้า" เหมือนเดิม)
  เบอร์โทร (ไม่บังคับ) + 08x-xxx-xxxx → เบอร์โทร (แก้ static + JS reset openAddCustomer ด้วย)
  ลิงก์ Google Maps / พิกัดบ้าน + วางลิงก์ที่แชร์จาก Google Maps → ลิงก์ Google Maps (ปุ่ม GPS คงเดิม)
  Line ID + @line_id → Line ID
  หมายเหตุ + ข้อมูลพิเศษ... → หมายเหตุ
  + JS openEditCustomer (ลูกค้าไม่มีเบอร์): ใส่เบอร์เพื่อผูกกับลูกค้ารายนี้ (เพิ่มเบอร์ทีหลังได้) → เบอร์โทร (ใส่ทีหลังได้)
id ทุกช่องคงเดิม saveCustomer/openAddCustomer/openEditCustomer/useCurrentLocation ไม่ต้องแก้ logic
+ bump v140→v141 ครบ 4 จุด — ทุกการแทน assert จำนวนก่อนเขียน คลาด = ไม่เขียนไฟล์"""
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

# --- A: ฟอร์มงาน คำกระชับ ---
idx = rep(idx, 'placeholder="อาการเสียที่ลูกค้าแจ้ง"', 'placeholder="อาการเสีย"', 1, 'A1 อาการเสีย')
idx = rep(idx, 'placeholder="รายละเอียด วิธีซ่อม อะไหล่..."', 'placeholder="รายละเอียด"', 1, 'A2 รายละเอียด')
idx = rep(idx, 'placeholder="อะไหล่อะไร"', 'placeholder="อะไหล่"', 1, 'A3 อะไหล่')
idx = rep(idx, 'ตามคำสั่งเจ้าของร้าน "ในช่องแนะนำกรอก ไม่ต้องมี เช่น..." · id คงเดิม -->',
               'ตามคำสั่งเจ้าของร้าน "ในช่องแนะนำกรอก ไม่ต้องมี เช่น..." · v141: คำกระชับ อาการเสียที่ลูกค้าแจ้ง→อาการเสีย · รายละเอียด วิธีซ่อม อะไหล่...→รายละเอียด · อะไหล่อะไร→อะไหล่ · id คงเดิม -->',
1, 'A4 คอมเมนต์ v141')

# --- B: ฟอร์มลูกค้า ลบป้าย 5 แถว ย้ายเข้า placeholder + คำกระชับ ---
idx = rep(idx, '''        <label class="form-label">ชื่อ-นามสกุล <span class="req">*</span></label>
        <input type="text" class="form-control" id="cust-name" placeholder="ชื่อ-นามสกุล">''',
'''        <input type="text" class="form-control" id="cust-name" placeholder="ชื่อ-นามสกุล"> <!-- v141: ลบแถวป้าย (เดิม "ชื่อ-นามสกุล *") ย้ายคำเข้า placeholder ตามคำสั่งเจ้าของร้าน — กรอกว่าง saveCustomer ยังเตือน "กรุณากรอกชื่อลูกค้า" เหมือนเดิม -->''',
1, 'B1 ชื่อ-นามสกุล')
idx = rep(idx, '''        <label class="form-label">เบอร์โทร (ไม่บังคับ)</label> <!-- v128: เบอร์โทรลูกค้าไม่บังคับกรอก ตามภาพจริงของเจ้าของร้าน -->
        <input type="tel" class="form-control" id="cust-phone" placeholder="08x-xxx-xxxx" maxlength="10">''',
'''        <input type="tel" class="form-control" id="cust-phone" placeholder="เบอร์โทร" maxlength="10"> <!-- v141: ลบแถวป้าย (เดิม "เบอร์โทร (ไม่บังคับ)") ย้ายคำเข้า placeholder + คำกระชับ (เดิม 08x-xxx-xxxx) · v128: เบอร์โทรลูกค้าไม่บังคับกรอก -->''',
1, 'B2 เบอร์โทร')
idx = rep(idx, '''        <label class="form-label"><i class="fas fa-map-location-dot" style="color:var(--primary);"></i> ลิงก์ Google Maps / พิกัดบ้าน</label>
        <input type="text" class="form-control" id="cust-mapurl" placeholder="วางลิงก์ที่แชร์จาก Google Maps">''',
'''        <input type="text" class="form-control" id="cust-mapurl" placeholder="ลิงก์ Google Maps"> <!-- v141: ลบแถวป้าย (เดิม "ลิงก์ Google Maps / พิกัดบ้าน") ย้ายคำเข้า placeholder + คำกระชับ (เดิม วางลิงก์ที่แชร์จาก Google Maps) — ปุ่ม GPS คงเดิม -->''',
1, 'B3 ลิงก์ Google Maps')
idx = rep(idx, '''        <label class="form-label">Line ID</label>
        <input type="text" class="form-control" id="cust-line" placeholder="@line_id">''',
'''        <input type="text" class="form-control" id="cust-line" placeholder="Line ID"> <!-- v141: ลบแถวป้าย ย้ายคำเข้า placeholder (เดิม @line_id) -->''',
1, 'B4 Line ID')
idx = rep(idx, '''        <label class="form-label">หมายเหตุ</label>
        <textarea class="form-control" id="cust-note" placeholder="ข้อมูลพิเศษ..."></textarea>''',
'''        <textarea class="form-control" id="cust-note" placeholder="หมายเหตุ"></textarea> <!-- v141: ลบแถวป้าย ย้ายคำเข้า placeholder + คำกระชับ (เดิม ข้อมูลพิเศษ...) -->''',
1, 'B5 หมายเหตุ')

# --- C: placeholder ที่ถูกเซ็ตซ้ำใน JS (ต้องแก้ให้ตรงกับ HTML ใหม่) ---
idx = rep(idx, "document.getElementById('cust-phone').setAttribute('placeholder', '08x-xxx-xxxx'); // v129: คืน placeholder เดิม (แก้ไขลูกค้าไม่มีเบอร์อาจเปลี่ยนไว้)",
               "document.getElementById('cust-phone').setAttribute('placeholder', 'เบอร์โทร'); // v141: คำกระชับ (เดิม 08x-xxx-xxxx) · v129: คืน placeholder เดิม (แก้ไขลูกค้าไม่มีเบอร์อาจเปลี่ยนไว้)",
1, 'C1 JS openAddCustomer reset')
idx = rep(idx, "'ใส่เบอร์เพื่อผูกกับลูกค้ารายนี้ (เพิ่มเบอร์ทีหลังได้)'",
               "'เบอร์โทร (ใส่ทีหลังได้)'", 1, 'C2 JS openEditCustomer noPh')

# --- V: bump v140→v141 ---
idx = rep(idx, "var APP_VERSION = 'v140';", "var APP_VERSION = 'v141';", 1, 'V1 APP_VERSION')
idx = rep(idx, 'manifest.webmanifest?v=140', 'manifest.webmanifest?v=141', 1, 'V2 index manifest?v=')
sw = rep(sw, "var CACHE = 'fixpro-v140';", "var CACHE = 'fixpro-v141';", 1, 'V3 sw CACHE')
sw = rep(sw, './manifest.webmanifest?v=140', './manifest.webmanifest?v=141', 1, 'V4 sw manifest?v=')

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
checks = [("APP_VERSION = 'v141'", 1), ('manifest.webmanifest?v=141', 1),
          ('placeholder="อาการเสีย"', 1), ('placeholder="รายละเอียด"', 1), ('placeholder="อะไหล่"', 1),
          ('placeholder="เบอร์โทร"', 1), ("'เบอร์โทร (ใส่ทีหลังได้)'", 1),
          ('placeholder="ลิงก์ Google Maps"', 1), ('placeholder="Line ID"', 1), ('placeholder="หมายเหตุ"', 1),
          ('v141: ลบแถวป้าย', 5),
          ('อาการเสียที่ลูกค้าแจ้ง', 0), ('รายละเอียด วิธีซ่อม', 0), ('อะไหล่อะไร', 0),
          ('08x-xxx-xxxx', 0), ('วางลิงก์ที่แชร์', 0), ('@line_id', 0), ('ข้อมูลพิเศษ', 0),
          ('ใส่เบอร์เพื่อผูกกับลูกค้า', 0), ('<span class="req">*</span>', 3), # เหลือ 3 จุดในฟอร์มงาน (ลูกค้า/วันที่/ประเภทงาน — ไม่ใช่ขอบเขตที่สั่ง)
          ("APP_VERSION = 'v140'", 0)]
for k, v in checks:
    n = idx2.count(k)
    m = 'OK ' if n == v else '!!!'
    if n != v: ok = False
    print(f'{m} index {k}: {n} (คาด {v})')
# ป้ายใน modal-customer ต้องเหลือ 0 (นับในช่วง HTML ของฟอร์มลูกค้า)
mc = idx2.index('id="modal-customer"')
me = idx2.index('modal-footer', mc)
n_label = idx2[mc:me].count('form-label')
print(('OK ' if n_label == 0 else '!!!') + f' form-label ใน modal-customer: {n_label} (คาด 0)')
if n_label != 0: ok = False
for k, v in {"fixpro-v141": 1, 'manifest.webmanifest?v=141': 1}.items():
    n = sw2.count(k)
    m = 'OK ' if n == v else '!!!'
    if n != v: ok = False
    print(f'{m} sw {k}: {n} (คาด {v})')
if not ok:
    sys.exit(1)
print('DONE v141')
