# -*- coding: utf-8 -*-
"""v145c — หัวเรื่องบนแถบแก้ว sticky (หน้าแรก/รายงาน/ตั้งค่า) เปลี่ยนจากตัวขาวเป็นตัวเข้ม
เพราะ v145b ทำแถวหัวเรื่องเป็นแถบแก้วสว่างแล้ว (ตัวขาวบนแก้วสว่าง = จาง)
หน้าลูกค้า/งาน/แจ้งเตือน หัวเรื่องยังวางบนพื้น aurora โดยตรง = คงตัวขาว"""
import io, shutil

IDX = '/home/z/my-project/fixpro/index.html'
BK  = '/home/z/my-project/backups/fixpro_v144_pre_v145/index_v145c_before.html'

OLD = '''  html:not([data-theme="dark"]) #dash-greeting,
  html:not([data-theme="dark"]) #page-customers > div:first-child div,
  html:not([data-theme="dark"]) #page-jobs > div:first-child div,
  html:not([data-theme="dark"]) #page-reminders > div:first-child div,
  html:not([data-theme="dark"]) #page-reports > div:first-child div,
  html:not([data-theme="dark"]) #page-settings > div:first-child div {
    color: rgba(255,255,255,0.95);
    text-shadow: 0 1px 10px rgba(3,10,22,0.50);
  }
  html:not([data-theme="dark"]) #dash-date { color: rgba(255,255,255,0.72); text-shadow: 0 1px 8px rgba(3,10,22,0.45); }'''

NEW = '''  html:not([data-theme="dark"]) #page-customers > div:first-child div,
  html:not([data-theme="dark"]) #page-jobs > div:first-child div,
  html:not([data-theme="dark"]) #page-reminders > div:first-child div {
    color: rgba(255,255,255,0.95);
    text-shadow: 0 1px 10px rgba(3,10,22,0.50);
  }
  /* v145c: หน้าแรก/รายงาน/ตั้งค่า = หัวเรื่องอยู่บนแถบแก้ว sticky (v145b) → ตัวหนังสือเข้ม ไม่ใช้เงาขาว */
  html:not([data-theme="dark"]) #dash-greeting,
  html:not([data-theme="dark"]) #dash-date,
  html:not([data-theme="dark"]) #page-reports.active > div:first-child div,
  html:not([data-theme="dark"]) #page-settings.active > div:first-child div {
    color: #263238;
    text-shadow: none;
  }'''

def main():
    shutil.copy2(IDX, BK)
    s = io.open(IDX, encoding='utf-8').read()
    n = s.count(OLD)
    assert n == 1, f'พบกฎเดิม {n} ครั้ง (ต้อง 1)'
    s = s.replace(OLD, NEW, 1)
    io.open(IDX, 'w', encoding='utf-8').write(s)
    chk = io.open(IDX, encoding='utf-8').read()
    assert chk.count('color: #263238;\n    text-shadow: none;') == 1
    print('OK v145c: หัวเรื่องบนแถบแก้ว = ตัวเข้ม หัวเรื่องบน aurora = ตัวขาว')

if __name__ == '__main__':
    main()
