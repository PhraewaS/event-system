# F-05A closeout — สิ่งที่ยังต้องทำจริง

1 ธันวาคม 2026 · `guluJa` / requested reviewer `PhraewaS` · [Issue #8](https://github.com/PhraewaS/event-system/issues/8)

อ้างอิง S2-A-01–12 ใน [business contract](../features/F-05A-registration-lifecycle.md), existing implementation/RED/GREEN ใน [record](F-05A-implementation.md), F-05B regression และ [RG-3 proposal](../features/F-05A-release-gate-v3.md)

## สถานะและ dependency

- Business implementation และ reviewed integration ของ F-05A/B มีแล้ว; main `ec879fb` CI ผ่านตามประวัติ PR #101
- Latest retained actual deployed observations ยังเป็น candidate `gather-00015-84s`, app source `3e48a9e`, lifecycle=false จึงยังไม่มี live cancel/reactivate acceptance; PR นี้ไม่ได้อ่าน/เปลี่ยน state จริงใหม่
- Historical fence/normal journey/quota/access/owner roster/capacity/persistence evidence ใช้ต่อใน scope เดิม ไม่ทำใหม่เพียงเพราะอายุเอกสาร
- RG-3 เป็น proposed design; ต้อง review→implementation/RED/GREEN/regression→staging/main review ก่อนใช้ ไม่มี code/gate semantics เปลี่ยนใน docs PR นี้

## หลังได้รับ execution approval และเปิด lifecycle จริง

ต้องมี actual user authorization ครอบคลุม selected synthetic-data acceptance writes ด้วย สามารถขอรวมกับการอนุมัติ activation เป็น scope เดียวที่ชัดเจนได้; flag-only approval ไม่อนุมัติ data writes เพิ่มโดยอัตโนมัติ

ใช้ synthetic Participant/Organizer data บน exact assessed candidate; เลือกกิจกรรมที่ deadline ยังไม่ผ่านและมี place/quota พอ ระบุ IDs/UTC+7 times/source/revision ค่าจริง ไม่ใส่คำว่า PASS ก่อนทำ

| Evidence ID / AC | ขั้นตรวจที่ยังขาด | สิ่งที่ต้องบันทึก |
| --- | --- | --- |
| F05A-LIVE-01 / S2-A-02 | own ACTIVE → cancel ก่อน deadline | HTTP200, same registration ID/createdAt, CANCELLED/cancelledAt; active capacity/quota ลดหนึ่ง และ reload/read from fresh connection ตรงกัน |
| F05A-LIVE-02 / S2-A-03 | cancel เดิมซ้ำ | HTTP200 state/ID/cancelledAt เดิม counts ไม่ลดซ้ำ; exact cutoff behavior มี automated evidence เดิมประกอบ |
| F05A-LIVE-03 / S2-A-05 | POST กลับ ACTIVE ของคู่เดิม | HTTP200 same ID/createdAt, cancelledAt cleared/registeredAt updated, active capacity/quotaเพิ่มหนึ่ง ไม่สร้าง row ซ้ำ; reload/persistence ตรงกัน |
| F05A-LIVE-04 / S2-A-06/07/09 | targeted rule + cross-feature rejection หลัง activation | meaningful full/quota/deadline rejection ตาม fixture ที่ปลอดภัย พร้อมก่อน/หลังไม่มี unintended row/count change; owner capacity/roster ใช้ ACTIVE ถูก ไม่ replay ทุก journey เดิม |
| F05A-LIVE-05 / S2-A-08 | anonymous/wrong-role/foreign record cancel/reactivate ตาม applicable API | actual401/403/404, no data change; ไม่อาศัย UI ซ่อนปุ่มอย่างเดียว |
| F05A-LIVE-06 / S2-A-10/11/12 | selected responsive UI + persistence/session/regression | cancel/reactivate UI แสดง state/countถูกพร้อม API evidence, persisted IDs และ version; link exact automated race/upgrade/browser results ที่มีอยู่ ห้ามอ้าง CI source เก่าเป็นผล candidate ใหม่ |

ไม่จำเป็นต้องสร้าง test framework ใหม่หรือทำ production last-seat race/DB fence ซ้ำ เคส boundary/concurrency/upgrade ของเดิมต้องมีผล actual ที่ยัง applicable; ถ้า source/schema เปลี่ยนให้รัน targeted automated regression ที่ได้รับผลกระทบ

## ปิดงานและใช้ใน Deliverable 2

1. อัปเดต S2-A completion matrix: AC → actual tests/results → source/release/live evidence; แยก implemented/tested/accepted
2. Reviewer ตรวจ meaningful business results + preserved F-05B/S1/Lab7 scope แล้วจึงสรุป acceptance และปิด #8 ถ้าขอบเขตทั้ง F-05A/B ครบจริง
3. PDF เลือก cancel/reactivate และ capacity เป็นสอง meaningful S2 features พร้อม test excerpts/rule/access/persistence/review/release ตามโจทย์ ไม่แนบ internal gate ZIP ทั้งชุด
4. F-06 #9 ต้องมี contract ของ remaining work และอย่างน้อย check-in/idempotence ที่ทำและทดสอบจริงใน integrated deployed candidate จึงจะครบส่วน Sprint3 ของ Deliverable2 การปิด F-05A ไม่เท่ากับส่ง Deliverable2ได้ทันที

ไม่มี deployment/DB mutation/lifecycle operation หรือ runtime test result ใหม่จากเอกสารนี้
