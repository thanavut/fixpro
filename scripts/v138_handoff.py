#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""อัปเดต HANDOFF_FIXPRO.md หลัง v138 ขึ้น production — แก้ 4 จุด assert ครบก่อนเขียน"""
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

rep('> ปรับปรุงล่าสุด: 2026-12-14 · เวอร์ชันปัจจุบันที่อยู่บน production: **v137** (ยืนยันขึ้นจริงแล้ว — สถานะปิดงานรอบล่าสุดอยู่ข้อ 0.1)',
    '> ปรับปรุงล่าสุด: 2026-12-14 · เวอร์ชันปัจจุบันที่อยู่บน production: **v138** (ยืนยันขึ้นจริงแล้ว — สถานะปิดงานรอบล่าสุดอยู่ข้อ 0.1)',
    'H1 บรรทัดเวอร์ชัน')

rep('- **งานถึง v137 เสร็จหมดแล้ว ไม่มีงานค้าง** — เวอร์ชันถัดไปที่ต้อง bump คือ **v138**',
    '- **งานถึง v138 เสร็จหมดแล้ว ไม่มีงานค้าง** — เวอร์ชันถัดไปที่ต้อง bump คือ **v139**',
    'H2 สถานะงาน+เวอร์ชันถัดไป')

rep('- สรุปรอบล่าสุด: **v137 = ใบเสร็จภาพ (PNG) ที่ส่งทาง LINE ขึ้นบรรทัด "รายละเอียด" ตรงกับที่แสดงในแอปทุกบรรทัด**',
    '''- สรุปรอบล่าสุด: **v138 = ฟอร์มบันทึกงานกระชับ ลดการเลื่อน 3 จุด** — ที่มา: เจ้าของร้าน + ภาพจริงฟอร์ม (21:16) — (1) ลบป้าย "📦 ค่าอะไหล่ (รวมในยอดเก็บเงิน) · 🏷️ ต้นทุน (ร้านซื้อมา)" ตามคำสั่ง "ลบคำนี้ออก" (3 ช่อง placeholder บอกตัวเองครบ) (2) ปุ่มสถานะ 4 ปุ่ม บีบแถวเดียวตามคำสั่ง "ปุ่มสถานะ บีบให้อยู่แถวเดียวกัน": gap 6→4 + padding 6x12→5x8 + ฟอนต์ 11→10.5 + container nowrap+overflow-x:auto (จอแคบเลื่อนในแถวได้ ไม่ตกบรรทัด) (3) ย้ายป้ายเข้า placeholder ตามคำสั่ง "คำว่ายี่ห้อ,รุ่น ย้ายเข้าไปอยู่ในช่อง แทนคำแนะนำ เช่น Panasonic, ช่องรุ่นด้วย อาการเสีย กับ รายละเอียดก็เช่นกัน จะได้ไม่ต้องเลื่อนมากไป": ลบ label 4 แถว → placeholder "ยี่ห้อ เช่น Panasonic"/"รุ่น เช่น DH-6NS1"/"อาการเสียที่ลูกค้าแจ้ง เช่น แอร์ไม่เย็น"/"รายละเอียด วิธีซ่อม อะไหล่..." — ฟอร์มสั้นลง ~4 บรรทัด · id ทุกช่องคงเดิม saveJob/openEditJob/resetJobModal/updateJobTotalPreview ไม่แตะ · node --check PASS · id ตรง HEAD · playwright 390+360px: 4 ปุ่ม offsetTop เดียว (แถวเดียวจริง) scrollWidth==clientWidth ทั้ง 2 จอ pageOverflow 0 pageerror 0 · screenshot ตรวจสายตาผ่าน · bump v137→v138 ครบ 4 จุด · สคริปต์ scripts/v138_compact_form.py (assert 13 จุด) · รอบก่อนหน้า: **v137 = ใบเสร็จภาพ (PNG) ที่ส่งทาง LINE ขึ้นบรรทัด "รายละเอียด" ตรงกับที่แสดงในแอปทุกบรรทัด**''',
    'H3 สรุปรอบล่าสุด')

rep('- ยืนยันบน production แล้ว (อ่านอย่างเดียว): v137 =',
    '- ยืนยันบน production แล้ว (อ่านอย่างเดียว): v138 = APP_VERSION v138 + sw fixpro-v138 + manifest?v=138 + placeholder ยี่ห้อ/อาการเสียใหม่ ×1 + ปุ่มสถานะบีบ ×4 + nowrap container ×1 + ป้ายอะไหล่·ต้นทุนหายจาก prod (เหลือแต่ HTML comment ประวัติ v138) · v137 =',
    'H4 ยืนยัน production')

if fail:
    print('!!! ASSERT FAILED — ไม่เขียนไฟล์:')
    for f in fail:
        print('  -', f)
    sys.exit(1)

p.write_text(t, encoding='utf-8')
print('HANDOFF อัปเดต 4 จุดสำเร็จ')
