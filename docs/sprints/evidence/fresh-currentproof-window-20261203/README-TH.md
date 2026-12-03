# รอบเก็บ currentProof — ข้อเสนอเพื่ออนุมัติ

**3 ธันวาคม 2026 เวลา 20:15–21:00 น. (UTC+7), 45 นาที**

สถานะ: ยังไม่อนุมัติและยังไม่เริ่ม ต้องได้รับคำอนุมัติจากผู้ใช้และยืนยันว่า PhraewaS พร้อมก่อนเริ่ม หากไม่ทันเวลาให้เสนอช่วงใหม่ ไม่เริ่มย้อนหลังหรือขยายเวลาเอง

## สิ่งที่จะดำเนินการ

1. เปลี่ยนเฉพาะ ingress เป็น INTERNAL_ONLY และตรวจผลกับ service UID/operation จริง คง revision `gather-00016-wvx`, traffic 100%, image/identities/secrets และ lifecycle=false
2. เก็บ metadata และ SQL แบบอ่านอย่างเดียว: target/configuration, backup ที่ระบุ, role/ACL/session count, persistence ของรายการเดิม และเฉพาะ inventory/audit delta ที่เกี่ยวข้อง
3. ประกอบ **currentProof ครบ 13 fields / 11 checks** พร้อม inventory/continuity attachments และ canonical hashes จากผลจริงทันที ไม่ส่งเพียง observation summary และไม่กรอกผลผ่านล่วงหน้า
4. ให้ PhraewaS ตรวจ full normalized currentProof, configuration และ hash ของชุดใหม่ โดยอ้าง historical hashes ที่รับรองแล้วโดยไม่ตรวจ fence/UAT เดิมซ้ำ
5. คืน ingress เดิมภายใน 21:00 น. รวมกรณีข้อมูลไม่ครบหรือรีวิวไม่ทัน ตรวจ operation/UID/template/traffic และ lifecycle=false ก่อนคืน ไม่เขียนทับการเปลี่ยนแปลงอื่นที่ไม่คาดหมาย

| เวลาไทย | งานตามแผน |
| --- | --- |
| 20:15–20:18 | เข้า maintenance หลังได้รับอนุมัติและ reviewer พร้อม |
| 20:18–20:23 | เก็บข้อมูลปัจจุบันและ delta ที่จำเป็น |
| 20:23–20:24 | ประกอบ currentProof/config และเผยแพร่ actual hashes |
| 20:24–20:31 | Independent review โดย PhraewaS |
| หลังผลรีวิว | หากผ่านและเวลายังพอ จึงเสนอคำอนุมัติ check-only แยก |
| ภายใน 21:00 | คืน ingress และบันทึกผล; ไม่มี activation อัตโนมัติ |

เวลาเป็นงบประสานงาน ไม่ใช่การรับประกันระยะเวลา API/รีวิว อายุ currentProof/readback/in-process cloud observation ต้องไม่เกิน 900/300/60 วินาทีตาม contract หากหมดอายุให้หยุด ไม่ต่อ timestamp ของหลักฐานเดิม

## Backup และ recovery

เสนอ existing automated backup `1796266800000` ของ `gather-pg` ตรวจ metadata วันนี้ 19:35 น. เป็น SUCCESSFUL เริ่ม 10:31:29.903 น. สิ้นสุด 10:32:10.587 น. ต้องยืนยันว่า backup เดิมยังใช้ได้ใน window และผู้ใช้ยอมรับขอบเขตใน BACKUP-RECOVERY-SCOPE.md ก่อนเริ่ม

การคืน ingress เป็น recovery ที่รวมในรอบนี้ ส่วน DB restore, export, reapply และ reconciliation writes ต้องอนุมัติแยก ไม่ใช้ maintenance approval แทน ผู้ตัดสินใจ recovery และรับผิดชอบข้อมูลหลัง backup ที่เสนอคือ guluJa; ยังไม่มีคำยอมรับความเสี่ยงแทนผู้ใช้

## Historical bindings ที่ใช้

ใช้คำรับรอง [PhraewaS วันที่ 3 ธ.ค. 19:25:52 น.](https://github.com/PhraewaS/event-system/issues/8#issuecomment-7378220944) และ resulting hashes ที่อ่านกลับแล้ว:

- Fence: `sha256:59d7591ebe334f5283fa7a48d0fc3b2dcc48851211e68895cee5ab7b9d2bcc7e`
- Workflow: `sha256:86bf8e66ce803a621f8950504dbe86f19c9778cb4c30e00a228d6fb3be40a3b5`

คง named exceptions และ controlled migrator SET owner path ตามขอบเขตที่รับรอง ไม่ขยายเป็นคำรับรองว่า privileged paths ทั้งหมดถูกถอนแล้ว รอบใหม่ขอเพียงต่ออายุการงดสั่งงานของช่องทางเดิมและแจ้งการเปลี่ยนแปลง ไม่ไล่ตรวจรายการเก่าทั้งหมดใหม่

## ไฟล์สำหรับดำเนินการต่อ

- WINDOW-PROPOSAL.json — target, ขอบเขต, ข้อจำกัดและเวลาเสนอ
- CURRENT-PROOF-COLLECTION-MAP.json — fields/checks และข้อมูลสดที่ใช้รองรับแต่ละข้อ
- BACKUP-RECOVERY-SCOPE.md — backup reference และความเสี่ยงที่ต้องตัดสินใจ
- APPROVAL-MESSAGE-TH.txt — ข้อความเสนอให้ผู้ใช้พิจารณา ยังไม่ใช่ actual approval
- REVIEWER-READINESS-TH.txt — ยืนยันความพร้อมสำหรับช่วงใหม่โดยไม่ตรวจ history ซ้ำ
- verify-preparation.py / FILE-SHA256.json — ตรวจความครบถ้วนและ hashes แบบ offline

ไม่มี actual currentProof/current review/decision-only authorization ถูกสร้างล่วงหน้า การเตรียมนี้อ่าน existing backup metadata และตรวจเอกสาร/hash เท่านั้น ไม่เริ่ม maintenance/check-only ไม่ deploy ไม่เปลี่ยนฐานข้อมูลหรือเปิด lifecycle
