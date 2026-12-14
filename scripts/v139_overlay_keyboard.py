#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v139: ลบแผงสีเทาที่บังจอเวลาพิมพ์ในฟอร์ม (ที่มา: เจ้าของร้าน "เวลาพิมพ์ตรงสีเทาที่วงไว้มันบังหมดเลย จัดการลบออก" + ภาพจริง 21:22 — วงพื้นสีเทาใหญ่ระหว่างปุ่มบันทึกกับคีย์บอร์ด)
ต้นตอ: .modal-overlay เป็น fixed inset:0 เต็ม layout viewport (พื้น rgba(0,0,0,.5)+blur 4px) · Chrome Android เปิดคีย์บอร์ดแล้วย่อเฉพาะ "ช่องมองจริง" (visual viewport) และเลื่อน (pan) ลงล่างขณะพิมพ์ ·
กลไกเดิม v56 ยกชีทด้วย margin-bottom:var(--kb-h) บน layout viewport เต็มจอ — ขอบล่างชีทจึงอยู่ "เหนือคีย์บอร์ดในพิกัด layout" แต่พิกัดจอที่เห็นจริงเลื่อนลงไปกว่านั้น → พื้นหลังโปร่งส่วนใต้ชีทถึงขอบคีย์บอร์ดโผล่เป็นแผงสีเทา ~200-260px บังเนื้อหาหลังชี้
แก้ (แทนกลไก ไม่ใช่ปิดทับ): ตัดกฎ margin-bottom:var(--kb-h) ออก → ใน setAppVH เพิ่ม fitOpenOverlays — ยึด overlay ที่เปิดค้างให้เท่าช่องมองจริง (top=vv.offsetTop, height=vv.height) พร้อมฟัง event 'scroll' ของ visualViewport ตาม pan ขณะพิมพ์ — ชีท (align-items:flex-end) ยึดขอบล่าง overlay จึงชิดขอบคีย์บอร์ดพอดี ไม่มีพื้นที่เทาค้าง และคงจุดหมายเดิม v56 (ปุ่มยกเลิก/บันทึกไม่โดนคีย์บอร์ดบัง) · --kb-h ยังคำนวณไว้เพื่อ branch scrollIntoView เดิม
+ bump v138→v139 ครบ 4 จุด — ทุกการแทน assert จำนวนก่อนเขียน คลาด = ไม่เขียนไฟล์"""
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

# --- R1: ตัดกฎยกชีทด้วย margin-bottom (ต้นตอแผงสีเทา) ---
idx = rep(idx, '''/* v56: กันแป้นพิมพ์บังปุ่ม ยกเลิก/บันทึก — ยกชีทโมดัลขึ้นเหนือคีย์บอร์ดเสมอ (มือถือ; --kb-h = 0 ตอนไม่มีคีย์บอร์ด จึงไม่มีผลอื่น) */
@media (max-width: 1023px) {
  .modal-overlay.open .modal { margin-bottom: var(--kb-h, 0px); transition: margin-bottom 0.18s ease; }
}''',
'''/* v139: แก้แผงสีเทาบังจอเวลาพิมพ์ (คำสั่งเจ้าของร้าน "เวลาพิมพ์ตรงสีเทาที่วงไว้มันบังหมดเลย จัดการลบออก") — กลไกเดิม v56 ยกชีทด้วย margin-bottom:var(--kb-h) บน layout viewport เต็มจอ แต่ Chrome Android เปิดคีย์บอร์ดแล้วย่อเฉพาะ "ช่องมองจริง" + เลื่อน (pan) ลงล่าง พื้นหลังโปร่ง (rgba .5 + blur) ส่วนใต้ชีทถึงขอบคีย์บอร์ดจึงโผล่เป็นแผงสีเทาใหญ่ — ตัดกฎนี้ออก ใช้ fitOpenOverlays ใน setAppVH ยึด overlay ให้เท่าช่องมองจริงแทน (top=vv.offsetTop, height=vv.height) ชีทยึดขอบล่าง overlay จึงชิดคีย์บอร์ดพอดี ไม่มีพื้นที่เทา และปุ่มยกเลิก/บันทึกยังไม่โดนบัง (จุดหมายเดิม v56 คงอยู่) */''',
1, 'R1 ตัดกฎ margin-bottom:--kb-h')

# --- R2: fitOpenOverlays ใน setAppVH + ฟัง event scroll ตาม pan ---
idx = rep(idx, '''        try {
          var ae = document.activeElement;
          if (kb > 60 && ae && ae.closest && ae.closest('.modal-body')) ae.scrollIntoView({ block: 'nearest' });
        } catch (eKb) {}
      };
      window.__updateViewportVars = setAppVH; // v56: ให้เรียกทดสอบ/เรียกซ้ำจากที่อื่นได้
      setAppVH();
      vv.addEventListener('resize', setAppVH);''',
'''        try {
          var ae = document.activeElement;
          if (kb > 60 && ae && ae.closest && ae.closest('.modal-body')) ae.scrollIntoView({ block: 'nearest' });
        } catch (eKb) {}
        // v139: fitOpenOverlays — ยึดโมดัลที่เปิดค้างให้เท่า "ช่องมองจริง" (top=offsetTop, height=height) ชีทยึดขอบล่างของ overlay จึงชิดคีย์บอร์ดพอดี แผงสีเทา (พื้นหลังโปร่งใต้ชีทถึงคีย์บอร์ด) ที่เคยบังจอตอนพิมพ์หายไป ปุ่มยกเลิก/บันทึกยังอยู่เหนือคีย์บอร์ดเสมอ (จุดหมายเดิม v56) — overlay ที่ปิดอยู่ display:none ไม่มีผล ค่าจะถูกอัปเดตทุกครั้งที่ viewport เปลี่ยน
        try {
          document.querySelectorAll('.modal-overlay.open').forEach(function(ov) {
            ov.style.top = Math.round(vv.offsetTop) + 'px';
            ov.style.height = Math.round(vv.height) + 'px';
          });
        } catch (eFit) {}
      };
      window.__updateViewportVars = setAppVH; // v56: ให้เรียกทดสอบ/เรียกซ้ำจากที่อื่นได้
      setAppVH();
      vv.addEventListener('resize', setAppVH);
      vv.addEventListener('scroll', setAppVH); // v139: ตามการ pan ช่องมองของ Chrome ขณะพิมพ์ ให้ overlay เกาะช่องมองจริงตลอด''',
1, 'R2 fitOpenOverlays + listener scroll')

# --- V: bump v138→v139 ---
idx = rep(idx, "var APP_VERSION = 'v138';", "var APP_VERSION = 'v139';", 1, 'V1 APP_VERSION')
idx = rep(idx, 'manifest.webmanifest?v=138', 'manifest.webmanifest?v=139', 1, 'V2 index manifest?v=')
sw = rep(sw, "var CACHE = 'fixpro-v138';", "var CACHE = 'fixpro-v139';", 1, 'V3 sw CACHE')
sw = rep(sw, './manifest.webmanifest?v=138', './manifest.webmanifest?v=139', 1, 'V4 sw manifest?v=')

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
for k, v in {"APP_VERSION = 'v139'": 1, 'manifest.webmanifest?v=139': 1,
             "margin-bottom: var(--kb-h": 0, "var(--kb-h, 0px)": 0,
             'v139: fitOpenOverlays': 1, "ov.style.top = Math.round(vv.offsetTop) + 'px'": 1,
             "ov.style.height = Math.round(vv.height) + 'px'": 1,
             "vv.addEventListener('scroll', setAppVH)": 1,
             "APP_VERSION = 'v138'": 0}.items():
    n = idx2.count(k)
    m = 'OK ' if n == v else '!!!'
    if n != v: ok = False
    print(f'{m} index {k}: {n} (คาด {v})')
for k, v in {"fixpro-v139": 1, 'manifest.webmanifest?v=139': 1}.items():
    n = sw2.count(k)
    m = 'OK ' if n == v else '!!!'
    if n != v: ok = False
    print(f'{m} sw {k}: {n} (คาด {v})')
if not ok:
    sys.exit(1)
print('DONE v139')
