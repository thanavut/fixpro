#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v136: ลดสีส้มลงอีกชั้น ตามคำติเจ้าของร้าน "ทำไมมีแต่สีส้ม ลดสีส้มลงอีก"

หลักการ:
- --primary เทาน้ำเงิน slate #37474F (Blue Gray 800 — ขาวบนสีนี้ 9.6:1) ครอบปุ่มหลัก/เมนู active/โฟกัส/ช่องเลือกทั้งหมด (เปลี่ยนที่ token = แพร่อัตโนมัติ)
- เงา/เรืองแสง rgba(230,74,25,*) → rgba(55,71,79,*) ยกเว้น 6 จุดที่คงส้ม: FAB shadow+pulse (4) + ชิปแบรนด์หัวเมนู (1) + FAB shadow อีกจุด (1)
- ส้มใน UI เหลือจุดเดียว = FAB (ปุ่ม + กลางจอ) hardcode gradient #FF7043→#E64A19 + ชิปแบรนด์เล็กหัวเมนู + ไอคอนแอป (ไฟล์ไม่แตะ)
- การ์ดสถิติ "งานค้าง" (คลาส .orange) ส้ม → slate ทั้งมือถือ/เดสก์ท็อป + cust-stat v-orange → slate
- กล่องเงิน 2 จุดที่ยังชี้ primary (ยอดรวมเก็บเงิน/ผลรวมรายการ) → เขียว var(--success-bg)/var(--success) ตามกฎ เงิน=เขียว ของ v135 (เพิ่ม token success-bg light/dark)
- ใบเสร็จภาพ: ชื่อร้าน slate BRAND + ยอดเงินเขียว GREEN (แยก const ใหม่)
- aurora พื้นหลัง: ถอดส้มเหลือแต่เทาน้ำเงินเบา + ฟ้าเดิม
- theme-color meta + manifest: ส้ม → ขาว (แถบบนเข้ากับ header ขาว)
- bump v135→v136 ครบ 4 จุด (sw CACHE + APP_VERSION + manifest?v= index.html + manifest?v= sw.js)
- ทุกการแทน assert จำนวนก่อนเขียน — จำนวนคลาด = ไม่เขียนไฟล์"""
import pathlib, sys

D = pathlib.Path('/home/z/my-project/fixpro')
idx_p = D / 'index.html'
sw_p = D / 'sw.js'
mf_p = D / 'manifest.webmanifest'

idx = idx_p.read_text(encoding='utf-8')
sw = sw_p.read_text(encoding='utf-8')
mf = mf_p.read_text(encoding='utf-8')

fail = []
total = 0

def rep(text, old, new, expect, label):
    global total
    n = text.count(old)
    if n != expect:
        fail.append(f'{label}: พบ {n} จุด คาด {expect} — {old[:80]!r}')
        return text
    total += n
    return text.replace(old, new)

print('===== index.html =====')

# --- (1) token :root ส้ม → slate ---
idx = rep(idx, '  /* v135: ระบบสีตามหน้าที่การใช้งาน — ส้มแบรนด์ (--primary #E64A19 ตรงไอคอนแอป v132) เฉพาะปุ่มกด/active/โฟกัส/ใบเสร็จ · เขียว --success #2E7D32 = เงิน/รายได้/เสร็จ (contrast ขาว 5.13:1) · LINE/Excel ใช้แบรนด์ของตัวเอง · ที่มา: เจ้าของร้าน "มีแต่สีส้มเกินไป · เปลี่ยนเป็นไล่ระดับของแต่ละสีตามการใช้งาน · ไม่เอาสีฉูดฉาดเกินไป" */',
               '  /* v136: ลดสีส้มอีกชั้นตามคำติ "ทำไมมีแต่สีส้ม ลดสีส้มลงอีก" — --primary = เทาน้ำเงิน slate #37474F (ปุ่ม/active/โฟกัส — ตัวอักษรขาวบนสีนี้ 9.6:1) · ส้ม #FF7043 เหลือเฉพาะ FAB + ชิปแบรนด์หัวเมนู + ไอคอนแอป · เขียว --success #2E7D32 = เงิน/รายได้/เสร็จ · LINE/Excel ใช้แบรนด์ของตัวเอง · ประวัติ: v135 แยกสีตามหน้าที่ · v134 เขียว→ส้มทั้งแอป */',
               1, 'C1 comment v135→v136')
idx = rep(idx, '  --primary: #E64A19;', '  --primary: #37474F; /* v136: slate — ขาวบนสีนี้ 9.6:1 */', 1, 'C2 --primary')
idx = rep(idx, '  --primary-l: #FF7043;', '  --primary-l: #546E7A;', 1, 'C3 --primary-l')
idx = rep(idx, '  --primary-d: #BF360C;', '  --primary-d: #263238;', 1, 'C4 --primary-d')
idx = rep(idx, '  --primary-bg: #FBE9E7;', '  --primary-bg: #ECEFF1;', 1, 'C5 --primary-bg')
idx = rep(idx, '  --success: #2E7D32;', '  --success: #2E7D32;\n  --success-bg: #E8F5E9; /* v136: พื้นเขียวอ่อนกล่องเงิน/แบดจ์ (dark: #1B2E1C) */', 1, 'C6 --success-bg light')
idx = rep(idx, '  --primary-bg: #2E1B12;', '''  --primary-bg: #263238;
  --primary: #455A64; /* v136: ยกโทน slate ให้ชัดบนพื้นมืด */
  --primary-l: #607D8B;
  --primary-d: #37474F;
  --success-bg: #1B2E1C;''', 1, 'C7 dark block tokens')

# --- (2) เงา/โฟกัส/active ส้ม → slate rgba(55,71,79) (ยกเว้น FAB/pulse/ชิปแบรนด์) ---
idx = rep(idx, '.form-control:focus { border-color: var(--primary); background: var(--surface); box-shadow: 0 0 0 3px rgba(230,74,25,0.12); }',
               '.form-control:focus { border-color: var(--primary); background: var(--surface); box-shadow: 0 0 0 3px rgba(55,71,79,0.12); }', 1, 'S1 focus ช่องกรอก')
idx = rep(idx, '.btn-primary:active { box-shadow: 0 4px 12px rgba(230,74,25,0.4); }',
               '.btn-primary:active { box-shadow: 0 4px 12px rgba(55,71,79,0.4); }', 1, 'S2 btn-primary active')
idx = rep(idx, '''.map-btn-go {
  background: linear-gradient(135deg, var(--primary-l), var(--primary)); color: #fff;
  box-shadow: 0 4px 12px rgba(230,74,25,0.35);
}''', '''.map-btn-go {
  background: linear-gradient(135deg, var(--primary-l), var(--primary)); color: #fff;
  box-shadow: 0 4px 12px rgba(55,71,79,0.35);
}''', 1, 'S3 map-btn-go')
idx = rep(idx, '.search-bar:focus-within { border-color: var(--primary); box-shadow: 0 0 0 3px rgba(230,74,25,0.12); }',
               '.search-bar:focus-within { border-color: var(--primary); box-shadow: 0 0 0 3px rgba(55,71,79,0.12); }', 1, 'S4 search focus')
idx = rep(idx, '@keyframes rowFlashV82 { 0%, 45% { background: rgba(230,74,25,0.16); } 100% { background: transparent; } }',
               '@keyframes rowFlashV82 { 0%, 45% { background: rgba(55,71,79,0.14); } 100% { background: transparent; } }', 1, 'S5 rowFlash')
idx = rep(idx, '.ct-actions button:hover { border-color: var(--primary); color: var(--primary); background: #FBE9E7; }',
               '.ct-actions button:hover { border-color: var(--primary); color: var(--primary); background: var(--primary-bg); }', 1, 'S6 ct-actions hover')
idx = rep(idx, '[data-theme="dark"] .ct-actions button:hover { background: #2E1B12; }',
               '[data-theme="dark"] .ct-actions button:hover { background: var(--primary-bg); }', 1, 'S7 ct-actions dark')
idx = rep(idx, '.btn-primary:hover { transform: translateY(-1px); box-shadow: 0 4px 12px rgba(230,74,25,0.4); }',
               '.btn-primary:hover { transform: translateY(-1px); box-shadow: 0 4px 12px rgba(55,71,79,0.4); }', 1, 'S8 btn-primary hover')
idx = rep(idx, '.map-btn:hover { transform: translateY(-1px); box-shadow: 0 6px 16px rgba(230,74,25,0.3); }',
               '.map-btn:hover { transform: translateY(-1px); box-shadow: 0 6px 16px rgba(55,71,79,0.3); }', 1, 'S9 map-btn hover')
idx = rep(idx, '.form-control:focus { box-shadow: 0 0 0 2px rgba(230,74,25,0.1); }',
               '.form-control:focus { box-shadow: 0 0 0 2px rgba(55,71,79,0.1); }', 1, 'S10 focus มือถือ')
idx = rep(idx, '.btn-primary { box-shadow: 0 2px 12px rgba(230,74,25,0.32); }',
               '.btn-primary { box-shadow: 0 2px 12px rgba(55,71,79,0.30); }', 1, 'S11 btn-primary glow')
idx = rep(idx, '.mobile-nav-item.active { background: linear-gradient(90deg, rgba(230,74,25,0.16), rgba(191,54,12,0.09)); box-shadow: inset 3px 0 0 var(--primary); }',
               '.mobile-nav-item.active { background: linear-gradient(90deg, rgba(55,71,79,0.14), rgba(38,50,56,0.08)); box-shadow: inset 3px 0 0 var(--primary); }', 1, 'S12 nav active desktop')
idx = rep(idx, '.type-card.selected { box-shadow: 0 0 0 3px rgba(230,74,25,0.16); }',
               '.type-card.selected { box-shadow: 0 0 0 3px rgba(55,71,79,0.16); }', 1, 'S13 type-card ring')
idx = rep(idx, '.search-bar:focus-within { box-shadow: 0 0 0 3px rgba(230,74,25,0.14), 0 2px 10px rgba(230,74,25,0.10); }',
               '.search-bar:focus-within { box-shadow: 0 0 0 3px rgba(55,71,79,0.14), 0 2px 10px rgba(55,71,79,0.10); }', 1, 'S14 search glow desktop')
idx = rep(idx, '::selection { background: rgba(230,74,25,0.25); }',
               '::selection { background: rgba(55,71,79,0.22); }', 1, 'S15 selection')

# --- (3) FAB คงส้ม (จุดเดียวใน UI) — hardcode ก่อน token เปลี่ยน ---
idx = rep(idx, '''  background: linear-gradient(135deg, var(--primary), var(--primary-l));
  color: #fff; border-radius: 50%; border: none;''',
               '''  background: linear-gradient(135deg, #FF7043, #E64A19); /* v136: ส้มแบรนด์ — จุดเดียวที่เหลือใน UI (hardcode ไว้เพราะ --primary ย้ายเป็น slate) */
  color: #fff; border-radius: 50%; border: none;''', 1, 'F1 FAB gradient')

# --- (4) การ์ด "งานค้าง" (คลาส .orange) + v-orange ส้ม → slate ---
idx = rep(idx, '.stat-card.orange .stat-icon { background: #FBE9E7; color: var(--accent); }',
               '.stat-card.orange .stat-icon { background: var(--primary-bg); color: var(--primary); } /* v136: ส้ม→slate */', 1, 'O1 chip มือถือ')
idx = rep(idx, '  .stat-card.orange::before { background: var(--accent); }',
               '  .stat-card.orange::before { background: var(--primary); }', 1, 'O2 ::before มือถือ')
idx = rep(idx, '  .cust-stat.v-orange::before { background: var(--accent); }',
               '  .cust-stat.v-orange::before { background: var(--primary); }', 1, 'O3 v-orange bar')
idx = rep(idx, '.cust-stat.v-orange .cust-stat-icon { background: #FBE9E7; color: var(--accent); }',
               '.cust-stat.v-orange .cust-stat-icon { background: var(--primary-bg); color: var(--primary); }', 1, 'O4 v-orange chip')
idx = rep(idx, '.stat-card.orange .stat-icon { background: linear-gradient(135deg, #FF7043, #FF8A65); color: #fff; box-shadow: 0 3px 8px rgba(255,112,67,0.35); }',
               '.stat-card.orange .stat-icon { background: linear-gradient(135deg, #546E7A, #37474F); color: #fff; box-shadow: 0 3px 8px rgba(55,71,79,0.35); } /* v136: ส้ม→slate */', 1, 'O5 desktop gradient')

# --- (5) กล่องเงินที่ยังชี้ primary → เขียว (กฎ เงิน=เขียว ของ v135) ---
idx = rep(idx, 'background:var(--primary-bg);color:var(--primary-d);font-weight:800;font-size:15px;',
               'background:var(--success-bg);color:var(--success);font-weight:800;font-size:15px;', 1, 'G1 ยอดรวมเก็บเงิน')
idx = rep(idx, 'background: var(--primary-bg); color: var(--primary-d); border-radius: var(--radius-sm); padding: 7px 11px; margin-top: 8px; font-weight: 800; font-size: 14px; }',
               'background: var(--success-bg); color: var(--success); border-radius: var(--radius-sm); padding: 7px 11px; margin-top: 8px; font-weight: 800; font-size: 14px; }', 1, 'G2 ji-subtotal')

# --- (6) aurora: ถอดส้ม → เทาน้ำเงินเบา ---
idx = rep(idx, '(โทนส้มเบา 1 จุด + ฟ้า 2 จุด — v135 ลดส้มให้สงบตา "ไม่เอาสีฉูดฉาดเกินไป")',
               '(โทนเทาน้ำเงินเบา 1 จุด + ฟ้า 2 จุด — v136 ถอดส้มออกจากพื้นหลัง "ทำไมมีแต่สีส้ม ลดสีส้มลงอีก")', 1, 'A1 comment aurora')
idx = rep(idx, '    radial-gradient(1100px 480px at 82% -6%, rgba(230,74,25,0.07), transparent 62%),',
               '    radial-gradient(1100px 480px at 82% -6%, rgba(84,110,122,0.06), transparent 62%),', 1, 'A2 aurora light')
idx = rep(idx, '    radial-gradient(1100px 480px at 82% -6%, rgba(230,74,25,0.10), transparent 62%),',
               '    radial-gradient(1100px 480px at 82% -6%, rgba(84,110,122,0.08), transparent 62%),', 1, 'A3 aurora dark')

# --- (7) ใบเสร็จภาพ: ชื่อร้าน slate + ยอดเงินเขียว ---
idx = rep(idx, "  var BRAND = '#e64a19', DARK = '#1a1a1a', GRAY = '#8a8a8a', LIGHT = '#d5d5d5', RED = '#c62828', ORANGE = '#f57c00';",
               "  var BRAND = '#37474F', GREEN = '#2E7D32', DARK = '#1a1a1a', GRAY = '#8a8a8a', LIGHT = '#d5d5d5', RED = '#c62828', ORANGE = '#f57c00'; /* v136: ชื่อร้าน slate · ยอดเงินเขียว */", 1, 'R1 BRAND const')
idx = rep(idx, "y + 50, 52, '700', BRAND, 'right');", "y + 50, 52, '700', GREEN, 'right');", 1, 'R2 ยอดเงินเขียว')

# --- (8) theme-color ส้ม → ขาว (แถบบนเข้ากับ header ขาว) ---
idx = rep(idx, '<meta name="theme-color" content="#E64A19">', '<meta name="theme-color" content="#FFFFFF">', 1, 'T1 meta theme-color')

# --- (9) comment ประกอบ ---
idx = rep(idx, '/* 4) ปุ่ม: กดสปริงเด้ง + ปุ่มหลักมี glow นิ่ง (ส้มแบรนด์ v134) */',
               '/* 4) ปุ่ม: กดสปริงเด้ง + ปุ่มหลักมี glow นิ่ง (เทาน้ำเงิน slate v136) */', 1, 'K1 comment ปุ่ม')
idx = rep(idx, '/* 6) เมนูซ้ายเดสก์ท็อป: แท็บที่เลือกไล่เฉดส้ม + แถบตั้งด้านซ้าย + ไอคอนเด้งขึ้น */',
               '/* 6) เมนูซ้ายเดสก์ท็อป: แท็บที่เลือกไล่เฉดเทาน้ำเงิน + แถบตั้งด้านซ้าย + ไอคอนเด้งขึ้น */', 1, 'K2 comment เมนู')
idx = rep(idx, 'active ใช้แคปซูลส้มไล่สี+แถบตั้งจากกฎ 6 ด้านบนตามเดิม',
               'active ใช้แคปซูลเทาน้ำเงินไล่สี (v136)+แถบตั้งจากกฎ 6 ด้านบนตามเดิม', 1, 'K3 comment แคปซูล')
idx = rep(idx, '/* 10) ไอคอนสถิติ chip gradient เรืองแสง — พาเลตแยกตามหน้าที่ (เขียว=การ์ดเงิน/ต้องติดต่อ · ส้ม=งานค้าง · ฟ้า/เหลือง/แดงของ v47 คงเดิม — v135 คืนเขียวจาก v134 ที่ย้อมส้มหมด) */',
               '/* 10) ไอคอนสถิติ chip gradient เรืองแสง — พาเลตแยกตามหน้าที่ (เขียว=การ์ดเงิน/ต้องติดต่อ · เทาน้ำเงิน slate=งานค้าง v136 ถอดส้ม · ฟ้า/เหลือง/แดงของ v47 คงเดิม) */', 1, 'K4 comment การ์ด')

# --- (10) bump v135→v136 ครบ 4 จุด ---
idx = rep(idx, "var APP_VERSION = 'v135';", "var APP_VERSION = 'v136';", 1, 'V1 APP_VERSION')
idx = rep(idx, 'manifest.webmanifest?v=135', 'manifest.webmanifest?v=136', 1, 'V2 index manifest?v=')

print('===== sw.js =====')
sw = rep(sw, "var CACHE = 'fixpro-v135';", "var CACHE = 'fixpro-v136';", 1, 'V3 sw CACHE')
sw = rep(sw, './manifest.webmanifest?v=135', './manifest.webmanifest?v=136', 1, 'V4 sw manifest?v=')

print('===== manifest.webmanifest =====')
mf = rep(mf, '"theme_color": "#E64A19",', '"theme_color": "#FFFFFF",', 1, 'T2 manifest theme_color')

if fail:
    print('\n!!! ASSERT FAILED — ไม่เขียนไฟล์:')
    for f in fail:
        print('  -', f)
    sys.exit(1)

idx_p.write_text(idx, encoding='utf-8')
sw_p.write_text(sw, encoding='utf-8')
mf_p.write_text(mf, encoding='utf-8')
print(f'\nเขียนไฟล์สำเร็จ: index.html / sw.js / manifest.webmanifest (แทนทั้งหมด {total} จุด)')

# ================= ตรวจหลังเขียน (นับ occurrence) =================
idx2 = idx_p.read_text(encoding='utf-8')
sw2 = sw_p.read_text(encoding='utf-8')
mf2 = mf_p.read_text(encoding='utf-8')
print('\n===== ตรวจหลังเขียน =====')
expect = {
    # ส้มที่ "คงไว้เฉพาะแบรนด์"
    '#E64A19': 1,        # เฉพาะ FAB gradient
    '#FF7043': 3,        # comment v136 อ้างสี (1) + token --accent (1) + FAB (1)
    '#FF8A65': 1,        # token --accent-l
    'rgba(230,74,25': 6, # FAB shadow 1 + pulse 4 + ชิปแบรนด์ 1
    # ส้มที่ถอดออกหมด
    '#e64a19': 0, '#BF360C': 0, '#FBE9E7': 0, '#2E1B12': 0,
    'rgba(255,112,67': 0, 'rgba(191,54,12': 0,
    # slate ใหม่
    '#37474F': 5,   # token primary + FAB? ไม่ — token(1) + dark --primary-d(1) + L1116(1) + BRAND(1) + comment L63(1)
    '#546E7A': 2,   # token primary-l + L1116
    '#ECEFF1': 1, '#263238': 2, '#455A64': 1, '#607D8B': 1,
    'rgba(55,71,79': 15, 'rgba(84,110,122': 2, 'rgba(38,50,56': 1,
    # เขียวกล่องเงิน
    '--success-bg': 4,
    # theme ขาว
    'content="#FFFFFF"': 1,
    # เวอร์ชัน
    "APP_VERSION = 'v136'": 1, 'manifest.webmanifest?v=136': 1,
}
ok = True
for k, v in expect.items():
    n = idx2.count(k)
    mark = 'OK ' if n == v else '!!!'
    if n != v:
        ok = False
    print(f'{mark} index {k}: {n} (คาด {v})')
for k, v in {"fixpro-v136": 1, 'manifest.webmanifest?v=136': 1}.items():
    n = sw2.count(k)
    mark = 'OK ' if n == v else '!!!'
    if n != v:
        ok = False
    print(f'{mark} sw {k}: {n} (คาด {v})')
n = mf2.count('"theme_color": "#FFFFFF"')
print(f'{"OK " if n == 1 else "!!!"} manifest theme_color ขาว: {n} (คาด 1) — background_color ขาวเดิมอีกจุด')
if mf2.count('#E64A19') != 0 or ok is False or n != 1:
    print('!!! มีจุดตรวจไม่ผ่าน')
    sys.exit(1)
print('\nDONE v136 ลดสีส้ม — ส้มใน UI เหลือจุดเดียว (FAB) + ชิปแบรนด์ + ไอคอนแอป')
