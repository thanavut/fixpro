#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v137: ใบเสร็จภาพ (PNG) ที่ส่งทาง LINE ต้องขึ้นบรรทัด "รายละเอียด" ตรงกับที่แสดงในแอปทุกบรรทัด
ที่มา: เจ้าของร้าน "ใบเสร็จที่ส่งทางไลน์ แต่ละบรรทัดต้องเหมือนแสดงในแอป (เราเคยแก้ไปแล้ว)" + ภาพจริง 2 ใบ
  - ในแอป (openReceipt): white-space:pre-line → แสดงทุกบรรทัดที่พิมพ์ ✓
  - LINE ข้อความ (buildLineReceiptText): push ข้อความดิบ คง \n ✓ (แก้ไปแล้วรอบ v64)
  - ภาพ PNG (receiptImageCanvas ปุ่ม "ส่งภาพ"/share): พัง — wrapText จบย่อหน้าแล้วไม่ flush cur
    ท้ายย่อหน้าห้อยไปเชื่อมกับหัวย่อหน้าถัดไป → บรรทัดที่พิมพ์กลายเป็นย่อหน้าไหล เครื่องหมาย - ไปอยู่กลางประโยค
แก้: flush cur ปิดท้ายทุกย่อหน้า (บรรทัดว่างคงเว้นบรรทัดจริง) + bump v136→v137 ครบ 4 จุด
ทุกการแทน assert จำนวนก่อนเขียน — คลาด = ไม่เขียนไฟล์"""
import pathlib, sys

D = pathlib.Path('/home/z/my-project/fixpro')
idx_p = D / 'index.html'
sw_p = D / 'sw.js'

idx = idx_p.read_text(encoding='utf-8')
sw = sw_p.read_text(encoding='utf-8')
fail = []
total = 0

def rep(text, old, new, expect, label):
    global total
    n = text.count(old)
    if n != expect:
        fail.append(f'{label}: พบ {n} จุด คาด {expect}')
        return text
    total += n
    return text.replace(old, new)

OLD = '''    s.split(/\\r?\\n/).forEach(function(par) {
      var ws = par.split(/\\s+/).filter(function(w){ return w !== ''; });
      if (!ws.length) { lines.push(''); return; }
      ws.forEach(function(wd) {
        var t = cur ? cur + ' ' + wd : wd;
        if (ctx.measureText(t).width <= maxW || !cur) cur = t;
        else { lines.push(cur); cur = wd; }
      });
    });
    if (cur) lines.push(cur);
    return lines;'''
NEW = '''    s.split(/\\r?\\n/).forEach(function(par) {
      var ws = par.split(/\\s+/).filter(function(w){ return w !== ''; });
      if (!ws.length) { lines.push(''); return; } // v137: บรรทัดว่าง = เว้นบรรทัดจริงตามที่พิมพ์ (เหมือน white-space:pre-line ในแอป)
      ws.forEach(function(wd) {
        var t = cur ? cur + ' ' + wd : wd;
        if (ctx.measureText(t).width <= maxW || !cur) cur = t;
        else { lines.push(cur); cur = wd; }
      });
      if (cur) { lines.push(cur); cur = ''; } // v137: ปิดท้ายย่อหน้า = flush บรรทัดค้าง ไม่ห้อยไปย่อหน้าถัดไป — แก้บั๊กบรรทัดที่พิมพ์ (\\n) หายในภาพ PNG เครื่องหมาย - ไปกลางประโยค ตอนนี้ทุกบรรทัดตรงกับที่แสดงในแอปตามคำติเจ้าของร้าน
    });
    return lines;'''

idx = rep(idx, OLD, NEW, 1, 'W1 wrapText flush ต่อย่อหน้า')
idx = rep(idx, "var APP_VERSION = 'v136';", "var APP_VERSION = 'v137';", 1, 'V1 APP_VERSION')
idx = rep(idx, 'manifest.webmanifest?v=136', 'manifest.webmanifest?v=137', 1, 'V2 index manifest?v=')
sw = rep(sw, "var CACHE = 'fixpro-v136';", "var CACHE = 'fixpro-v137';", 1, 'V3 sw CACHE')
sw = rep(sw, './manifest.webmanifest?v=136', './manifest.webmanifest?v=137', 1, 'V4 sw manifest?v=')

if fail:
    print('!!! ASSERT FAILED — ไม่เขียนไฟล์:')
    for f in fail:
        print('  -', f)
    sys.exit(1)

idx_p.write_text(idx, encoding='utf-8')
sw_p.write_text(sw, encoding='utf-8')
print(f'เขียนไฟล์สำเร็จ (แทน {total} จุด)')

idx2 = idx_p.read_text(encoding='utf-8')
sw2 = sw_p.read_text(encoding='utf-8')
ok = True
for k, v in {"APP_VERSION = 'v137'": 1, 'manifest.webmanifest?v=137': 1,
             "v137: ปิดท้ายย่อหน้า": 1, "APP_VERSION = 'v136'": 0}.items():
    n = idx2.count(k)
    m = 'OK ' if n == v else '!!!'
    if n != v: ok = False
    print(f'{m} index {k}: {n} (คาด {v})')
for k, v in {"fixpro-v137": 1, 'manifest.webmanifest?v=137': 1}.items():
    n = sw2.count(k)
    m = 'OK ' if n == v else '!!!'
    if n != v: ok = False
    print(f'{m} sw {k}: {n} (คาด {v})')
if not ok:
    sys.exit(1)
print('DONE v137')
