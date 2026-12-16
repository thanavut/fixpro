# -*- coding: utf-8 -*-
"""
v145 — DESKTOP GLASSMORPHISM "AURORA GLASS" (>=1024px เท่านั้น, มือถือ 0% กระทบ)
ตามคำขอเจ้าของร้านในแชทรอบนี้ (ยกเว้นกฎเหล็ก "ห้ามทำ glass" ได้ เพราะข้อความระบุชัดเจน:
"ใช้สไตล์กระจกเฉพาะ desktop layout แล้วมือถือคงสไตล์เดิมไว้" + เลือกออปชัน B/B1/D3/B)
- ข้อ 1 = B    : โครง desktop ใหม่ทั้งหมด (พื้น aurora เข้ม + การ์ดแก้วขาวโปร่ง ลอยบนพื้น)
- ข้อ 2 = B1   : เมนูลอยกระจกแนวตั้งซ้าย (พาเนลลอย มุมมน เงาตัวเอง ไม่ติดขอบจอ)
- ข้อ 3 = D3   : โทนพื้น aurora — นาวีหมึกเข้ม → เทอร์ควอยซ์เทา + แสง aurora ฟ้า/เขียวน้ำทะเล/ม่วง/ชมพูจาง
- ข้อ 4 = B    : aurora ขยับช้าๆ นุ่มนวล (2 ชั้น 46s/68s ease-in-out alternate)
คงระบบสีตามหน้าที่ v136 (slate = ปุ่ม/active, เขียว = เงิน/เสร็จ) — แก้เฉพาะพื้นผิว/พื้นหลัง
จุด bump เวอร์ชัน 4 จุด: sw.js CACHE + APP_VERSION + manifest?v= ใน index.html + ใน sw.js
"""
import io, os, shutil, sys

ROOT = '/home/z/my-project/fixpro'
IDX  = os.path.join(ROOT, 'index.html')
SW   = os.path.join(ROOT, 'sw.js')
BK   = '/home/z/my-project/backups/fixpro_v144_pre_v145'

CSS_BLOCK = r'''
<!-- ============================================================
     v145 — AURORA GLASS DESKTOP (จอ >= 1024px เท่านั้น)
     คำขอเจ้าของร้าน (แชท 16 ธ.ค. 2569): ใช้สไตล์กระจก (Glassmorphism) เฉพาะ
     desktop layout มือถือคงสไตล์เดิมไว้ทุกอย่าง — ตามกฎเหล็ก v109 "ห้ามทำ
     glass morphism เว้นแต่เจ้าของร้านขอเองชัดๆ ในข้อความใหม่" = เจ้าของขอเองแล้ว
     ทางเลือกที่เจ้าของเลือก: B = โครงใหม่ทั้งหมด · B1 = เมนูลอยกระจกแนวตั้งซ้าย ·
     D3 = โทนพื้น aurora นาวีเข้ม + แสงฟ้า/เขียวน้ำทะเล/ม่วง/ชมพูจาง · B = ขยับช้าๆ นุ่มนวล
     หลักการ: แก้เฉพาะพื้นผิว/พื้นหลัง/เงา — ระบบสีตามหน้าที่ v136 คงเดิม 100%
     (slate = ปุ่ม/active/โฟกัส · เขียว = เงิน/เสร็จ · ส้ม = FAB/ไอคอนแอป/ชิปแบรนด์)
     การ์ด = แก้วขาวโปร่ง (ไม่มีการ์ดดำ ตามรสนิยมเจ้าของร้าน) · ทุกกฎครอบ
     @media (min-width: 1024px) มือถือ/แท็บเล็ตเรนเดอร์จาก CSS เดิม 100%
     ============================================================ -->
<style id="glass-style-v145">
@media (min-width: 1024px) {

  :root { --header-h: 76px; } /* แถวบนสูงขึ้นให้แถบหัวลอยมีช่องรอบตัว */

  /* ===== 1) ตัวแปรแก้ว — ทับทุกพื้นผิวที่ใช้ var(--surface)/var(--surface2)/var(--bg)
        วิธีเดียวกับ v113/v114 (override ตัวแปรใน media query) แต่คราวนี้เป็นแก้วโปร่ง
        การ์ดทุกใบที่ใช้ var(--surface) จะโปร่งขึ้นทันทีทั้งแอปโดยไม่แตะกฎรายชิ้น ===== */
  html:not([data-theme="dark"]) body {
    --bg: rgba(255,255,255,0.34);        /* พื้น hover ชั้นในการ์ด = ขาวโปร่ง */
    --surface: rgba(255,255,255,0.62);   /* การ์ด = แก้วขาว ~62% */
    --surface2: rgba(255,255,255,0.44);  /* พื้นรอง เช่น tabs แก้วบางกว่า */
    --border: rgba(255,255,255,0.55);    /* ขอบแก้วขาว */
    --radius: 16px;
    --shadow-sm: 0 2px 10px rgba(5,16,32,0.18);
    --shadow: 0 10px 30px rgba(5,16,32,0.24);
    --shadow-lg: 0 18px 50px rgba(5,16,32,0.32);
  }
  [data-theme="dark"] body {
    --bg: rgba(255,255,255,0.055);
    --surface: rgba(21,27,43,0.62);
    --surface2: rgba(30,38,58,0.46);
    --border: rgba(255,255,255,0.11);
    --radius: 16px;
    --shadow-sm: 0 2px 10px rgba(0,0,0,0.35);
    --shadow: 0 10px 30px rgba(0,0,0,0.42);
    --shadow-lg: 0 18px 50px rgba(0,0,0,0.50);
  }

  /* ===== 2) พื้นหลังทั้งจอ โทน D3: นาวีหมึกเข้ม → เทอร์ควอยซ์เทา (ไล่เฉย 118°) ===== */
  body { background: linear-gradient(118deg, #0A1626 0%, #12253C 36%, #173A54 66%, #1B4A63 100%) fixed; }
  [data-theme="dark"] body { background: linear-gradient(118deg, #05080F 0%, #0B1220 40%, #0F1B2E 70%, #122438 100%) fixed; }

  /* ===== 3) aurora ชั้นไกล (violet + ชมพูจาง + ฟ้าน้ำแข็ง) — หมุน/ลอยช้าสุด 68 วิ ===== */
  body::before {
    content: ''; position: fixed; inset: -18%; z-index: -2; pointer-events: none;
    background:
      radial-gradient(1000px 520px at 78% 12%, rgba(149,117,205,0.13), transparent 60%),
      radial-gradient(820px 460px at 12% 80%, rgba(244,143,177,0.075), transparent 58%),
      radial-gradient(920px 430px at 45% -6%, rgba(186,230,253,0.09), transparent 60%);
    animation: auroraFar145 68s ease-in-out infinite alternate;
  }
  /* ===== 4) aurora ชั้นใกล้ (เขียวน้ำทะเล + ฟ้า + cyan) — ลอยช้า 46 วิ (ทับชุดเดิม v135) ===== */
  body::after {
    content: ''; position: fixed; inset: -12%; z-index: -1; pointer-events: none;
    background:
      radial-gradient(1150px 520px at 84% -6%, rgba(77,208,225,0.16), transparent 62%),
      radial-gradient(940px 460px at -10% 6%, rgba(38,166,154,0.13), transparent 58%),
      radial-gradient(800px 420px at 55% 110%, rgba(33,150,243,0.12), transparent 58%);
    animation: auroraNear145 46s ease-in-out infinite alternate;
  }
  /* ขยับช้าๆ นุ่มนวล — ระยะเล็กมาก ไม่กระแทกสายตา */
  @keyframes auroraNear145 {
    0%   { transform: translate3d(0, 0, 0) scale(1); }
    50%  { transform: translate3d(-1.8%, 1.4%, 0) scale(1.07); }
    100% { transform: translate3d(1.6%, -1.6%, 0) scale(1.03); }
  }
  @keyframes auroraFar145 {
    0%   { transform: translate3d(0, 0, 0) rotate(0deg) scale(1); }
    50%  { transform: translate3d(2.0%, -1.2%, 0) rotate(1.1deg) scale(1.05); }
    100% { transform: translate3d(-1.6%, 1.8%, 0) rotate(-0.9deg) scale(1.02); }
  }
  [data-theme="dark"] body::before {
    background:
      radial-gradient(1000px 520px at 78% 12%, rgba(149,117,205,0.10), transparent 60%),
      radial-gradient(820px 460px at 12% 80%, rgba(244,143,177,0.06), transparent 58%),
      radial-gradient(920px 430px at 45% -6%, rgba(186,230,253,0.06), transparent 60%);
  }
  [data-theme="dark"] body::after {
    background:
      radial-gradient(1150px 520px at 84% -6%, rgba(77,208,225,0.12), transparent 62%),
      radial-gradient(940px 460px at -10% 6%, rgba(38,166,154,0.10), transparent 58%),
      radial-gradient(800px 420px at 55% 110%, rgba(33,150,243,0.10), transparent 58%);
  }

  /* ===== 5) แถบหัวลอยกระจก (เว้นช่องรอบแถบ มุมมน 16px) ===== */
  html:not([data-theme="dark"]) .app-header {
    margin: 10px 14px 0;
    height: calc(var(--header-h) - 10px);
    min-height: 54px;
    border-radius: 16px;
    background: rgba(255,255,255,0.58);
    -webkit-backdrop-filter: blur(20px) saturate(1.5);
    backdrop-filter: blur(20px) saturate(1.5);
    border: 1px solid rgba(255,255,255,0.55);
    box-shadow: 0 10px 32px rgba(5,16,32,0.32), inset 0 1px 0 rgba(255,255,255,0.50);
  }
  [data-theme="dark"] .app-header {
    margin: 10px 14px 0;
    height: calc(var(--header-h) - 10px);
    min-height: 54px;
    border-radius: 16px;
    background: rgba(21,27,43,0.60);
    -webkit-backdrop-filter: blur(20px) saturate(1.5);
    backdrop-filter: blur(20px) saturate(1.5);
    border: 1px solid rgba(255,255,255,0.11);
    box-shadow: 0 10px 32px rgba(0,0,0,0.42), inset 0 1px 0 rgba(255,255,255,0.08);
  }
  .header-btn:hover { background: rgba(255,255,255,0.34); }
  [data-theme="dark"] .header-btn:hover { background: rgba(255,255,255,0.09); }

  /* ===== 6) ข้อ 2 = B1: เมนูลอยกระจกแนวตั้งซ้าย — พาเนลลอยไม่ติดขอบ มุมมน 18px
        (v112 การ์ดยาวถึงล่างคงอยู่ แต่ตอนนี้ทั้งพาเนลคือแก้วใบเดียว
         การ์ดใน v111 ที่ครอบรายการเมนู = โปร่งใสไป เหลือพาเนลแก้วใบเดียวตามที่เลือก) ===== */
  html:not([data-theme="dark"]) .mobile-nav {
    margin: 12px 0 14px 14px;
    padding: 10px;
    border-radius: 18px;
    background: rgba(255,255,255,0.56);
    -webkit-backdrop-filter: blur(22px) saturate(1.5);
    backdrop-filter: blur(22px) saturate(1.5);
    border: 1px solid rgba(255,255,255,0.55);
    border-right-color: rgba(255,255,255,0.55);
    box-shadow: 0 12px 40px rgba(5,16,32,0.32), inset 0 1px 0 rgba(255,255,255,0.50);
  }
  [data-theme="dark"] .mobile-nav {
    margin: 12px 0 14px 14px;
    padding: 10px;
    border-radius: 18px;
    background: rgba(21,27,43,0.58);
    -webkit-backdrop-filter: blur(22px) saturate(1.5);
    backdrop-filter: blur(22px) saturate(1.5);
    border: 1px solid rgba(255,255,255,0.11);
    box-shadow: 0 12px 40px rgba(0,0,0,0.42), inset 0 1px 0 rgba(255,255,255,0.08);
  }
  .mobile-nav-items { background: transparent; border: none; box-shadow: none; }
  .mobile-nav-item:hover { background: rgba(255,255,255,0.42); }
  [data-theme="dark"] .mobile-nav-item:hover { background: rgba(255,255,255,0.09); }
  /* active เมนู = แคปซูล slate ตามระบบสี v136 แต่ปรับให้ขึ้นกับแก้ว */
  .mobile-nav-item.active {
    background: linear-gradient(90deg, rgba(55,71,79,0.22), rgba(38,50,56,0.13));
    box-shadow: inset 3px 0 0 var(--primary);
  }
  body.sidebar-collapsed .mobile-nav { margin-left: 10px; } /* ยุบเมนูแล้วชิดซ้ายขึ้นนิด */

  /* แถบ offline/info เริ่มหลังพาเนลลอย (เผื่อขอบซ้าย 14px เท่าแถบหัว) */
  #offline-bar, #info-bar { left: calc(var(--nav-w) + 14px); }

  /* ===== 7) การ์ดทุกใบ = แก้ว (ใช้ var(--surface) โปร่งจากข้อ 1 + เบลอจริง) ===== */
  .card, .stat-card, .customer-card, .timeline-card, .modal, .cust-table,
  .search-bar, .report-tabs {
    -webkit-backdrop-filter: blur(16px) saturate(1.4);
    backdrop-filter: blur(16px) saturate(1.4);
  }
  .card, .modal, .stat-card, .customer-card, .timeline-card { box-shadow: var(--shadow); }
  .stat-card:hover { box-shadow: 0 16px 40px rgba(5,16,32,0.30); }
  /* ช่องกรอก = แก้วขาวเข้มขึ้นนิดให้ตัวหนังสือชัด + ขอบเทาจาง (ช่องล็อกโปร่งไม่มีกรอบคงเดิมตามมาตรฐาน v43) */
  .form-control { background: rgba(255,255,255,0.52); border-color: rgba(15,48,66,0.15); }
  [data-theme="dark"] .form-control { background: rgba(10,15,26,0.55); border-color: rgba(255,255,255,0.12); }

  /* ===== 8) ตัวหนังสือที่วางบนพื้น aurora โดยตรง = ขาว (หัวเรื่องทุกหน้า + วันที่) ===== */
  html:not([data-theme="dark"]) #dash-greeting,
  html:not([data-theme="dark"]) #page-customers > div:first-child div,
  html:not([data-theme="dark"]) #page-jobs > div:first-child div,
  html:not([data-theme="dark"]) #page-reminders > div:first-child div,
  html:not([data-theme="dark"]) #page-reports > div:first-child div,
  html:not([data-theme="dark"]) #page-settings > div:first-child div {
    color: rgba(255,255,255,0.95);
    text-shadow: 0 1px 10px rgba(3,10,22,0.50);
  }
  html:not([data-theme="dark"]) #dash-date { color: rgba(255,255,255,0.72); text-shadow: 0 1px 8px rgba(3,10,22,0.45); }

  /* ===== 9) โมดัล: ฉากหลังมืดลงอีกนิดให้แก้วเด่น ===== */
  .modal-overlay { background: rgba(4,9,18,0.52); }

  /* ===== 10) สกอลบาร์บนพื้นเข้ม ===== */
  ::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.30); border-radius: 6px; border: 2.5px solid transparent; background-clip: padding-box; }
  ::-webkit-scrollbar-thumb:hover { background: rgba(255,255,255,0.45); background-clip: padding-box; }
  [data-theme="dark"] ::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.18); background-clip: padding-box; }

  /* ===== 11) เคารพ "ลดการเคลื่อนไหว" (ซ้อนกับกฎ modern-style อีกชั้น) ===== */
  @media (prefers-reduced-motion: reduce) {
    body::before, body::after { animation: none !important; }
  }
}
</style>
'''

ANCHOR = '</style>\n</head>'
REPL = '</style>\n' + CSS_BLOCK + '</head>'

def bump(content, old, new, label, path):
    n = content.count(old)
    assert n == 1, f'{label}: พบ {old!r} {n} ครั้ง (ต้อง 1) ใน {path}'
    return content.replace(old, new)

def main():
    # 1) backup ก่อนแก้เสมอ
    if not os.path.isdir(BK):
        os.makedirs(BK)
        shutil.copy2(IDX, BK); shutil.copy2(SW, BK)
        print('backup ->', BK)
    else:
        print('backup มีอยู่แล้ว ข้าม')

    idx = io.open(IDX, encoding='utf-8').read()
    sw  = io.open(SW,  encoding='utf-8').read()

    already = 'glass-style-v145' in idx

    # 2) ตรวจจุด bump ต้องเป็น v144 ทั้ง 4 จุด (state ตรงตาม HANDOFF) — ข้ามถ้าใส่ v145 ไปแล้ว (rerun เพื่อตรวจซ้ำ)
    if not already:
        for s in ("APP_VERSION = 'v144'", "manifest.webmanifest?v=144"):
            assert idx.count(s) == 1, f'index.html: {s} พบ {idx.count(s)}'
        for s in ("var CACHE = 'fixpro-v144'", "manifest.webmanifest?v=144"):
            assert sw.count(s) == 1, f'sw.js: {s} พบ {sw.count(s)}'
        assert idx.count(ANCHOR) == 1, f'anchor </style>+</head> พบ {idx.count(ANCHOR)} (ต้อง 1)'

    # 3) แทรกบล็อก v145 ก่อน </head>
    idx2 = idx if already else idx.replace(ANCHOR, REPL, 1)

    # 4) bump เวอร์ชัน 4 จุด (v144 -> v145) — ข้ามถ้าทำแล้ว
    if already:
        idx2, sw2 = idx, sw
    else:
        idx2 = bump(idx2, "APP_VERSION = 'v144'", "APP_VERSION = 'v145'", 'APP_VERSION', 'index.html')
        idx2 = bump(idx2, 'manifest.webmanifest?v=144', 'manifest.webmanifest?v=145', 'manifest?index', 'index.html')
        sw2 = bump(sw,  "var CACHE = 'fixpro-v144'", "var CACHE = 'fixpro-v145'", 'CACHE', 'sw.js')
        sw2 = bump(sw2, 'manifest.webmanifest?v=144', 'manifest.webmanifest?v=145', 'manifest?sw', 'sw.js')

        io.open(IDX, 'w', encoding='utf-8').write(idx2)
        io.open(SW,  'w', encoding='utf-8').write(sw2)

    # 5) ยืนยันหลังเขียน
    chk = io.open(IDX, encoding='utf-8').read()
    assert chk.count('glass-style-v145') == 1
    assert chk.count("@media (min-width: 1024px)") >= 1
    assert chk.count("APP_VERSION = 'v145'") == 1
    assert chk.count("manifest.webmanifest?v=145") == 1
    assert io.open(SW, encoding='utf-8').read().count("fixpro-v145") == 1
    # มือถือต้องไม่ถูกแตะ: บล็อกใหม่ทั้งหมดอยู่ใน media >=1024 (ตรวจว่าไม่มีกฎนอก media)
    seg = chk.split('<style id="glass-style-v145">')[1].split('</style>')[0]
    assert seg.lstrip().startswith('@media (min-width: 1024px)'), 'บล็อก v145 ต้องเปิดด้วย media query'
    print('OK v145: แทรกบล็อกแก้ว + bump ครบ 4 จุด')
    print('ขนาดไฟล์ index.html:', os.path.getsize(IDX), 'bytes')

if __name__ == '__main__':
    main()
