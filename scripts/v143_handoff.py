#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""อัปเดต HANDOFF_FIXPRO.md หลัง v143 ขึ้น production — แก้ 4 จุด assert ครบก่อนเขียน"""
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

rep('> ปรับปรุงล่าสุด: 2026-12-14 · เวอร์ชันปัจจุบันที่อยู่บน production: **v142** (ยืนยันขึ้นจริงแล้ว — สถานะปิดงานรอบล่าสุดอยู่ข้อ 0.1)',
    '> ปรับปรุงล่าสุด: 2026-12-14 · เวอร์ชันปัจจุบันที่อยู่บน production: **v143** (ยืนยันขึ้นจริงแล้ว — สถานะปิดงานรอบล่าสุดอยู่ข้อ 0.1)',
    'H1 บรรทัดเวอร์ชัน')

rep('- **งานถึง v142 เสร็จหมดแล้ว ไม่มีงานค้าง** — เวอร์ชันถัดไปที่ต้อง bump คือ **v143**',
    '- **งานถึง v143 เสร็จหมดแล้ว ไม่มีงานค้าง** — เวอร์ชันถัดไปที่ต้อง bump คือ **v144**',
    'H2 สถานะงาน+เวอร์ชันถัดไป')

rep('- สรุปรอบล่าสุด: **v142 = ทำสไตล์สะอาดต่ออีก 9 ป้าย ทั้งฟอร์มงาน/ตั้งค่าร้าน/modal ประเภทงาน**',
    '''- สรุปรอบล่าสุด: **v143 = ชื่อลูกค้าไม่มีกรอบ + ปุ่ม + เพิ่มประเภทงานจากฟอร์ม** — ที่มา: เจ้าของร้าน "ชื่อลูกค้าในหน้านี้แก้ไขไม่ได้ไม่จำเป็นต้องมีกรอบ แค่แสดงชื่อก็พอ / เพิ่มปุ่ม + เพื่อเพิ่มประเภทงานได้ทันทีจากหน้านี้" + ภาพจริง 22:34 — R1: job-customer-name ถอนกรอบ/พื้น inline style (border:none;background:transparent;padding:2px 0;font-size:15px;font-weight:700) ยัง readonly จากปุ่มเลือกลูกค้า placeholder ลูกค้า เดิม — R2: renderTypeSelector ต่อท้าย chips ด้วยปุ่ม .jt-add "+ เพิ่ม" (CSS เดิมในแอป) เรียก openAddJobType() เดิม — บันทึก → saveJobTypesList → applyJobTypes → renderTypeSelector chips รีเฟรชเอง ปุ่มติดมาทุกครั้งที่เรนเดอร์ — id/logic อื่นไม่แตะ · node --check PASS · id ตรง HEAD · script assert 6 จุด · playwright 390px: ชื่อลูกค้า computed border 0px/พื้นโปร่ง/bold 15px · กด + → modal "เพิ่มประเภทงาน" → saveJobTypeEditor → chip ใหม่โผล่ทันที ปุ่ม + ยังอยู่ modal ปิด · screenshot ยืนยัน · pageerror 0 · bump v142→v143 ครบ 4 จุด · สคริปต์ scripts/v143_customer_plain_addtype.py · รอบก่อนหน้า: **v142 = ทำสไตล์สะอาดต่ออีก 9 ป้าย ทั้งฟอร์มงาน/ตั้งค่าร้าน/modal ประเภทงาน**''',
    'H3 สรุปรอบล่าสุด')

rep('- ยืนยันบน production แล้ว (อ่านอย่างเดียว): v142 =',
    '- ยืนยันบน production แล้ว (อ่านอย่างเดียว): v143 = APP_VERSION v143 + sw fixpro-v143 + manifest?v=143 + job-customer-name กรอบถอนแล้ว (style border:none ×1 / เดิม ×0) + ปุ่ม + เพิ่มประเภทงานใน chips ×1 · v142 =',
    'H4 ยืนยัน production')

if fail:
    print('!!! ASSERT FAILED — ไม่เขียนไฟล์:')
    for f in fail:
        print('  -', f)
    sys.exit(1)

p.write_text(t, encoding='utf-8')
print('HANDOFF อัปเดต 4 จุดสำเร็จ')
