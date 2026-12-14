#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""อัปเดต HANDOFF_FIXPRO.md หลัง v140 ขึ้น production — แก้ 4 จุด assert ครบก่อนเขียน"""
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

rep('> ปรับปรุงล่าสุด: 2026-12-14 · เวอร์ชันปัจจุบันที่อยู่บน production: **v139** (ยืนยันขึ้นจริงแล้ว — สถานะปิดงานรอบล่าสุดอยู่ข้อ 0.1)',
    '> ปรับปรุงล่าสุด: 2026-12-14 · เวอร์ชันปัจจุบันที่อยู่บน production: **v140** (ยืนยันขึ้นจริงแล้ว — สถานะปิดงานรอบล่าสุดอยู่ข้อ 0.1)',
    'H1 บรรทัดเวอร์ชัน')

rep('- **งานถึง v139 เสร็จหมดแล้ว ไม่มีงานค้าง** — เวอร์ชันถัดไปที่ต้อง bump คือ **v140**',
    '- **งานถึง v140 เสร็จหมดแล้ว ไม่มีงานค้าง** — เวอร์ชันถัดไปที่ต้อง bump คือ **v141**',
    'H2 สถานะงาน+เวอร์ชันถัดไป')

rep('- สรุปรอบล่าสุด: **v139 = ลบแผงสีเทาที่บังจอเวลาพิมพ์ในฟอร์ม**',
    '''- สรุปรอบล่าสุด: **v140 = ตัด "เช่น ..." ออกจากช่องแนะนำกรอก (placeholder) ทุกจุดในแอป** — ที่มา: เจ้าของร้าน "ในช่องแนะนำกรอก ไม่ต้องมี เช่น..." — grep ครบ 5 ช่อง (ไม่มี placeholder แบบสร้างใน JS): cust-mapurl → "วางลิงก์ที่แชร์จาก Google Maps" · job-brand → "ยี่ห้อ" · job-model → "รุ่น" · job-symptom → "อาการเสียที่ลูกค้าแจ้ง" · job-parts-name → "อะไหล่อะไร" (ช่อง รายละเอียด "รายละเอียด วิธีซ่อม อะไหล่..." ไม่มีคำว่า เช่น ไม่แตะ) · id ทุกช่องคงเดิม · node --check PASS · id ตรง HEAD · regex placeholder=*เช่น = 0 · playwright 390px อ่าน placeholder จริง 31 ช่อง ไม่เหลือ เช่น pageerror 0 · bump v139→v140 ครบ 4 จุด · สคริปต์ scripts/v140_hint_no_example.py (assert ทุกจุด) · รอบก่อนหน้า: **v139 = ลบแผงสีเทาที่บังจอเวลาพิมพ์ในฟอร์ม**''',
    'H3 สรุปรอบล่าสุด')

rep('- ยืนยันบน production แล้ว (อ่านอย่างเดียว): v139 =',
    '- ยืนยันบน production แล้ว (อ่านอย่างเดียว): v140 = APP_VERSION v140 + sw fixpro-v140 + manifest?v=140 + placeholder ใหม่ 5 ช่อง ×1 (ยี่ห้อ/รุ่น/อาการเสียที่ลูกค้าแจ้ง/อะไหล่อะไร/วางลิงก์ที่แชร์จาก Google Maps) + regex placeholder=*เช่น = 0 · v139 =',
    'H4 ยืนยัน production')

if fail:
    print('!!! ASSERT FAILED — ไม่เขียนไฟล์:')
    for f in fail:
        print('  -', f)
    sys.exit(1)

p.write_text(t, encoding='utf-8')
print('HANDOFF อัปเดต 4 จุดสำเร็จ')
