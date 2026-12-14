# PR #129 — ผลแก้ไข review และ regression tests

วันที่ 14 ธันวาคม 2026 · Asia/Bangkok  
ฐานที่ผู้ตรวจพบปัญหา: `c2387993bd11ce5d0c252e9b729f9ff02b35d1ba`  
[Review ของ PhraewaS](https://github.com/PhraewaS/event-system/pull/129#pullrequestreview-6328251878)

## ปัญหาและพฤติกรรมหลังแก้

1. เมื่อ private request ตอบ 401 ระหว่าง blocking navigation, App รับ anonymous session ผ่าน `accept(null)` ซึ่งยกเลิก read เก่า เดิม finally ของ read เก่าถูก fenced จึงไม่ปลด Loading แก้ให้ authoritative accept ปลด checking ของตน พร้อมรักษา version fence เพื่อไม่ให้ผลเก่าทับ login/คำขอใหม่
2. Cross-tab logout เดิมส่ง opaque change signal และ anonymous revalidation ถูกตีความเป็น expiry แก้ให้ broadcast มีเฉพาะ reason และ random ID; App แยก logout hint และล้าง expiry notice ที่คลาดเคลื่อน ยืนยัน identity ด้วย `/auth/me` ทุกครั้ง ไม่รับ identity/token จาก storage และไม่ replay mutation ข้อความ genuine expiry ยังคงอยู่ ส่วน hint ที่เสีย/เก่าถอยกลับไป revalidation ปกติ

## หลักฐานก่อน–หลังแก้

คำสั่งเดิมก่อนและหลัง implementation:

```text
node node_modules/vitest/vitest.mjs run tests/session-navigation.test.ts tests/client-permission-recovery.test.ts --reporter=verbose
```

- [RED](review-evidence-20261214/red.txt): 2 failed / 14 passed (16); failure จริงคือ checking ยัง true และ intentional logout เรียก expiry callback
- [GREEN](review-evidence-20261214/green.txt): 25 passed / 0 failed (2 files) หลังเพิ่มการตรวจ broadcast, malformed/legacy hints, genuine expiry, server authority และ late-result ownership เพิ่มเติม
- `npm run build`: TypeScript server/client และ Vite production build ผ่าน
- [Browser](review-evidence-20261214/browser.txt): 4 passed / 0 failed; 2 cases × desktop/mobile ใช้ built client จริงกับ mocked API และสองแท็บจริง ทดสอบ global expiry adapter ระหว่าง held navigation และการคลิก Sign out อีกแท็บพร้อม storage event จริง ไม่ใช่ production UI/UAT หรือ DB test
- Browser regressions อยู่ `tests/e2e/session-sync.spec.ts` และถูกรวมใน CI Playwright suite เดิม การรันในเครื่องใช้ Vite preview/Chrome และ config เฉพาะในเครื่องเพื่อไม่เรียก DB

โค้ดแอปเปลี่ยนเฉพาะ `client/src/App.tsx`, `client/src/api.ts`, `client/src/session-sync.ts`; regression อยู่ `tests/session-navigation.test.ts` และ `tests/e2e/session-sync.spec.ts` ไม่มี server/schema/business-rule/session-lifetime change

## รุ่นและขอบเขตการยืนยัน

ผลนี้เป็น candidate source ใหม่หลัง review จึง **ไม่เท่ากับ deployed/demo H** (`324872803761e8ef2fcdc502d1656364dfc08d64`) และไม่ใช่การ deploy โค้ดแก้ขึ้นเว็บ `runtime-manifest.json` คง H เดิมตามประวัติ; ห้ามใช้ผลเทียบของ c238799 เป็นผลเทียบของหัวใหม่ รายงาน/PDF รุ่นเดิมยังเป็น snapshot ก่อนแก้ ไม่สร้างผล teammate UI หรือ independent acceptance ขึ้นแทนผู้ตรวจ

ผล CI ของ exact head ใหม่และคำตอบ reviewer บันทึกใน PR #129 หลัง push ไม่มี Approve/merge/deploy/ฐานข้อมูลจริงเปลี่ยนจากงานรอบนี้
