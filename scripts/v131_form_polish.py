# -*- coding: utf-8 -*-
# v131: จัดฟอร์มงานรอบสองตามคำสั่งเจ้าของร้าน (ข้อความจริง):
#   (1) "ช่อง รายละเอียด ย้ายมาด้านล่าง อาการเสีย"
#   (2) "ช่องวันที่ย้ายมาอยู่ล่างชื่อลูกค้า ลดขนาดความยาวให้พอดี ตอนนี้ยาวไป"
#   (3) "รายการที่กรอกได้ผมไม่ชอบพื้นสีเทา" → .form-control พื้น var(--bg) เทา → var(--surface) ขาว
#       (ช่องค้นหา/select ใช้ surface ขาวอยู่แล้ว = เคยไม่เท่ากันทั้งแอป ตอนนี้รวมเป็นอันเดียว)
# หลักการ: ย้ายเฉพาะบล็อก HTML ไม่แตะ id/JS/saveJob/openEditJob — ลำดับใหม่:
#   ลูกค้า → 📅 วันที่ (แคบลง 190px) → ประเภทงาน → ยี่ห้อ+รุ่น → 🔧 อาการเสีย → 📝 รายละเอียด
#   → 💰 ค่าซ่อม → 📦 อะไหล่ 3 ช่อง → 🚗/🎁 → 🧮 ยอดรวม → 🔔 นัดหมาย → สถานะ → รูป
import sys

P = "/home/z/my-project/fixpro/index.html"
s = open(P, encoding="utf-8").read()
orig = s

def rep(s, old, new, expect=1):
    n = s.count(old)
    assert n == expect, f"COUNT MISMATCH ({n} != {expect}) for: {old[:80]!r}"
    return s.replace(old, new)

# ---------- (3) พื้นช่องกรอก สีเทา → ขาว (ทั้งแอป เพราะทุกฟอร์มใช้ .form-control ร่วมกัน) ----------
s = rep(s,
    "border-radius: var(--radius-sm); background: var(--bg); color: var(--text);",
    "border-radius: var(--radius-sm); background: var(--surface); color: var(--text);",
    1)

# ---------- (2) ตัดบล็อกวันที่เดิม (หลังอาการเสีย) ออก แล้วแทรกใต้ชื่อลูกค้า + ลดความยาว ----------
DATE_OLD = (
    '      <div class="form-group">\n'
    '        <label class="form-label">📅 วันที่ <span class="req">*</span></label>\n'
    '        <input type="date" class="form-control" id="job-date">\n'
    '      </div>\n'
)
assert s.count(DATE_OLD) == 1, "date block not found"
s = s.replace(DATE_OLD, "", 1)

CUST_BLOCK = (
    '      <div class="form-group">\n'
    '        <label class="form-label">ลูกค้า <span class="req">*</span></label>\n'
    '        <input type="text" class="form-control" id="job-customer-name" placeholder="ชื่อลูกค้า" readonly style="background:var(--bg);">\n'
    '      </div>\n'
)
DATE_NEW = (
    '      <div class="form-group"> <!-- v131: ย้ายวันที่ขึ้นใต้ชื่อลูกค้าตามคำสั่งเจ้าของร้าน (เดิมอยู่หลังอาการเสีย) + ลดความยาวช่องจากเต็มแถวเหลือ 190px ให้พอดีกับตัวเลขวันที่ -->\n'
    '        <label class="form-label">📅 วันที่ <span class="req">*</span></label>\n'
    '        <input type="date" class="form-control" id="job-date" style="max-width:190px;">\n'
    '      </div>\n'
)
s = rep(s, CUST_BLOCK, CUST_BLOCK + DATE_NEW, 1)

# ---------- (1) ตัดบล็อกรายละเอียดเดิม (ใน #job-extra หลังนัดหมาย) ออก แล้วแทรกใต้อาการเสีย ----------
DESC_OLD = (
    '      <div class="form-group">\n'
    '        <label class="form-label">📝 รายละเอียด</label>\n'
    '        <textarea class="form-control" id="job-desc" placeholder="วิธีซ่อม อะไหล่..." oninput="autosizeJobDesc()"></textarea> <!-- v63: ขยายสูงตามข้อความอัตโนมัติ -->\n'
    '      </div>\n'
)
assert s.count(DESC_OLD) == 1, "desc block not found"
s = s.replace(DESC_OLD, "", 1)

SYMPTOM_BLOCK = (
    '      <div class="form-group">\n'
    '        <label class="form-label">🔧 อาการเสีย</label>\n'
    '        <input type="text" class="form-control" id="job-symptom" placeholder="อาการที่ลูกค้าแจ้ง เช่น แอร์ไม่เย็น"> <!-- v130: ย้ายขึ้นมาต่อเครื่อง (เล่าเรื่องงานต่อเนื่อง งานอะไร→เครื่องไหน→เสียยังไง) -->\n'
    '      </div>\n'
)
DESC_NEW = (
    '      <div class="form-group"> <!-- v131: ย้ายรายละเอียดมาต่ออาการเสียตามคำสั่งเจ้าของร้าน (เดิมอยู่ท้ายฟอร์มหลังนัดหมาย — เล่าเรื่องต่อเนื่อง เสียยังไง→ซ่อมยังไง ก่อนถึงช่วงเงิน) -->\n'
    '        <label class="form-label">📝 รายละเอียด</label>\n'
    '        <textarea class="form-control" id="job-desc" placeholder="วิธีซ่อม อะไหล่..." oninput="autosizeJobDesc()"></textarea> <!-- v63: ขยายสูงตามข้อความอัตโนมัติ -->\n'
    '      </div>\n'
)
s = rep(s, SYMPTOM_BLOCK, SYMPTOM_BLOCK + DESC_NEW, 1)

# ---------- ตรวจลำดับ id ในโมดัลงานต้องเรียงถูก ----------
order = [
    'id="job-customer-name"', 'id="job-date"', 'id="job-type"', 'id="job-brand"',
    'id="job-symptom"', 'id="job-desc"', 'id="job-cost"', 'id="job-parts-name"',
    'id="job-travel"', 'id="job-total-preview"', 'id="job-next-date"',
    'name="job-status-r"', 'id="photo-camera"',
]
idxs = [s.find(m) for m in order]
missing = [m for m, i in zip(order, idxs) if i == -1]
assert not missing, f"missing markers: {missing}"
assert idxs == sorted(idxs), f"WRONG ORDER: {[m for m,_ in zip(order,idxs)]}"
# บล็อกเดิมหางานซ้ำต้องหาย (ไม่มี textarea job-desc ซ้ำ)
assert s.count('id="job-desc"') == 1, "job-desc duplicated"
assert s.count('id="job-date"') == 1, "job-date duplicated"

assert s != orig
open(P, "w", encoding="utf-8").write(s)
print("PASS v131 form reorder + white inputs — ลำดับ id:", " > ".join(m.split('"')[1] for m in order))
