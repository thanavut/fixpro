#!/usr/bin/env python3
"""v134: เปลี่ยนโทนสีทั้งแอปจากเฉดเขียว → ส้ม Deep Orange (anchor #FF7043 = สีไอคอน v132/--accent เดิม)
- แทนเฉพาะค่าสี ไม่แตะ id/class/JS logic (ยกเว้นเปลี่ยนชื่อ const GREEN→BRAND ในฟังก์ชันใบเสร็จภาพ 3 token)
- bump เวอร์ชัน 4 จุด: sw CACHE / APP_VERSION / manifest?v= (index.html) / manifest?v= (sw.js)
- ทุกการแทนมี assert จำนวนครั้งก่อนเขียน = ไฟล์ไม่มีทางเสียหายเมื่อจำนวนคลาด"""
import re, pathlib, sys

D = pathlib.Path('/home/z/my-project/scripts/v134')
idx_p = D / 'index.html'
sw_p = D / 'sw.js'
mf_p = D / 'manifest.webmanifest'

idx = idx_p.read_text(encoding='utf-8')
sw = sw_p.read_text(encoding='utf-8')
mf = mf_p.read_text(encoding='utf-8')

fail = []

def rep(text, old, new, expect, label):
    n = text.count(old)
    if n != expect:
        fail.append(f'{label}: พบ {n} จุด คาด {expect} — {old[:60]!r}')
        return text, 0
    return text.replace(old, new), n

print('===== index.html =====')
total = 0

# --- (A) แทน string ยาวเฉพาะจุดก่อน (กันชนกับ map ทั่วไป) ---
# การ์ดสถิติ desktop: เขียวไล่ → ส้มเข้มไล่ (#E64A19→#BF360C) ให้ต่างชัดจากการ์ด orange เดิม (#FF7043→#FF8A65)
idx, n = rep(idx, 'linear-gradient(135deg, #43A047, #2E7D32)', 'linear-gradient(135deg, #E64A19, #BF360C)', 1, 'A1 stat-card.green gradient')
total += n

# --- (B) map สีทั่วไป ---
MAP = [
    ('#2E7D32', '#E64A19', 5, 'B1 2E7D32 (หลังหัก 1 จุดที่ A1 กินไปแล้ว: meta+--primary+--success+chart+TCOLS)'),
    ('#43A047', '#FF7043', 1, 'B2 43A047 --primary-l'),
    ('#1B5E20', '#BF360C', 1, 'B3 1B5E20 --primary-d'),
    ('#E8F5E9', '#FBE9E7', 1, 'B4 E8F5E9 --primary-bg'),
    ('#1B2E1C', '#2E1B12', 1, 'B5 dark --primary-bg'),
    ('#10b981', '#FF7043', 1, 'B6 emerald job-complete'),
    ('#059669', '#E64A19', 1, 'B7 emerald 2'),
    ('rgba(16,185,129', 'rgba(230,74,25', 1, 'B8 เงา emerald'),
    ('rgba(46,125,50', 'rgba(230,74,25', 26, 'B9 rgba primary เขียว ทุก alpha'),
    ('rgba(67,160,71', 'rgba(255,112,67', 2, 'B10 rgba 67,160,71'),
    ('rgba(27,94,32', 'rgba(191,54,12', 1, 'B11 rgba 27,94,32'),
    ('#EAF3EB', '#FBE9E7', 1, 'B12 hover จางเขียว'),
    ('#1F2B21', '#2E1B12', 1, 'B13 dark hover เขียว'),
    ('#06C755', '#FF7043', 2, 'B14 LINE ไล่+ไอคอน'),
    ('#04AC4A', '#E64A19', 1, 'B15 LINE ไล่ปลาย'),
    ('rgba(6,199,85', 'rgba(230,74,25', 2, 'B16 เงา LINE'),
    ('#00b900', '#E64A19', 1, 'B17 btn-line-big'),
    ('rgba(0,185,0', 'rgba(230,74,25', 1, 'B18 เงา btn-line-big'),
    ('#217346', '#E64A19', 1, 'B19 ไอคอน Excel'),
]
for old, new, expect, label in MAP:
    idx, n = rep(idx, old, new, expect, label)
    total += n

# --- (C) ใบเสร็จภาพ: GREEN→BRAND (คง logic เดิม เปลี่ยนชื่อ+ค่า) ---
idx, n = rep(idx, "var GREEN = '#2e7d32'", "var BRAND = '#e64a19'", 1, 'C1 GREEN def')
total += n
idx, n = rep(idx, "GREEN, 'center'", "BRAND, 'center'", 1, 'C2 GREEN center')
total += n
idx, n = rep(idx, "GREEN, 'right'", "BRAND, 'right'", 1, 'C3 GREEN right')
total += n
# ตรวจไม่เหลือ GREEN แบบทั้งคำ (กันพลาด ref อื่น)
leftover = re.findall(r'\bGREEN\b', idx)
if leftover:
    fail.append(f'C4: เหลือ token GREEN {len(leftover)} จุด')

# --- (D) ข้อความ UI + comment ที่พูดถึงสีเขียว ---
TXT = [
    ('ไอคอนคมชัดสีเขียว', 'ไอคอนคมชัดสีส้ม', 1, 'D1 ป้ายติดตั้งแอป (UI จริง)'),
    ('พาเลตเขียว Material เดิมทั้งหมด', 'พาเลตส้มแบรนด์ใหม่ทั้งหมด (v134 ย้ายจากเขียว Material)', 1, 'D2 comment L1010'),
    ('ไอคอนแบรนด์เรืองแสงเขียวแบรนด์เดิม', 'ไอคอนแบรนด์เรืองแสงส้มแบรนด์', 1, 'D3 comment L1026'),
    ('(เขียวแบรนด์เดิม)', '(ส้มแบรนด์ v134)', 1, 'D4 comment L1037'),
    ('ไล่เฉดเขียว', 'ไล่เฉดส้ม', 2, 'D5 comment L1051+L1220'),
    ('แคปซูลเขียวไล่สี', 'แคปซูลส้มไล่สี', 1, 'D6 comment L1055'),
    ('(เขียว/ส้ม/ฟ้า/เหลือง/แดงของ v47)', '(ส้มเข้ม/ส้ม/ฟ้า/เหลือง/แดงของ v47 — v134 เขียวเดิมย้ายเป็นส้มเข้ม)', 1, 'D7 comment L1113'),
    ('glow สองชั้น (เขียวเดิม)', 'glow สองชั้น (ส้มแบรนด์)', 1, 'D8 comment L1120'),
    ('สีตอนลากเลือกข้อความ = เขียวแบรนด์เดิม', 'สีตอนลากเลือกข้อความ = ส้มแบรนด์', 1, 'D9 comment L1125'),
    ('(โทนเขียว/ฟ้าของพาเลตเดิม)', '(โทนส้ม/ฟ้าของพาเลต v134)', 1, 'D10 comment L1143'),
    ('ไฮไลต์เขียวจาง 2.4 วิ', 'ไฮไลต์ส้มจาง 2.4 วิ', 1, 'D11 comment L3095'),
]
for old, new, expect, label in TXT:
    idx, n = rep(idx, old, new, expect, label)
    total += n

# --- (E) comment ประจำ :root + bump เวอร์ชัน (4 จุด) ---
idx, n = rep(idx, ':root {\n  --primary: #E64A19;',
            ':root {\n  /* v134: ย้ายโทนแบรนด์จากเขียว Material → ส้ม Deep Orange ยึด anchor #FF7043 สีเดียวกับไอคอนแอป (v132) · --primary #E64A19 contrast ขาว 4.63:1 */\n  --primary: #E64A19;',
            1, 'E1 comment :root')
total += n

idx, n = rep(idx, "var APP_VERSION = 'v133';", "var APP_VERSION = 'v134';", 1, 'E2 APP_VERSION')
total += n
idx, n = rep(idx, 'manifest.webmanifest?v=133', 'manifest.webmanifest?v=134', 1, 'E3 manifest link (index.html)')
total += n

sw, n = rep(sw, "var CACHE = 'fixpro-v133';", "var CACHE = 'fixpro-v134';", 1, 'E4 sw CACHE')
total += n
sw, n = rep(sw, "'./manifest.webmanifest?v=133'", "'./manifest.webmanifest?v=134'", 1, 'E5 sw manifest?v')
total += n
sw, n = rep(sw, "// v130: จัดเรียงฟอร์มงานตาม workflow จริง",
            "// v134: เปลี่ยนโทนแบรนด์ทั้งแอป เขียว Material → ส้ม Deep Orange (anchor #FF7043 ตรงไอคอน v132 — ตามคำสั่งเจ้าของร้าน 'สีของทั้งแอปเปลี่ยนจากเฉดสีเขียวเป็นโทนสีให้มีความกระตือรือร้นมากกว่านี้ รวมถึง icon ด้วย') · // v130: จัดเรียงฟอร์มงานตาม workflow จริง",
            1, 'E6 sw comment v134')
total += n

mf, n = rep(mf, '"theme_color": "#2E7D32"', '"theme_color": "#E64A19"', 1, 'E7 manifest theme_color')
total += n

print(f'แทนทั้งหมด {total} จุด')
if fail:
    print('\n!!! ASSERT FAILED — ไม่เขียนไฟล์:')
    for f in fail:
        print('  -', f)
    sys.exit(1)

idx_p.write_text(idx, encoding='utf-8')
sw_p.write_text(sw, encoding='utf-8')
mf_p.write_text(mf, encoding='utf-8')
print('เขียนไฟล์สำเร็จ: index.html / sw.js / manifest.webmanifest')
