# -*- coding: utf-8 -*-
"""อัปเดต HANDOFF_FIXPRO.md รอบ v145 (แก้เอกสารอย่างเดียว ไม่ต้อง bump เวอร์ชัน)"""
import io, shutil

H = '/home/z/my-project/fixpro/HANDOFF_FIXPRO.md'
shutil.copy2(H, '/home/z/my-project/backups/fixpro_v144_pre_v145/HANDOFF_v145_before.md')

s = io.open(H, encoding='utf-8').read()

old_head = 'ปรับปรุงล่าสุด: 2026-12-14 · เวอร์ชันปัจจุบันที่อยู่บน production: **v144**'
new_head = 'ปรับปรุงล่าสุด: 2026-12-16 · เวอร์ชันปัจจุบันที่อยู่บน production: **v145**'
assert s.count(old_head) == 1, f'head พบ {s.count(old_head)}'
s = s.replace(old_head, new_head, 1)

old_b = '- **งานถึง v144 เสร็จหมดแล้ว ไม่มีงานค้าง** — เวอร์ชันถัดไปที่ต้อง bump คือ **v145**'
assert s.count(old_b) == 1, f'bullet พบ {s.count(old_b)}'
v145_entry = (
    '- สรุปรอบล่าสุด: **v145 = Aurora Glass Desktop — glassmorphism เฉพาะ desktop ≥1024px มือถือ 0% กระทบ** — ที่มา: เจ้าของร้านขอเองในแชท '
    '"ใช้สไตล์กระจกเฉพาะ desktop layout แล้วมือถือคงสไตล์เดิมไว้" = เงื่อนไขยกเว้นกฎเหล็ก v109 ("ห้ามทำ glass เว้นแต่เจ้าของขอเองชัดๆ ในข้อความใหม่") ถือครบ '
    '— ตัวเลือกที่เจ้าของเลือกจากแชท: B โครงใหม่ทั้งหมด / B1 เมนูลอยกระจกแนวตั้งซ้าย / D3 โทนพื้น aurora (นาวีหมึกเข้ม → เทอร์ควอยซ์เทา + แสงฟ้า/เขียวน้ำทะเล/ม่วง/ชมพูจาง) / '
    'B ขยับช้าๆ นุ่มนวล (aurora 2 ชั้น 46s/68s ease-in-out alternate, reduced-motion ปิดให้) — โค้ดทั้งหมดอยู่ <style id="glass-style-v145"> ก่อน </head> '
    '(บล็อกเดียว ทุกกฎใน @media(min-width:1024px) มือถือไม่เห็นแม้บรรทัดเดียว): (1) override ตัวแปรแก้วบน body (--surface ขาวโปร่ง .62 · --border ขาว · --radius 16 · เงาโทนนาวี · '
    'text2 #3E4A57 / text3 #6B7787 เข้มขึ้นให้อ่านชัดบนแก้ว) (2) พื้นจอไล่นาวีเข้ม→เทอร์ควอยซ์ + aurora body::before/::after (z -2/-1, fixed, violet/ชมพู/ฟ้าน้ำแข็ง + เขียวน้ำทะเล/cyan/ฟ้า) '
    '(3) แถบหัวลอย (margin 10/14 · radius 16 · เบลอ 20) (4) เมนูลอยกระจกซ้าย (margin 12/14 · radius 18 · เบลอ 22 — การ์ดใน v111 โปร่งไป เหลือพาเนลแก้วใบเดียว, ยุบเมนู v85 ยังทำงาน) '
    '(5) การ์ด/โมดัล/ตาราง/ช่องค้นหา/tabs เบลอ 16 (ช่องล็อกโปร่งไม่มีกรอบคงมาตรฐาน v43 · fc-cost แดงคงเดิม · ระบบสีหน้าที่ v136 ไม่แตะ: slate ปุ่ม/active, เขียวเงิน, ส้ม FAB) '
    '(6) แถวหัวเรื่อง sticky หน้าแรก/รายงาน/ตั้งค่า (กฎ v71 พื้น --bg = เคยเห็นเป็นกล่องเทาบนพื้นเข้ม) เปลี่ยนเป็นแถบแก้วเบลอ 16 + หน้าแรกยืดเต็มแถว (grid-column 1/-1) '
    '(7) หัวเรื่องบนแถบแก้ว = ตัวเข้ม #263238 (หน้าแรก/รายงาน/ตั้งค่า) ส่วนหัวเรื่องลูกค้า/งาน/แจ้งเตือนบนพื้น aurora = ตัวขาวมีเงา (8) บรรทัด About ท้ายตั้งค่าขาวจาง (:has(#app-version)) '
    '— สคริปต์ scripts/v145_desktop_glass_aurora.py (แทรกบล็อก + bump 4 จุด + backup) · v145b_fix.py (แถบแก้วหัวเรื่อง + text2/3 + เมนูทึบขึ้น + About) · v145c_text.py (สีหัวเรื่อง) '
    '— ทดสอบ: node --check inline 2 block 0 fail · pageerror/console.error = 0 ทุกเคส (มือถือ/เดสก์ท็อป/dark) · fingerprint computed มือถือ 390 (body/card/nav/header/stat/modal/input) v144 = v145 เหมือน 100% · '
    'pixel-diff มือถือ 6 หน้าเหมือนทุกหน้า (ต่างเฉพาะ canvas กราฟรายงาน ซึ่ง v144 เทียบตัวเองก็ต่างเท่ากัน = render nondeterminism ไม่เกี่ยว CSS) · เดสก์ท็อป 1440 ตรวจภาพครบ: '
    'หน้าแรก/ลูกค้า/งาน/แจ้งเตือน(สี)/รายงาน/ตั้งค่า + dark + เมนูยุบ + โมดัลบันทึกงาน (net-zero เปิด→ปิดทันที ไม่บันทึก) — ยืนยัน production แล้ว (อ่านอย่างเดียว): APP_VERSION v145 + '
    'sw fixpro-v145 + manifest?v=145 + glass-style-v145 ×1 / เครื่องหมาย v144 ×0 · ระวังไว้: แถวหัวเรื่อง 3 หน้าใช้ :has() (Chrome/Edge/Safari ใหม่รองรับ — เบราว์เซอร์เก่ามากแถบหลังเป็นสีแก้วแต่ About คงสีเดิม ไม่พังงาน)\n'
) + old_b.replace('v144 เสร็จหมดแล้ว', 'v145 เสร็จหมดแล้ว').replace('คือ **v145**', 'คือ **v146**')
s = s.replace(old_b, v145_entry, 1)

io.open(H, 'w', encoding='utf-8').write(s)
chk = io.open(H, encoding='utf-8').read()
assert 'production: **v145**' in chk and 'Aurora Glass Desktop' in chk and 'คือ **v146**' in chk
print('OK: HANDOFF อัปเดตรอบ v145')
