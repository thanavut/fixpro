#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""อัปเดต HANDOFF_FIXPRO.md หลัง v136 ขึ้น production แล้ว — แก้ 4 จุด assert ครบก่อนเขียน"""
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

rep('> ปรับปรุงล่าสุด: 2026-12-13 · เวอร์ชันปัจจุบันที่อยู่บน production: **v135** (ยืนยันขึ้นจริงแล้ว — สถานะปิดงานรอบล่าสุดอยู่ข้อ 0.1)',
    '> ปรับปรุงล่าสุด: 2026-12-13 · เวอร์ชันปัจจุบันที่อยู่บน production: **v136** (ยืนยันขึ้นจริงแล้ว — สถานะปิดงานรอบล่าสุดอยู่ข้อ 0.1)',
    'H1 บรรทัดเวอร์ชัน')

rep('- **งานถึง v135 เสร็จหมดแล้ว ไม่มีงานค้าง** — เวอร์ชันถัดไปที่ต้อง bump คือ **v136**',
    '- **งานถึง v136 เสร็จหมดแล้ว ไม่มีงานค้าง** — เวอร์ชันถัดไปที่ต้อง bump คือ **v137**',
    'H2 สถานะงาน+เวอร์ชันถัดไป')

rep('- ระบบสีปัจจุบัน (v135 = "ไล่ระดับสีตามการใช้งาน"): **ส้มแบรนด์ --primary #E64A19** = เฉพาะปุ่มกด/active/โฟกัส/ใบเสร็จ/theme-color (ตรงไอคอนแอป #FF7043)',
    '- ระบบสีปัจจุบัน (v136 = "ลดส้มอีกชั้น"): **เทาน้ำเงิน slate --primary #37474F** = ปุ่มกด/active/โฟกัส (ขาวบนสีนี้ 9.6:1) · **ส้ม #FF7043 เหลือเฉพาะ FAB + ชิปแบรนด์หัวเมนู + ไอคอนแอป** (theme-color เป็นขาวแล้ว) · **ห้ามย้อมสีใดทั้งแอปด้วยสีเดียวอีก** (เจ้าของร้านติด 3 รอบต่อกัน: เขียวล้วน→ส้มล้วน→ส้มเกิน) — ทุกครั้งต้องแยกสีตามหน้าที่',
    'H3 ระบบสีปัจจุบัน')

rep('- สรุปรอบล่าสุด: **v135 = แยกสีตามหน้าที่การใช้งาน ลดส้มล้วน-ไม่ฉูดฉาด** — ที่มา: เจ้าของร้าน "มีแต่สีส้มเกินไป',
    '''- สรุปรอบล่าสุด: **v136 = ลดสีส้มลงอีกชั้น — --primary เทาน้ำเงิน slate #37474F ส้มใน UI เหลือจุดเดียวคือ FAB** — ที่มา: เจ้าของร้าน "ทำไมมีแต่สีส้ม ลดสีส้มลงอีก" (ต่อจาก v135 ที่แยกสีตามหน้าที่แล้วยังเหลือส้มเยอะ: ปุ่มหลัก/FAB/เมนู/โฟกัส/การ์ดงานค้าง/theme-color) — (1) token :root: --primary #E64A19→#37474F (Blue Gray 800 ขาวบนสีนี้ 9.6:1) · --primary-l→#546E7A · --primary-d→#263238 · --primary-bg→#ECEFF1 + dark mode ยกโทน #455A64/#607D8B/#263238 + token ใหม่ --success-bg (#E8F5E9/#1B2E1C) — เปลี่ยนที่ token = ปุ่มหลัก/เมนู active/focus ring/type-card/photo/map-btn ย้าย slate อัตโนมัติ — (2) เงา rgba(230,74,25,*)→rgba(55,71,79,*) 15 จุด เว้น FAB shadow+pulse+ชิปแบรนด์ — (3) FAB hardcode gradient #FF7043→#E64A19 = ส้มจุดเดียวใน UI — (4) การ์ด "งานค้าง" (.orange) ส้ม→slate มือถือ+เดสก์ท็อป + v-orange → slate (แดชบอร์ด เขียว/เทา/ฟ้า/เหลือง) — (5) กล่องเงิน job-total-preview + ji-subtotal → var(--success-bg)/var(--success) — (6) ใบเสร็จภาพ: ชื่อร้าน BRAND slate + ยอดเงิน GREEN เขียว (แยก const) — (7) aurora ถอดส้ม→rgba(84,110,122,0.06/0.08) — (8) theme-color meta+manifest → #FFFFFF (header ขาว) — (9) ไอคอนแอป 5 ไฟล์คงส้มมินิมอล v132 เดิม — id/JS ไม่แตะ (node --check PASS 3 ไฟล์ · id set ตรง HEAD) — ทดสอบ localhost บล็อกเครือข่าย: boot primary #37474F + FAB ส้มจริง + ปุ่มบันทึก slate + กล่องยอดเขียว #E8F5E9 + pageerror 0 + screenshot 3 หน้า ส้มเหลือจุดเดียว FAB · bump v135→v136 ครบ 4 จุด · สคริปต์ scripts/v136_reduce_orange.py (assert ทุกจุด — จับคลาด 2 ครั้งก่อนเขียนไฟล์ แก้ตัวนับแล้วผ่าน 45 จุด) · รอบก่อนหน้า: **v135 = แยกสีตามหน้าที่การใช้งาน ลดส้มล้วน-ไม่ฉูดฉาด** — ที่มา: เจ้าของร้าน "มีแต่สีส้มเกินไป''',
    'H4 สรุปรอบล่าสุด')

rep('- ยืนยันบน production แล้ว (อ่านอย่างเดียว): v135 =',
    '''- ยืนยันบน production แล้ว (อ่านอย่างเดียว): v136 = APP_VERSION v136 + sw fixpro-v136 + manifest?v=136 + --primary #37474F + FAB gradient ส้ม ×1 (จุดเดียว) + theme-color #FFFFFF + นับจริงบน prod HTML: rgba(230,74,25 = 6 (FAB+pulse+ชิปแบรนด์) / rgba(55,71,79 = 15 + manifest theme_color #FFFFFF · v135 =''',
    'H5 ยืนยัน production')

if fail:
    print('!!! ASSERT FAILED — ไม่เขียนไฟล์:')
    for f in fail:
        print('  -', f)
    sys.exit(1)

p.write_text(t, encoding='utf-8')
print('HANDOFF อัปเดต 5 จุดสำเร็จ')
