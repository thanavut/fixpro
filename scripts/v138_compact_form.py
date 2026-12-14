#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v138: ฟอร์มบันทึกงานกระชับขึ้น ลดการเลื่อน (ที่มา: เจ้าของร้าน + ภาพจริงฟอร์ม 21:16)
1) ลบป้าย "📦 ค่าอะไหล่ (รวมในยอดเก็บเงิน) · 🏷️ ต้นทุน (ร้านซื้อมา)" ตามคำสั่ง "ลบคำนี้ออก" — 3 ช่องมี placeholder อธิบายตัวเองครบ
2) ปุ่มสถานะ 4 ปุ่ม (เสร็จ/รอ/ติดตาม/รอเก็บเงิน) บีบให้อยู่แถวเดียวกัน: ลดช่องหายใจ 6→4px, ลด padding 6x12→5x8, ฟอนต์ 11→10.5px,
   ไม่ตัดบรรทัด (nowrap) + เผื่อจอแคบมากให้เลื่อนในแถวได้ (overflow-x:auto) = รับปรันแถวเดียวทุกจอ
3) ย้ายป้ายเข้าช่องเป็น placeholder ตามคำสั่ง "คำว่ายี่ห้อ,รุ่น ย้ายเข้าไปอยู่ในช่อง แทนคำแนะนำ เช่น Panasonic ... อาการเสีย กับ รายละเอียดก็เช่นกัน จะได้ไม่ต้องเลื่อนมากไป":
   ยี่ห้อ → "ยี่ห้อ เช่น Panasonic" · รุ่น → "รุ่น เช่น DH-6NS1" · อาการเสีย → "อาการเสียที่ลูกค้าแจ้ง เช่น แอร์ไม่เย็น" · รายละเอียด → "รายละเอียด วิธีซ่อม อะไหล่..."
   (ลบ label 4 แถว — ฟอร์มสั้นลง ~4 บรรทัด · id ทุกช่องคงเดิม saveJob/openEditJob/resetJobModal/updateJobTotalPreview ไม่ต้องแก้)
+ bump v137→v138 ครบ 4 จุด — ทุกการแทน assert จำนวนก่อนเขียน คลาด = ไม่เขียนไฟล์"""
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

# --- (1) ลบป้ายค่าอะไหล่/ต้นทุน ---
idx = rep(idx, '''        <label class="form-label">📦 ค่าอะไหล่ (รวมในยอดเก็บเงิน) · <span style="color:var(--danger);">🏷️ ต้นทุน (ร้านซื้อมา)</span></label>
''', '''        <!-- v138: ลบป้าย "ค่าอะไหล่ (รวมในยอดเก็บเงิน) · ต้นทุน (ร้านซื้อมา)" ตามคำสั่งเจ้าของร้าน "ลบคำนี้ออก" — 3 ช่องด้านล่างมี placeholder บอกตัวเองครบ (อะไหล่อะไร/จำนวนเงิน/ต้นทุน) -->
''', 1, 'R1 ลบป้ายอะไหล่·ต้นทุน')

# --- (2) ปุ่มสถานะแถวเดียว ---
idx = rep(idx, '''        <label class="form-label">สถานะ</label>
        <div style="display:flex;gap:6px;flex-wrap:wrap;">
''', '''        <label class="form-label">สถานะ</label>
        <div style="display:flex;gap:4px;flex-wrap:nowrap;overflow-x:auto;"> <!-- v138: บีบ 4 ปุ่มสถานะแถวเดียวตามคำสั่งเจ้าของร้าน (เดิม wrap รอเก็บเงินตกแถว 2) — ลดช่องหายใจ/padding/ฟอนต์ · จอแคบมากเลื่อนในแถวได้ ไม่ตกบรรทัด -->
''', 1, 'S1 container แถวเดียว')
for color, val, emo, name, chk in [('green', 'done', '✅ เสร็จ', 'done', ' checked'), ('amber', 'pending', '⏳ รอ', 'pending', ''), ('purple', 'followup', '🔄 ติดตาม', 'followup', ''), ('red', 'unpaid', '💵 รอเก็บเงิน', 'unpaid', '')]:
    old = f'<label class="badge badge-{color}" style="cursor:pointer;padding:6px 12px;"><input type="radio" name="job-status-r" value="{val}"{chk} onchange="document.getElementById(\'job-status\').value=this.value"> {emo}</label>'
    new = f'<label class="badge badge-{color}" style="cursor:pointer;padding:5px 8px;font-size:10.5px;flex-shrink:0;"><input type="radio" name="job-status-r" value="{val}"{chk} onchange="document.getElementById(\'job-status\').value=this.value"> {emo}</label>'
    idx = rep(idx, old, new, 1, f'S2 ปุ่ม {emo}')

# --- (3) ป้ายย้ายเข้า placeholder ---
idx = rep(idx, '''        <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;">
          <div>
            <label class="form-label">🏷️ ยี่ห้อ</label>
            <input type="text" class="form-control" id="job-brand" placeholder="เช่น Panasonic">
          </div>
          <div>
            <label class="form-label">⚙️ รุ่น</label>
            <input type="text" class="form-control" id="job-model" placeholder="เช่น DH-6NS1">
          </div>
        </div>''', '''        <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;"> <!-- v138: ลบแถวป้าย ยี่ห้อ/รุ่น ย้ายคำเข้า placeholder ตามคำสั่งเจ้าของร้าน (ฟอร์มสั้นลงไม่ต้องเลื่อนมาก) · id คงเดิม -->
          <input type="text" class="form-control" id="job-brand" placeholder="ยี่ห้อ เช่น Panasonic">
          <input type="text" class="form-control" id="job-model" placeholder="รุ่น เช่น DH-6NS1">
        </div>''', 1, 'P1 ยี่ห้อ/รุ่น')

idx = rep(idx, '''        <label class="form-label">🔧 อาการเสีย</label>
        <input type="text" class="form-control" id="job-symptom" placeholder="อาการที่ลูกค้าแจ้ง เช่น แอร์ไม่เย็น"> <!-- v130: ย้ายขึ้นมาต่อเครื่อง (เล่าเรื่องงานต่อเนื่อง งานอะไร→เครื่องไหน→เสียยังไง) -->''',
               '''        <input type="text" class="form-control" id="job-symptom" placeholder="อาการเสียที่ลูกค้าแจ้ง เช่น แอร์ไม่เย็น"> <!-- v138: ลบแถวป้ายย้ายคำเข้า placeholder ตามคำสั่งเจ้าของร้าน · v130: ย้ายขึ้นมาต่อเครื่อง (เล่าเรื่องงานต่อเนื่อง งานอะไร→เครื่องไหน→เสียยังไง) -->''',
               1, 'P2 อาการเสีย')

idx = rep(idx, '''        <label class="form-label">📝 รายละเอียด</label>
        <textarea class="form-control" id="job-desc" placeholder="วิธีซ่อม อะไหล่..." oninput="autosizeJobDesc()"></textarea> <!-- v63: ขยายสูงตามข้อความอัตโนมัติ -->''',
               '''        <textarea class="form-control" id="job-desc" placeholder="รายละเอียด วิธีซ่อม อะไหล่..." oninput="autosizeJobDesc()"></textarea> <!-- v138: ลบแถวป้ายย้ายคำเข้า placeholder ตามคำสั่งเจ้าของร้าน · v63: ขยายสูงตามข้อความอัตโนมัติ -->''',
               1, 'P3 รายละเอียด')

# --- (4) bump v137→v138 ครบ 4 จุด ---
idx = rep(idx, "var APP_VERSION = 'v137';", "var APP_VERSION = 'v138';", 1, 'V1 APP_VERSION')
idx = rep(idx, 'manifest.webmanifest?v=137', 'manifest.webmanifest?v=138', 1, 'V2 index manifest?v=')
sw = rep(sw, "var CACHE = 'fixpro-v137';", "var CACHE = 'fixpro-v138';", 1, 'V3 sw CACHE')
sw = rep(sw, './manifest.webmanifest?v=137', './manifest.webmanifest?v=138', 1, 'V4 sw manifest?v=')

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
for k, v in {"APP_VERSION = 'v138'": 1, 'manifest.webmanifest?v=138': 1,
             'v138: ลบป้าย "ค่าอะไหล่': 1, 'flex-wrap:nowrap;overflow-x:auto;': 1,
             'placeholder="ยี่ห้อ เช่น Panasonic"': 1, 'placeholder="รุ่น เช่น DH-6NS1"': 1,
             'placeholder="อาการเสียที่ลูกค้าแจ้ง เช่น แอร์ไม่เย็น"': 1, 'placeholder="รายละเอียด วิธีซ่อม อะไหล่..."': 1,
             'padding:5px 8px;font-size:10.5px;flex-shrink:0;': 4,
             'ยี่ห้อ</label>': 0, 'รุ่น</label>': 0, 'อาการเสีย</label>': 0, 'รายละเอียด</label>': 0,
             "APP_VERSION = 'v137'": 0}.items():
    n = idx2.count(k)
    m = 'OK ' if n == v else '!!!'
    if n != v: ok = False
    print(f'{m} index {k}: {n} (คาด {v})')
for k, v in {"fixpro-v138": 1, 'manifest.webmanifest?v=138': 1}.items():
    n = sw2.count(k)
    m = 'OK ' if n == v else '!!!'
    if n != v: ok = False
    print(f'{m} sw {k}: {n} (คาด {v})')
if not ok:
    sys.exit(1)
print('DONE v138')
