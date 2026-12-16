# -*- coding: utf-8 -*-
"""v145b — จุดเก็บงานรอบแรกจากภาพจริง desktop:
1) แถวหัวเรื่อง sticky (หน้าแรก/รายงาน/ตั้งค่า กฎ v71 พื้น var(--bg)) เดิมบนพื้น aurora = กล่องเทาลอย
   → เปลี่ยนเป็นแถบแก้ว (เบลอจริง มุมมน ขอบขาว) หน้าที่ sticky คุมเนื้อหาใต้แถบยังทำงานเหมือนเดิม
   + หน้าแรกแถวหัวเรื่องยืดเต็มแถว (เดิมเป็น item คอลัมน์เดียวของกริด = กล่องครึ่งจอ)
2) ตัวหนังสือรอง (text2/text3) เข้มขึ้นบนแก้วโปร่ง — ป้ายการ์ดสถิติ/แท็บรายงาน/ข้อความว่าง อ่านชัดขึ้น
3) พาเนลเมนูลอยซ้ายทึบขึ้นนิด 0.56 -> 0.64 ให้รายการเมนูเด่น
4) บรรทัด About ท้ายหน้าตั้งค่า (สี text3 บนพื้นเข้ม) = ขาวจาง
ทั้งหมดแก้ข้างในบล็อก glass-style-v145 เท่านั้น มือถือไม่แตะ"""
import io, os, shutil

IDX = '/home/z/my-project/fixpro/index.html'
BK  = '/home/z/my-project/backups/fixpro_v144_pre_v145/index_v145b_before.html'

def rep1(s, old, new, label):
    n = s.count(old)
    assert n == 1, f'{label}: พบ {n} ครั้ง (ต้อง 1)'
    return s.replace(old, new, 1)

def main():
    shutil.copy2(IDX, BK)
    s = io.open(IDX, encoding='utf-8').read()
    block_head = '<style id="glass-style-v145">'
    assert s.count(block_head) == 1

    # (2) ตัวหนังสือรองเข้มขึ้น — แทรกในชุดตัวแปรแก้วธีมสว่าง
    anchor2 = '    --bg: rgba(255,255,255,0.34);        /* พื้น hover ชั้นในการ์ด = ขาวโปร่ง */'
    s = rep1(s, anchor2, anchor2 + '\n    --text2: #3E4A57;  --text3: #6B7787;   /* v145b: ตัวหนังสือรองเข้มขึ้นบนแก้วโปร่ง */',
             'text tokens')

    # (3) เมนูซ้ายทึบขึ้น
    s = rep1(s, 'background: rgba(255,255,255,0.56);', 'background: rgba(255,255,255,0.64);', 'sidebar glass')

    # (1)+(4) แถบแก้วหัวเรื่อง sticky + About — แทรกก่อนกฎ reduced-motion ของบล็อก v145
    anchor1 = '  /* ===== 11) เคารพ "ลดการเคลื่อนไหว" (ซ้อนกับกฎ modern-style อีกชั้น) ===== */'
    assert s.count(anchor1) == 1, f'anchor11 พบ {s.count(anchor1)}'
    new_rules = '''  /* ===== 11) แถวหัวเรื่อง sticky หน้าแรก/รายงาน/ตั้งค่า (กฎ v71 พื้น var(--bg)) — บนพื้น aurora เดิมเห็นเป็น
        "กล่องเทาลอย" → เปลี่ยนเป็นแถบแก้วเบลอจริง มุมมน ขอบขาว (หน้าที่ sticky คุมเนื้อหาใต้แถบตอนเลื่อนเหมือนเดิม)
        หน้าแรกแถวหัวเรื่องเดิมเป็น item คอลัมน์เดียวของกริด 2 คอลัมน์ = แถบครึ่งจอ → ยืดเต็มแถว ===== */
  #page-dashboard.active > div:first-child { grid-column: 1 / -1; }
  #page-dashboard.active > div:first-child,
  #page-reports.active > div:first-child,
  #page-settings.active > div:first-child {
    background: rgba(255,255,255,0.50);
    -webkit-backdrop-filter: blur(16px) saturate(1.4);
    backdrop-filter: blur(16px) saturate(1.4);
    border-radius: 12px;
    border: 1px solid rgba(255,255,255,0.42);
    padding: 4px 12px;
    margin: 0 0 10px 0;
  }
  [data-theme="dark"] #page-dashboard.active > div:first-child,
  [data-theme="dark"] #page-reports.active > div:first-child,
  [data-theme="dark"] #page-settings.active > div:first-child {
    background: rgba(21,27,43,0.55);
    border-color: rgba(255,255,255,0.10);
  }
  /* ===== 12) บรรทัด About ท้ายหน้าตั้งค่า (เดิมสี text3 บนพื้นเข้มมองไม่ชด) = ขาวจาง ===== */
  #page-settings div[style]:has(#app-version) { color: rgba(255,255,255,0.66) !important; text-shadow: 0 1px 6px rgba(3,10,22,0.40); }

'''
    s = s.replace(anchor1, new_rules + anchor1, 1)

    io.open(IDX, 'w', encoding='utf-8').write(s)
    chk = io.open(IDX, encoding='utf-8').read()
    assert chk.count('--text2: #3E4A57') == 1 and chk.count('rgba(255,255,255,0.64)') == 1
    assert chk.count('grid-column: 1 / -1; }') >= 1
    print('OK v145b: แถบหัวเรื่องแก้ว + ตัวหนังสือรองเข้ม + เมนูทึบขึ้น + About ขาว')

if __name__ == '__main__':
    main()
