#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""อัปเดต HANDOFF_FIXPRO.md หลัง v137 ขึ้น production — แก้ 4 จุด assert ครบก่อนเขียน"""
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

rep('> ปรับปรุงล่าสุด: 2026-12-13 · เวอร์ชันปัจจุบันที่อยู่บน production: **v136** (ยืนยันขึ้นจริงแล้ว — สถานะปิดงานรอบล่าสุดอยู่ข้อ 0.1)',
    '> ปรับปรุงล่าสุด: 2026-12-14 · เวอร์ชันปัจจุบันที่อยู่บน production: **v137** (ยืนยันขึ้นจริงแล้ว — สถานะปิดงานรอบล่าสุดอยู่ข้อ 0.1)',
    'H1 บรรทัดเวอร์ชัน')

rep('- **งานถึง v136 เสร็จหมดแล้ว ไม่มีงานค้าง** — เวอร์ชันถัดไปที่ต้อง bump คือ **v137**',
    '- **งานถึง v137 เสร็จหมดแล้ว ไม่มีงานค้าง** — เวอร์ชันถัดไปที่ต้อง bump คือ **v138**',
    'H2 สถานะงาน+เวอร์ชันถัดไป')

rep('- สรุปรอบล่าสุด: **v136 = ลดสีส้มลงอีกชั้น — --primary เทาน้ำเงิน slate #37474F ส้มใน UI เหลือจุดเดียวคือ FAB**',
    '''- สรุปรอบล่าสุด: **v137 = ใบเสร็จภาพ (PNG) ที่ส่งทาง LINE ขึ้นบรรทัด "รายละเอียด" ตรงกับที่แสดงในแอปทุกบรรทัด** — ที่มา: เจ้าของร้าน "ใบเสร็จที่ส่งทางไลน์ แต่ละบรรทัดต้องเหมือนแสดงในแอป (เราเคยแก้ไปแล้ว)" + ภาพจริง 2 ใบ (ในแอป openReceipt white-space:pre-line แสดง 6 บรรทัด ✓ · LINE ข้อความ buildLineReceiptText push ข้อความดิบ ✓ แก้ไปแล้วรอบ v64 · แต่ภาพ PNG receiptImageCanvas ปุ่ม "ส่งภาพ"/share→LINE พับเป็นย่อหน้าไหล เครื่องหมาย - ไปกลางประโยค) — ต้นตอ: wrapText ใน receiptImageCanvas จบย่อหน้าแล้วไม่ flush cur → ท้ายบรรทัดค้างของย่อหน้าก่อนหน้าเชื่อมหัวย่อหน้าถัดไป \n ที่พิมพ์จึงหายทั้งหมดในภาพ — แก้: flush { lines.push(cur); cur=''; } ปิดท้ายทุกย่อหน้า + บรรทัดว่าง push('') เทียบเท่า white-space:pre-line ของแอป (ผลพลอยได้: row() ค่าหลายย่อหน้า เช่น อาการเสียที่มี \n ก็ขึ้นบรรทัดถูกต้อง) — ทดสอบ: node --check PASS · id ตรง HEAD · สร้าง PNG จริงจาก receiptImageCanvas ด้วยข้อมูลชุดเดียวกับภาพจริงเจ้าของร้าน (น้ำมั่ว/0979387849/ระบบน้ำ/14 ธ.ค. 2569/1,000 ฿) pageerror 0 → รายละเอียด 6 บรรทัดตรงแอปทุกบรรทัด · bump v136→v137 ครบ 4 จุด · สคริปต์ scripts/v137_receipt_lines.py (assert ทุกจุด) · รอบก่อนหน้า: **v136 = ลดสีส้มลงอีกชั้น — --primary เทาน้ำเงิน slate #37474F ส้มใน UI เหลือจุดเดียวคือ FAB**''',
    'H3 สรุปรอบล่าสุด')

rep('- ยืนยันบน production แล้ว (อ่านอย่างเดียว): v136 =',
    '- ยืนยันบน production แล้ว (อ่านอย่างเดียว): v137 = APP_VERSION v137 + sw fixpro-v137 + manifest?v=137 + โค้ด flush ย่อหน้า "v137: ปิดท้ายย่อหน้า" ×1 + โค้ดเก่า "if (cur) lines.push(cur);" = 0 · v136 =',
    'H4 ยืนยัน production')

if fail:
    print('!!! ASSERT FAILED — ไม่เขียนไฟล์:')
    for f in fail:
        print('  -', f)
    sys.exit(1)

p.write_text(t, encoding='utf-8')
print('HANDOFF อัปเดต 4 จุดสำเร็จ')
