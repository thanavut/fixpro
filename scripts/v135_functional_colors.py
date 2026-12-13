#!/usr/bin/env python3
"""v135: แยกสีตามหน้าที่การใช้งาน — แก้คำติจากเจ้าของร้าน 'มีแต่สีส้มเกินไป · เปลี่ยนเป็นไล่ระดับของแต่ละสีตามการใช้งานจะเหมาะกว่า · ไม่เอาสีฉูดฉาดเกินไป'

หลักการ (ตามหน้าที่ ไม่ใช่ย้อมทุกจุดสีเดียวแบบ v134):
- ส้มแบรนด์ (--primary #E64A19 family ตรงไอคอนแอป v132) = เฉพาะ "การกด/โต้ตอบ": ปุ่มหลัก, FAB, เมนู active, focus, selection, ใบเสร็จ, theme-color → คงเดิม
- เขียว --success #2E7D32 = "เงิน/ผลลัพธ์สำเร็จ": เลขยอดเก็บ, รายได้, แบดจ์ ✅ เสร็จ, การ์ดสถิติเงิน, กราฟยอดเก็บเงิน, ป๊อปอัพบันทึกเสร็จ, ปุ่มจ่ายแล้ว → คืนจาก v134
- LINE = เขียว LINE แบรนด์จริง #06C755/#04AC4A/#00b900 · Excel = เขียว Excel #217346 (ผู้ใช้จำจากสีของแอปปลายทาง)
- aurora พื้นหลัง = ลด alpha ส้ม + เปลี่ยน glow ที่สองเป็นฟ้าเย็น = สงบ ไม่ฉูดฉาด
- แตะเฉพาะค่าสี + comment + bump เวอร์ชัน 4 จุด — ไม่แตะ id/class/JS logic เด็ดขาด
"""
import pathlib, sys

P = pathlib.Path('/home/z/my-project/fixpro')
idx_p = P / 'index.html'
sw_p = P / 'sw.js'

idx = idx_p.read_text(encoding='utf-8')
sw = sw_p.read_text(encoding='utf-8')
fail = []
total = 0

def rep(text, old, new, expect, label, fname='index.html'):
    global total
    n = text.count(old)
    if n != expect:
        fail.append(f'[{fname}] {label}: พบ {n} จุด คาด {expect} — {old[:70]!r}')
        return text
    total += expect
    return text.replace(old, new)

print('===== index.html =====')

# --- (A) token ความหมาย: เงิน/สำเร็จ = เขียว (22 จุดที่อ้าง var(--success) เปลี่ยนพร้อมกันทั้งแอป) ---
idx = rep(idx, '--success: #E64A19;', '--success: #2E7D32;', 1, 'A1 token --success คืนเขียว Material 800 (contrast ขาว 5.13:1)')

# --- (B) แบดจ์/ชิป "เขียวฟังก์ชัน" ที่ v134 ชี้ var(--primary) มา — ชี้ค่าเขียวตรง ๆ (เพราะ --primary ตอนนี้ = ส้มแบรนด์) ---
idx = rep(idx, '.badge-green { background: var(--primary-bg); color: var(--primary); }',
          '.badge-green { background: #E8F5E9; color: #2E7D32; }', 1, 'B1 badge-green (✅ เสร็จ)')
idx = rep(idx, '.stat-card.green .stat-icon { background: var(--primary-bg); color: var(--primary); }',
          '.stat-card.green .stat-icon { background: #E8F5E9; color: #2E7D32; }', 1, 'B2 stat green ชิปมือถือ')
idx = rep(idx, '.stat-card.green::before { background: var(--primary); }',
          '.stat-card.green::before { background: #2E7D32; }', 1, 'B3 stat green ::before desktop')
idx = rep(idx, '.cust-stat.v-green::before { background: var(--primary); }',
          '.cust-stat.v-green::before { background: #2E7D32; }', 1, 'B4 v-green ::before')
idx = rep(idx, '.cust-stat.v-green .cust-stat-icon { background: var(--primary-bg); color: var(--primary); }',
          '.cust-stat.v-green .cust-stat-icon { background: #E8F5E9; color: #2E7D32; }', 1, 'B5 v-green chip')
idx = rep(idx, '.config-status.ok { background: var(--primary-bg); color: var(--success); }',
          '.config-status.ok { background: #E8F5E9; color: var(--success); }', 1, 'B6 config ok')

# --- (C) การ์ดสถิติ desktop: คลาส green (เงิน/ต้องติดต่อ) คืน gradient เขียวเดิมก่อน v134 ---
idx = rep(idx, '.stat-card.green .stat-icon { background: linear-gradient(135deg, #E64A19, #BF360C); color: #fff; box-shadow: 0 3px 8px rgba(230,74,25,0.35); }',
          '.stat-card.green .stat-icon { background: linear-gradient(135deg, #43A047, #2E7D32); color: #fff; box-shadow: 0 3px 8px rgba(46,125,50,0.35); }', 1, 'C1 stat green gradient desktop')

# --- (D) LINE กลับแบรนด์เขียว LINE จริง ---
idx = rep(idx, '.btn-line { background: linear-gradient(135deg, #FF7043, #E64A19); color: white; }',
          '.btn-line { background: linear-gradient(135deg, #06C755, #04AC4A); color: white; }', 1, 'D1 btn-line gradient')
idx = rep(idx, '.btn-line:active { box-shadow: 0 4px 12px rgba(230,74,25,0.4); }',
          '.btn-line:active { box-shadow: 0 4px 12px rgba(6,199,85,0.4); }', 1, 'D2 btn-line active เงา')
idx = rep(idx, '.btn-line:hover { box-shadow: 0 4px 14px rgba(230,74,25,0.35); }',
          '.btn-line:hover { box-shadow: 0 4px 14px rgba(6,199,85,0.35); }', 1, 'D3 btn-line hover เงา')
idx = rep(idx, '<button class="btn btn-secondary btn-sm" onclick="shareReportLine()" title="ส่งสรุปทาง LINE"><i class="fab fa-line" style="color:#FF7043;"></i></button>',
          '<button class="btn btn-secondary btn-sm" onclick="shareReportLine()" title="ส่งสรุปทาง LINE"><i class="fab fa-line" style="color:#06C755;"></i></button>', 1, 'D4 ไอคอน LINE toolbar')
idx = rep(idx, 'padding: 14px 20px; border-radius: 14px; background: #E64A19; color: #fff;',
          'padding: 14px 20px; border-radius: 14px; background: #00b900; color: #fff;', 1, 'D5 btn-line-big พื้น LINE เขียว')
idx = rep(idx, 'box-shadow: 0 4px 16px rgba(230,74,25,0.3);',
          'box-shadow: 0 4px 16px rgba(0,185,0,0.3);', 1, 'D6 btn-line-big เงา')

# --- (E) ป๊อปอัพบันทึกงานเสร็จ = ช่วงเวลา success → emerald (ค่าเดิมก่อน v134) ---
idx = rep(idx, 'background: linear-gradient(135deg,#FF7043,#E64A19);',
          'background: linear-gradient(135deg,#10b981,#059669);', 1, 'E1 job-complete icon gradient')
idx = rep(idx, 'font-size: 32px; color: #fff; box-shadow: 0 4px 16px rgba(230,74,25,0.35);',
          'font-size: 32px; color: #fff; box-shadow: 0 4px 16px rgba(16,185,129,0.35);', 1, 'E2 job-complete icon เงา')
idx = rep(idx, '.job-complete-title { font-size: 18px; font-weight: 800; color: var(--primary); }',
          '.job-complete-title { font-size: 18px; font-weight: 800; color: var(--success); }', 1, 'E3 job-complete title สีเขียวสำเร็จ')

# --- (F) Excel กลับเขียว Excel ---
idx = rep(idx, '<button class="btn btn-secondary btn-sm" onclick="exportExcel()" title="Export Excel"><i class="fas fa-file-excel" style="color:#E64A19;"></i></button>',
          '<button class="btn btn-secondary btn-sm" onclick="exportExcel()" title="Export Excel"><i class="fas fa-file-excel" style="color:#217346;"></i></button>', 1, 'F1 ไอคอน Excel')

# --- (G) กราฟ: แท่งยอดเก็บเงิน = เขียวเงิน (เลขเงินทุกที่เป็นเขียว กราฟต้องตรงกัน) · โดนัทประเภทงานคืนลำดับเขียวแรกตามเดิม ---
idx = rep(idx, "backgroundColor: months.map(m => m.isCur ? '#E64A19' : 'rgba(230,74,25,0.45)')",
          "backgroundColor: months.map(m => m.isCur ? '#2E7D32' : 'rgba(46,125,50,0.45)')", 1, 'G1 กราฟแท่งยอดเก็บเงิน')
idx = rep(idx, "var col = m.isCur ? 'var(--primary)' : (m.rev === maxRev && m.rev > 0 ? 'var(--primary-l)' : 'rgba(230,74,25,0.35)');",
          "var col = m.isCur ? 'var(--success)' : (m.rev === maxRev && m.rev > 0 ? '#43A047' : 'rgba(46,125,50,0.35)');", 1, 'G2 กราฟ CSS fallback')
idx = rep(idx, "var TCOLS = ['#E64A19', '#1976D2', '#F59E0B', '#7C3AED', '#EF4444', '#0D9488', '#92400E'];",
          "var TCOLS = ['#2E7D32', '#1976D2', '#F59E0B', '#7C3AED', '#EF4444', '#0D9488', '#92400E'];", 1, 'G3 TCOLS โดนัทประเภทงาน')
idx = rep(idx, 'text-shadow: 0 2px 8px rgba(230,74,25,.55);',
          'text-shadow: 0 2px 8px rgba(46,125,50,.5);', 1, 'G4 เงาเลขเงิน hover ตาราง = เขียวตรงสีเลข')

# --- (H) aurora พื้นหลัง: ส้มเบาลง + glow ที่สองเปลี่ยนฟ้าเย็น (สงบ ไม่ฉูดฉาด) ---
idx = rep(idx, 'radial-gradient(1100px 480px at 82% -6%, rgba(230,74,25,0.12), transparent 62%),',
          'radial-gradient(1100px 480px at 82% -6%, rgba(230,74,25,0.07), transparent 62%),', 1, 'H1 aurora light ส้มเบาลง')
idx = rep(idx, 'radial-gradient(900px 420px at -8% 8%, rgba(255,112,67,0.09), transparent 58%),',
          'radial-gradient(900px 420px at -8% 8%, rgba(25,118,210,0.06), transparent 58%),', 1, 'H2 aurora light glow 2 = ฟ้า')
idx = rep(idx, 'radial-gradient(1100px 480px at 82% -6%, rgba(230,74,25,0.18), transparent 62%),',
          'radial-gradient(1100px 480px at 82% -6%, rgba(230,74,25,0.10), transparent 62%),', 1, 'H3 aurora dark ส้มเบาลง')
idx = rep(idx, 'radial-gradient(900px 420px at -8% 8%, rgba(255,112,67,0.12), transparent 58%),',
          'radial-gradient(900px 420px at -8% 8%, rgba(25,118,210,0.10), transparent 58%),', 1, 'H4 aurora dark glow 2 = ฟ้า')

# --- (I) comment ให้ตรงระบบใหม่ (กันแชทหน้า grep สับสน) ---
idx = rep(idx, '/* v134: ย้ายโทนแบรนด์จากเขียว Material → ส้ม Deep Orange ยึด anchor #FF7043 สีเดียวกับไอคอนแอป (v132) · --primary #E64A19 contrast ขาว 4.63:1 */',
          '/* v135: ระบบสีตามหน้าที่การใช้งาน — ส้มแบรนด์ (--primary #E64A19 ตรงไอคอนแอป v132) เฉพาะปุ่มกด/active/โฟกัส/ใบเสร็จ · เขียว --success #2E7D32 = เงิน/รายได้/เสร็จ (contrast ขาว 5.13:1) · LINE/Excel ใช้แบรนด์ของตัวเอง · ที่มา: เจ้าของร้าน "มีแต่สีส้มเกินไป · เปลี่ยนเป็นไล่ระดับของแต่ละสีตามการใช้งาน · ไม่เอาสีฉูดฉาดเกินไป" */', 1, 'I1 comment :root')
idx = rep(idx, '/* 10) ไอคอนสถิติทุกสีเป็น chip gradient เรืองแสง — ย้อมด้วยพาเลตเดิม (ส้มเข้ม/ส้ม/ฟ้า/เหลือง/แดงของ v47 — v134 เขียวเดิมย้ายเป็นส้มเข้ม) */',
          '/* 10) ไอคอนสถิติ chip gradient เรืองแสง — พาเลตแยกตามหน้าที่ (เขียว=การ์ดเงิน/ต้องติดต่อ · ส้ม=งานค้าง · ฟ้า/เหลือง/แดงของ v47 คงเดิม — v135 คืนเขียวจาก v134 ที่ย้อมส้มหมด) */', 1, 'I2 comment การ์ดสถิติ')
idx = rep(idx, '/* 1) ชั้นหลังบ้านทั้งแอป: aurora gradient หายใจช้าๆ (โทนส้ม/ฟ้าของพาเลต v134)',
          '/* 1) ชั้นหลังบ้านทั้งแอป: aurora gradient หายใจช้าๆ (โทนส้มเบา 1 จุด + ฟ้า 2 จุด — v135 ลดส้มให้สงบตา "ไม่เอาสีฉูดฉาดเกินไป")', 1, 'I3 comment aurora')

# --- (J) bump เวอร์ชัน v134 → v135 (4 จุด) ---
idx = rep(idx, '<link rel="manifest" href="manifest.webmanifest?v=134">', '<link rel="manifest" href="manifest.webmanifest?v=135">', 1, 'J1 manifest link')
idx = rep(idx, "var APP_VERSION = 'v134';", "var APP_VERSION = 'v135';", 1, 'J2 APP_VERSION')

sw = rep(sw, "var CACHE = 'fixpro-v134';", "var CACHE = 'fixpro-v135';", 1, 'J3 sw CACHE', 'sw.js')
sw = rep(sw, "'./manifest.webmanifest?v=134'", "'./manifest.webmanifest?v=135'", 1, 'J4 sw manifest?v', 'sw.js')
sw = rep(sw, "', // v134: เปลี่ยนโทนแบรนด์ทั้งแอป",
          "', // v135: แยกสีตามหน้าที่การใช้งาน (เจ้าของร้าน: มีแต่สีส้มเกินไป · เปลี่ยนเป็นไล่ระดับของแต่ละสีตามการใช้งาน · ไม่เอาสีฉูดฉาดเกินไป) — ส้มแบรนด์คงเฉพาะปุ่มกด/active/โฟกัส/ใบเสร็จ/theme-color · เขียวคืนที่ --success #2E7D32 (เงิน/รายได้/แบดจ์เสร็จ/กราฟยอดเก็บ/LINE #06C755/Excel #217346/ป๊อปอัพเสร็จ) · aurora ส้มเบาลง+ฟ้าเย็น · // v134: เปลี่ยนโทนแบรนด์ทั้งแอป", 1, 'J5 sw comment v135', 'sw.js')

print(f'แทนทั้งหมด {total} จุด')
if fail:
    print('\n!!! ASSERT FAILED — ไม่เขียนไฟล์:')
    for f in fail:
        print('  -', f)
    sys.exit(1)

idx_p.write_text(idx, encoding='utf-8')
sw_p.write_text(sw, encoding='utf-8')
print('เขียนไฟล์สำเร็จ: index.html / sw.js')

# ================= ตรวจหลังเขียน =================
idx2 = idx_p.read_text(encoding='utf-8')
sw2 = sw_p.read_text(encoding='utf-8')
print('\n===== ตรวจหลังเขียน =====')
# หมายเหตุ: นับแบบ occurrence (จำนวนครั้งในไฟล์ ไม่ใช่จำนวนบรรทัด) — บรรทัด FAB pulse/search glow มีค่าละ 2 ครั้ง
expect_new = {
    '#2E7D32': 10,  # 9 จุดจริง + 1 ครั้งใน comment v135 ที่อ้างเลขสี
    '#43A047': 2, '#E8F5E9': 4, '#06C755': 2, '#04AC4A': 1,
    '#00b900': 1, '#217346': 1, '#10b981': 1, '#059669': 1,
    'rgba(46,125,50': 4, 'rgba(6,199,85': 2, 'rgba(0,185,0': 1,
    'rgba(16,185,129': 1,
    'rgba(25,118,210': 9,  # 2 จุด aurora ใหม่ + 7 จุดฟ้าเดิมที่มีหน้าที่ฟ้าอยู่แล้ว (การ์ดฟ้า/btn-info)
}
ok = True
for k, v in expect_new.items():
    n = idx2.count(k)
    mark = 'OK ' if n == v else '!!!'
    if n != v:
        ok = False
    print(f'{mark} {k}: {n} (คาด {v})')
# ส้มที่ "คงไว้ตามหน้าที่" — ตรวจยืนยันทีละบรรทัดที่ scripts/v135_verify.py (31 บรรทัด/34 ครั้ง: token, ปุ่มหลัก,
# FAB+pulse, focus ring, nav active, rowFlash, ::selection, type-card selected, aurora เบา, การ์ด .orange,
# header brand, map-btn, ใบเสร็จภาพ BRAND)
expect_leftover = {
    '#E64A19': 3,   # meta theme-color + --primary + comment :root
    '#FF7043': 3,   # --primary-l + --accent + gradient การ์ด .orange
    '#BF360C': 1,   # --primary-d
    '#e64a19': 1,   # BRAND ใบเสร็จภาพ PNG (เอกสารแบรนด์)
    '#FF8A65': 2,   # --accent-l + gradient การ์ด .orange
    '#FBE9E7': 4,   # token + การ์ดส้ม + hover + v-orange
    '#2E1B12': 2,   # token dark + hover dark
    'rgba(230,74,25': 22,  # ปุ่มหลัก/FAB pulse x4/focus/nav active/rowFlash/selection/type-card/search x2/aurora เบา/header/map — การกดล้วน
    'rgba(255,112,67': 1,  # เงาการ์ด .orange
    'rgba(191,54,12': 1,   # nav active
}
for k, v in expect_leftover.items():
    n = idx2.count(k)
    mark = 'OK ' if n == v else '!!!'
    if n != v:
        ok = False
    print(f'{mark} เหลือ {k}: {n} (คาด {v} — จุดส้มแบรนด์ที่คงไว้ตามหน้าที่)')
n_v135 = ('var APP_VERSION' in idx2 and "var APP_VERSION = 'v135';" in idx2) + ("var CACHE = 'fixpro-v135';" in sw2) + ('manifest.webmanifest?v=135' in idx2) + ("'./manifest.webmanifest?v=135'" in sw2)
print(f'{"OK " if n_v135 == 4 else "!!!"} bump v135 ครบ {n_v135}/4 จุด')
if n_v135 != 4:
    ok = False

# contrast ตัวเล็กบนพื้นขาว/พื้นชิป
def lum(hexc):
    hexc = hexc.lstrip('#')
    r, g, b = (int(hexc[i:i+2], 16)/255 for i in (0, 2, 4))
    f = lambda c: c/12.92 if c <= 0.03928 else ((c+0.055)/1.055)**2.4
    return 0.2126*f(r) + 0.7152*f(g) + 0.0722*f(b)
def cr(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi+0.05)/(lo+0.05)
print(f'\ncontrast: ขาว/เขียว #2E7D32 = {cr("FFFFFF","#2E7D32"):.2f}:1 (AA 4.5 ✓)')
print(f'contrast: เขียวบนชิป #2E7D32/#E8F5E9 = {cr("#2E7D32","#E8F5E9"):.2f}:1')
print(f'contrast: ขาว/LINE #06C755 = {cr("FFFFFF","#06C755"):.2f}:1 (ปุ่ม LINE มาตรฐานทางการ)')
print(f'contrast: ขาว/LINE big #00b900 = {cr("FFFFFF","#00b900"):.2f}:1 (สี LINE เดิมของแอป)')
print(f'contrast: ขาว/ส้มแบรนด์ #E64A19 = {cr("FFFFFF","#E64A19"):.2f}:1 (คงเดิม)')
print('\nสรุป:', 'ผ่านทั้งหมด' if ok else 'มีจุดไม่ตรง — ต้องเช็ก!')
sys.exit(0 if ok else 2)
