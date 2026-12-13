#!/usr/bin/env python3
"""v135 ทดสอบภาพจริง localhost (บล็อกเครือข่าย firebase/googleapis ก่อนเปิดแอป — บทเรียน v129/v131)
ถ่าย 2 ภาพ: หน้าแดชบอร์ดมือถือ 390px + ฟอร์มงาน (เปิดผ่าน FAB) — ตรวจสายตาสีแบรนด์/เขียวฟังก์ชัน"""
import subprocess, time, pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path('/home/z/my-project/fixpro')
srv = subprocess.Popen(['python3', '-m', 'http.server', '8899', '--directory', str(ROOT)],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.2)
try:
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
        # บล็อกเครือข่ายคลาวด์ทั้งหมด = โหมด offline ปลอดภัย ไม่แตะฐานจริง
        ctx.route('**/*', lambda r: r.abort() if any(d in r.request.url for d in
                  ['googleapis', 'firebaseio', 'gstatic', 'cloudfunctions', 'firestore']) else r.continue_())
        pg = ctx.new_page()
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('http://localhost:8899/', wait_until='domcontentloaded')
        pg.wait_for_timeout(2500)

        info = pg.evaluate("""() => ({
            version: (window.APP_VERSION||'?'),
            primary: getComputedStyle(document.documentElement).getPropertyValue('--primary').trim(),
            success: getComputedStyle(document.documentElement).getPropertyValue('--success').trim(),
            bodyBg: getComputedStyle(document.body).backgroundColor,
        })""")
        print('boot:', info)

        pg.screenshot(path='/tmp/v135_shot_dashboard.png')

        # เปิดฟอร์มงานผ่าน FAB
        try:
            pg.click('#fab', timeout=3000)
            pg.wait_for_timeout(900)
            pg.screenshot(path='/tmp/v135_shot_form.png')
            modal_visible = pg.evaluate("() => { const m = document.querySelector('#modal-job'); return m ? getComputedStyle(m).display : 'no-modal'; }")
            print('modal display:', modal_visible)
        except Exception as e:
            print('FAB click:', e)

        print('pageerror:', errs[:3] if errs else 'ไม่มี')
        b.close()
finally:
    srv.terminate()
print('shots saved: /tmp/v135_shot_dashboard.png /tmp/v135_shot_form.png')
