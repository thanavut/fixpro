#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""อัปเดต HANDOFF_FIXPRO.md หลัง v139 ขึ้น production — แก้ 4 จุด assert ครบก่อนเขียน"""
import pathlib, sys

p = pathlib.Path('/home/z/my-project/fixpro/HANDOFF_FIXPRO.md')
t = p.read_text(encoding='utf-8')
fail = []

def rep(old, new, label):
    global t
    n = t.count(old)
    if n != 1:
        fail.append(f'{label}: พบ {n} จุด (คาด 1)')
        return
    t = t.replace(old, new)

rep('> ปรับปรุงล่าสุด: 2026-12-14 · เวอร์ชันปัจจุบันที่อยู่บน production: **v138** (ยืนยันขึ้นจริงแล้ว — สถานะปิดงานรอบล่าสุดอยู่ข้อ 0.1)',
    '> ปรับปรุงล่าสุด: 2026-12-14 · เวอร์ชันปัจจุบันที่อยู่บน production: **v139** (ยืนยันขึ้นจริงแล้ว — สถานะปิดงานรอบล่าสุดอยู่ข้อ 0.1)',
    'H1 บรรทัดเวอร์ชัน')

rep('- **งานถึง v138 เสร็จหมดแล้ว ไม่มีงานค้าง** — เวอร์ชันถัดไปที่ต้อง bump คือ **v139**',
    '- **งานถึง v139 เสร็จหมดแล้ว ไม่มีงานค้าง** — เวอร์ชันถัดไปที่ต้อง bump คือ **v140**',
    'H2 สถานะงาน+เวอร์ชันถัดไป')

rep('- สรุปรอบล่าสุด: **v138 = ฟอร์มบันทึกงานกระชับ ลดการเลื่อน 3 จุด**',
    '''- สรุปรอบล่าสุด: **v139 = ลบแผงสีเทาที่บังจอเวลาพิมพ์ในฟอร์ม** — ที่มา: เจ้าของร้าน "เวลาพิมพ์ตรงสีเทาที่วงไว้มันบังหมดเลย จัดการลบออก" + ภาพจริง 21:22 (วงพื้นสีเทาใหญ่ระหว่างปุ่มบันทึกกับคีย์บอร์ด) — ต้นตอ: .modal-overlay fixed inset:0 เต็ม layout viewport (rgba .5 + blur 4px) · Chrome Android เปิดคีย์บอร์ดแล้วย่อเฉพาะ "ช่องมองจริง" (visual viewport) + pan ลงล่างขณะพิมพ์ · กลไกเดิม v56 ยกชีทด้วย margin-bottom:var(--kb-h) บน layout viewport เต็มจอ พิกัดจอที่เห็นจริงเลื่อนลงกว่านั้น → พื้นหลังโปร่งใต้ชีทถึงขอบคีย์บอร์ดโผล่เป็นแผงสีเทา ~200-260px — แก้ (แทนกลไก): ตัดกฎ margin-bottom:--kb-h ออก · setAppVH เพิ่ม fitOpenOverlays ยึด overlay ที่เปิดค้างให้เท่าช่องมองจริง (top=vv.offsetTop, height=vv.height) + ฟัง event scroll ของ visualViewport ตาม pan ขณะพิมพ์ — ชีท (flex-end) ยึดขอบล่าง overlay จึงชิดขอบคีย์บอร์ดพอดี แผงสีเทาหาย และคงจุดหมาย v56 (ปุ่มยกเลิก/บันทึกไม่โดนคีย์บอร์ดบัง) · --kb-h ยังคำนวณไว้สำหรับ branch scrollIntoView เดิม · node --check PASS · id ตรง HEAD · playwright 390px ฉีด visualViewport จำลอง: คีย์บอร์ดขึ้น (578px, pan 266px) → overlay 266..844 ชีทล่าง = 844 = ขอบคีย์บอร์ด ช่องว่างใต้ชีท 0px · pan (offsetTop 200) → ตาม 200..778 ชิดตลอด · ปิดคีย์บอร์ด → กลับ 0..844 · pageerror 0 · bump v138→v139 ครบ 4 จุด · สคริปต์ scripts/v139_overlay_keyboard.py (assert ทุกจุด) · รอบก่อนหน้า: **v138 = ฟอร์มบันทึกงานกระชับ ลดการเลื่อน 3 จุด**''',
    'H3 สรุปรอบล่าสุด')

rep('- ยืนยันบน production แล้ว (อ่านอย่างเดียว): v138 =',
    '- ยืนยันบน production แล้ว (อ่านอย่างเดียว): v139 = APP_VERSION v139 + sw fixpro-v139 + manifest?v=139 + โค้ด fitOpenOverlays/scroller listener ×1 + กฎเก่า margin-bottom:var(--kb-h) = 0 · v138 =',
    'H4 ยืนยัน production')

if fail:
    print('!!! ASSERT FAILED — ไม่เขียนไฟล์:')
    for f in fail:
        print('  -', f)
    sys.exit(1)

p.write_text(t, encoding='utf-8')
print('HANDOFF อัปเดต 4 จุดสำเร็จ')
