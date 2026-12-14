#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""อัปเดต HANDOFF_FIXPRO.md หลัง v144 ขึ้น production — แก้ 4 จุด assert ครบก่อนเขียน"""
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

rep('> ปรับปรุงล่าสุด: 2026-12-14 · เวอร์ชันปัจจุบันที่อยู่บน production: **v143** (ยืนยันขึ้นจริงแล้ว — สถานะปิดงานรอบล่าสุดอยู่ข้อ 0.1)',
    '> ปรับปรุงล่าสุด: 2026-12-14 · เวอร์ชันปัจจุบันที่อยู่บน production: **v144** (ยืนยันขึ้นจริงแล้ว — สถานะปิดงานรอบล่าสุดอยู่ข้อ 0.1)',
    'H1 บรรทัดเวอร์ชัน')

rep('- **งานถึง v143 เสร็จหมดแล้ว ไม่มีงานค้าง** — เวอร์ชันถัดไปที่ต้อง bump คือ **v144**',
    '- **งานถึง v144 เสร็จหมดแล้ว ไม่มีงานค้าง** — เวอร์ชันถัดไปที่ต้อง bump คือ **v145**',
    'H2 สถานะงาน+เวอร์ชันถัดไป')

rep('- สรุปรอบล่าสุด: **v143 = ชื่อลูกค้าไม่มีกรอบ + ปุ่ม + เพิ่มประเภทงานจากฟอร์ม**',
    '''- สรุปรอบล่าสุด: **v144 = แก้กรอบโผล่ตอนกดชื่อลูกค้าในฟอร์มงาน** — ที่มา: เจ้าของร้าน "กดที่ชื่อลูกค้า มีกรอบขึ้นไม่เอาแบบนี้ แสดงแค่ชื่อก็พอ" — สาเหตุ: .form-control:focus (L137 + mobile L944) วาด box-shadow วงรอบตอนช่อง readonly ถูกแตะ (inline v143 ทับ border/พื้นแล้วแต่ไม่ได้ทับ box-shadow) — แก้ 2 ทางซ้อน: เพิ่ม box-shadow:none;outline:none ใน inline style (inline ชนะ :focus ไม่มี !important — ตรวจแล้ว) + onfocus="this.blur()" ให้ช่องโฟกัสไม่ได้เลย — เฉพาะช่องนี้ ไม่แตะ .form-control:focus กลาง (ช่องอื่นมีขอบเข้มตอนพิมพ์ตามเดิม) · script assert 5 จุด · node --check PASS · id ตรง HEAD · playwright: focus บังคับ → blur ทำงาน + computed boxShadow none/outline 0/border 0/พื้นโปร่ง ทั้งโฟกัสและปกติ · pageerror 0 · bump v143→v144 ครบ 4 จุด · สคริปต์ scripts/v144_customer_no_focus.py · รอบก่อนหน้า: **v143 = ชื่อลูกค้าไม่มีกรอบ + ปุ่ม + เพิ่มประเภทงานจากฟอร์ม**''',
    'H3 สรุปรอบล่าสุด')

rep('- ยืนยันบน production แล้ว (อ่านอย่างเดียว): v143 =',
    '- ยืนยันบน production แล้ว (อ่านอย่างเดียว): v144 = APP_VERSION v144 + sw fixpro-v144 + manifest?v=144 + ช่องชื่อลูกค้า onfocus blur + box-shadow:none;outline:none ×1 / attribute เดิม ×0 · v143 =',
    'H4 ยืนยัน production')

if fail:
    print('!!! ASSERT FAILED — ไม่เขียนไฟล์:')
    for f in fail:
        print('  -', f)
    sys.exit(1)

p.write_text(t, encoding='utf-8')
print('HANDOFF อัปเดต 4 จุดสำเร็จ')
