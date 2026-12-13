/* FixPro Service Worker — แคชไฟล์แอปไว้ใช้งานตอนออฟไลน์ */
var CACHE = 'fixpro-v135';
var CORE = [
  './',
  './index.html',
  './manifest.webmanifest',
  './manifest.webmanifest?v=135', // v135: แยกสีตามหน้าที่การใช้งาน (เจ้าของร้าน: มีแต่สีส้มเกินไป · เปลี่ยนเป็นไล่ระดับของแต่ละสีตามการใช้งาน · ไม่เอาสีฉูดฉาดเกินไป) — ส้มแบรนด์คงเฉพาะปุ่มกด/active/โฟกัส/ใบเสร็จ/theme-color · เขียวคืนที่ --success #2E7D32 (เงิน/รายได้/แบดจ์เสร็จ/กราฟยอดเก็บ/LINE #06C755/Excel #217346/ป๊อปอัพเสร็จ) · aurora ส้มเบาลง+ฟ้าเย็น · // v134: เปลี่ยนโทนแบรนด์ทั้งแอป เขียว Material → ส้ม Deep Orange (anchor #FF7043 ตรงไอคอน v132 — ตามคำสั่งเจ้าของร้าน 'สีของทั้งแอปเปลี่ยนจากเฉดสีเขียวเป็นโทนสีให้มีความกระตือรือร้นมากกว่านี้ รวมถึง icon ด้วย') · // v130: จัดเรียงฟอร์มงานตาม workflow จริง + ตัดรายการซ่อม (ซ้ำซ้อนกับประเภทงาน เหลือช่อง 💰 ค่าซ่อมเดียว ตามคำสั่งเจ้าของร้าน "ลบรายการซ่อมออกเหลือราคาไว้") — ลำดับใหม่: ลูกค้า → ประเภทงาน → ยี่ห้อ+รุ่น (ย้ายขึ้นล่างประเภท เดิมเกือบท้ายฟอร์ม) → อาการเสีย → วันที่ → ค่าซ่อม → ค่าอะไหล่/ทุน → ค่าบริการถึงบ้าน+ส่วนลด → ยอดรวม → นัดหมาย → รายละเอียด → สถานะ → รูป — งานเก่าที่มี items แสดงรายการย่อยตามเดิม (LINE/ใบเสร็จ/รายละเอียด/Excel) + แก้ไขงานเก่าคง items ไม่หาย + ลบ div id job-net-preview ซ้ำ (v120 ทำงานเหมือนเดิม) · // v129: เพิ่มเบอร์ทีหลังได้ให้ลูกค้าที่ไม่มีเบอร์ ("ทำเลย" ต่อข้อจำกัด v128) — แก้ไขลูกค้าไม่มีเบอร์ = ปลดล็อกช่องเบอร์ กรอกแล้วบันทึก = ย้ายตัวตน key สังเคราะห์ → เบอร์จริง + เลื่อนงานทุกงานไปผูกเบอร์ใหม่ (local+cloud) + tombstone key เก่า (ถาวร) + ลบ doc เก่าในคลาวด์ กัน ghost ซิงค์ + toast จำนวนงานที่ย้าย — ซิงค์เป็น rescue เฉพาะของที่หาย (ตรวจแล้ว) จึงไม่มีทางทับข้อมูลใหม่ · v128: เบอร์โทรลูกค้าไม่บังคับกรอก (ภาพจริงเจ้าของร้าน) — ไม่กรอก = key สังเคราะห์ N+timestamp (เบอร์ = ตัวตนลูกค้า) + dispPhone ซ่อนเบอร์ทุกจุดแสดงผล (ตาราง/ลิงก์โทร/picker/LINE/Excel 3 แผ่น) — ข้อมูลเดิมทำงานเหมือนเดิม 100% · v127: เปลี่ยนคำ "ค่าเดินทาง" → "ค่าบริการถึงบ้าน" ทุกจุดโชว์ (ฟอร์ม/รายละเอียดลูกค้า/ข้อความ LINE+คัดลอก/ใบเสร็จ/ใบเสร็จภาพ PNG/หัวคอลัมน์ Export Excel) ตามคำสั่งเจ้าของร้านหลังเสนอทางเลือก — เปลี่ยนเฉพาะฉลาก ข้อมูลเก่าใช้ได้ทันที · v126: สำรวจปุ่มทุกหน้าบนมือถือให้ถนัดขวา (วัด DOM จริงทุกสถานะ) — ย้าย 5 กลุ่มที่ยังชิดซ้าย: ฟิลเตอร์แจ้งเตือน / ช่วงเวลารายงาน / backup-row / ปุ่มกลับหน้าลูกค้า / ปุ่มข้ามไปก่อน popup บันทึกเสร็จ — modal-footer ขวาอยู่แล้ว ปุ่มเต็มแถว ปุ่มขวาอยู่แล้ว report-tabs กึ่งกลาง = ข้าม · v125: ปุ่มหน้ารายละเอียดลูกค้า (บันทึกงาน/แก้ไข/ลบ) ชิดขวาเฉพาะมือถือ ตามคำสั่งเจ้าของร้าน "ปุ่มกดไม่ถนัด ย้ายชิดขวา เริ่มจากบันทึกงานก่อน" — รอบนี้แตะจุดเดียว หน้าอื่นยังไม่แตะ · v124 ธีม emerald ถูกยกเลิกไม่มีในโค้ด · v123: 3D เห็นทันทีตอนเปิดหน้า (การ์ดพับเข้าทีละใบ) + tilt ±12° + แถบวินิจฉัยท้ายหน้า "จอ Xpx · 3D เปิด/ปิด(เหตุผล)" — มือถือ 0% กระทบ · v122: เพิ่มความชัดของ 3D ตามคำร้องเจ้าของร้าน (ดูจอคอม 3200x1800 @250% = 1280px ตรรกะแล้วไม่เห็นเปลี่ยน เพราะ v121 เนียน ±4° เกิน) — tilt ±8° + ยก/เงาลึกขึ้น + โมดัลพับ 8° — เงื่อนไข desktop >=1024px คงเดิม มือถือ 0% กระทบ · v121: ชุด 3D desktop (การ์ดสถิติ tilt ±4° + ไอคอนลอย + ปุ่มจม + โมดัลพับ + เลขยอดลอย) — มือถือ 0% กระทบ + reduced-motion ยกเลิก // v120: เลขคู่ ยอดเก็บเงิน+รายได้ ทุกจุดที่เจ้าของร้านเห็น (ใบเสร็จ/LINE ลูกค้ายังโชว์ยอดเก็บเงินเต็ม) // v119: ยอดรวมการ์ดหักทุนอะไหล่ + กล่องยืนยันทิ้งการแก้ไขขึ้นบนสุด (แก้ปุ่มปิด/ยกเลิกไม่ติด) // v56: URL เปลี่ยนบังคับ Chrome อ่าน manifest ใหม่ = เคลียร์สแปลชม่วงตกค้างยุค v49 (v117: bump ตามรอบแคช — ช่องระหว่างบรรทัดหน้าประวัติงาน desktop เลิกเป็นสีขาว = สีพื้นเหมือนหน้าอื่น (กรอบรวม #jobs-list-card โปร่งใสเหมือนกฎมือถือ v91 เพราะตาราง .cust-table ข้างในมีการ์ดของตัวเองอยู่แล้ว = เลิกการ์ดซ้อนกรอบขาว) ตามคำสั่งเจ้าของร้าน "หน้า ประวัติงาน ระหว่างบรรทัดยังเป็นสีขาวเปลี่ยนเป็นสีพื้นเหมือนหน้าอื่น ตรวจสอบหน้าอื่นๆให้ละเอียดด้วย" — ตรวจทุกหน้าแล้วไม่มีการ์ดซ้อนกรอบอื่น — Desktop เท่านั้น อย่ายุ่ง Mobile เด็ดขาดถ้าผมไม่สั่ง) + tabs→เนื้อหารายงาน 8px ตามคำสั่งเจ้าของร้าน "ช่องระยะห่างบรรทัดตรงนี้ทำไมไม่มี (หน้าประวัติงาน) บางหน้าระยะแคบบางหน้าสูงไม่เท่ากันอีกตรวจสอบให้ครบ" — Desktop เท่านั้น อย่ายุ่ง Mobile เด็ดขาดถ้าผมไม่สั่ง)
  './icons/icon-192.png',
  './icons/icon-180.png',
  './icons/icon-512.png',
  // v60: ไอคอนขอบโค้ง (any) แยกไฟล์ maskable เต็มพื้นไว้ให้ Android launcher มาสก์เอง — ต้องแคชให้ครบ
  './icons/icon-maskable-192.png',
  './icons/icon-maskable-512.png',
  // Firebase SDK เก็บในแอปเอง (โฟลเดอร์ /firebase) — เชื่อมคลาวด์ได้แม้เน็ตกระตุก/ออฟไลน์ ไม่พึ่ง gstatic อีกต่อไป
  // v40: ถอนระบบล็อกอินแล้วจึงไม่โหลด firebase-auth-compat.js (ไฟล์คงอยู่ใน repo สำหรับหน้าเก่าที่แคชค้างเท่านั้น)
  './firebase/firebase-app-compat.js',
  './firebase/firebase-firestore-compat.js',
  './assets/fontawesome/css/all.min.css',
  './assets/fontawesome/webfonts/fa-solid-900.woff2',
  './assets/fontawesome/webfonts/fa-solid-900.ttf',
  './assets/fontawesome/webfonts/fa-regular-400.woff2',
  './assets/fontawesome/webfonts/fa-regular-400.ttf',
  './assets/fontawesome/webfonts/fa-brands-400.woff2',
  './assets/fontawesome/webfonts/fa-brands-400.ttf',
  './assets/fontawesome/webfonts/fa-v4compatibility.woff2',
  './assets/fontawesome/webfonts/fa-v4compatibility.ttf',
  // v52: ฟอนต์ Kanit เก็บในแอปเอง — เจ้าของร้านสั่ง "ฟอนต์ต้องเป็น Kanit เท่านั้น"
  // แคชไว้ล่วงหน้า = ออฟไลน์/เน็ตกระตุกก็แสดง Kanit 100% ไม่มีทางโหลดไม่ได้
  './assets/fonts/kanit/kanit-400-latin.woff2',
  './assets/fonts/kanit/kanit-400-thai.woff2',
  './assets/fonts/kanit/kanit-500-latin.woff2',
  './assets/fonts/kanit/kanit-500-thai.woff2',
  './assets/fonts/kanit/kanit-600-latin.woff2',
  './assets/fonts/kanit/kanit-600-thai.woff2',
  './assets/fonts/kanit/kanit-700-latin.woff2',
  './assets/fonts/kanit/kanit-700-thai.woff2',
  // v89: Chart.js เก็บไว้ในแอปเอง — CDN เคยโหลดตัดท้ายค้าง (v87/v88) แล้วแคช SW จำของเสียซ้ำ + SRI ที่ script tag ยืนยันไฟล์เต็ม
  './assets/chartjs/chart.umd.min.js',
  './assets/fonts/kanit/kanit-800-latin.woff2',
  './assets/fonts/kanit/kanit-800-thai.woff2',
];
var CDN = [
  'https://cdnjs.cloudflare.com/ajax/libs/xlsx/0.18.5/xlsx.full.min.js',
  'https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js',
  'https://cdnjs.cloudflare.com/ajax/libs/jspdf-autotable/3.8.2/jspdf.plugin.autotable.min.js',
];

self.addEventListener('install', function (e) {
  e.waitUntil(
    caches.open(CACHE)
      // เก็บทีละไฟล์ — ห้ามใช้ addAll เด็ดขาด เพราะ addAll จะล้มทั้งชุดถ้าเส้นใดเส้นหนึ่งพลาด
      // (เคยทำให้ SDK ล็อกอินไม่เคยลงแคชเลย หน้าเข้าสู่ระบบจึงโหลดระบบไม่เคยสำเร็จ)
      .then(function (c) {
        return Promise.all(CORE.concat(CDN).map(function (u) {
          return c.add(u).catch(function (err) { console.warn('SW pre-cache ข้ามรายการ:', u, err && err.message); });
        }));
      })
      .then(function () { return self.skipWaiting(); })
  );
});

self.addEventListener('activate', function (e) {
  e.waitUntil(
    caches.keys()
      .then(function (keys) { return Promise.all(keys.filter(function (k) { return k !== CACHE; }).map(function (k) { return caches.delete(k); })); })
      .then(function () { return self.clients.claim(); })
      .then(function () {
        // หลังอัปเดต SW ให้แท็บที่เปิดค้างไว้รีโหลดตัวเองหนึ่งครั้ง เพื่อรับ HTML เวอร์ชันใหม่ทันที (ไม่ต้องปิด-เปิดแอปเอง)
        return self.clients.matchAll({ type: 'window' }).then(function (clients) {
          clients.forEach(function (c) {
            // ส่งข้อความให้หน้าเว็บรีโหลดตัวเองด้วย location.reload() (โหลดรายการประวัติเดิม ไม่เพิ่มรายการใหม่)
            // เดิมใช้ c.navigate() ทำให้ประวัติมีหน้าแอปเวอร์ชันเก่าค้างอยู่ข้างล่าง
            if (typeof c.postMessage === 'function') { c.postMessage({ type: 'FIXPRO_SW_UPDATED' }); }
          });
        });
      })
  );
});

self.addEventListener('fetch', function (e) {
  if (e.request.method !== 'GET') return;
  var url = new URL(e.request.url);

  // หน้าเว็บหลัก: network-first (ได้เวอร์ชันใหม่เสมอเมื่อออนไลน์) fallback เป็นแคช
  // cache:'no-cache' = บังคับ revalidate กับเซิร์ฟเวอร์ทุกครั้ง ไม่ติดแคช HTTP ที่ยังไม่หมดอายุ
  // v102: แคชเฉพาะหน้าแอปจริง (path = / หรือ /index.html) — เดิมเปิดหน้าอื่นบนโดเมนเดียวกัน (เช่น /HANDOFF_FIXPRO.md)
  // ครั้งเดียว หน้านั้นถูกเขียนทับแคช ./index.html เปิดแอปออฟไลน์ครั้งถัดไปเจอหน้านั้นแทนแอป (แคชพิษ)
  if (e.request.mode === 'navigate') {
    var isAppPage = url.pathname === '/' || url.pathname === '/index.html';
    e.respondWith(
      fetch(e.request, { cache: 'no-cache' })
        .then(function (r) {
          if (isAppPage && r && r.ok) {
            var copy = r.clone();
            caches.open(CACHE).then(function (c) { c.put('./index.html', copy); });
          }
          return r;
        })
        .catch(function () { return caches.match('./index.html'); })
    );
    return;
  }

  // API/ข้อมูล (firebase, cloudinary) — ไม่แคช
  if (url.hostname.indexOf('googleapis.com') !== -1 || url.hostname.indexOf('firebaseio.com') !== -1 || url.hostname.indexOf('cloudinary.com') !== -1) return;

  // ไฟล์ static: cache-first (v102: ตัด gstatic/firebasejs — SDK อยู่ในแอปเองตั้งแต่ v40 ไม่มีทางเรียก gstatic อีก)
  var cacheable =
    url.origin === location.origin ||
    url.hostname.indexOf('cdnjs.cloudflare.com') !== -1 ||
    url.hostname.indexOf('cdn.jsdelivr.net') !== -1;
  if (!cacheable) return;

  e.respondWith(
    caches.match(e.request).then(function (hit) {
      // ห้ามเอา opaque response กลับไปให้ request ที่มี integrity (SRI) — ตรวจ digest ไม่ได้ จะโดนบล็อกทันที
      if (hit && hit.type !== 'opaque') return hit;
      return fetch(e.request).then(function (r) {
        if (r.ok) {
          var copy = r.clone();
          caches.open(CACHE).then(function (c) { c.put(e.request, copy); });
        }
        return r;
      }).catch(function () { return hit; });
    })
  );
});
