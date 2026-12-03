# Window result — 3 December 2026

จบรอบ maintenance/read-only collection/independent observation review และคืน public ingress แล้วภายใน18:15–19:00น.ที่ผู้ใช้อนุมัติ

- เข้าสู่ ingress internal18:18น.; observation packetมี27ไฟล์พร้อมoffline verifierและcanonical hashes
- PhraewaS รีวิว actual observations ผ่านตามขอบเขต พร้อมbody/config hashesในIssue#8 เวลา18:28:37น. server time
- คืน ingress ALL สำเร็จ18:34:40น.; exact operation a319a53d-d7ac-441f-a6a1-dc19d0d2ce77 จบสำเร็จ
- ทั้งสองhostname /eventsและ/ready รวม4GETได้200. Revision16, traffic100%, ไม่มีtag, template/identities/secretsตรงก่อนmaintenance; lifecycle=false

อ่านรายละเอียดใน WINDOW-RESULT.json, independent-observation-review.json และ restoration metadata/HTTP logsที่แนบ. ZIPต้นฉบับและhashเดิมไม่เปลี่ยน; maintenanceActiveในsnapshotหมายถึงเวลาเก็บเท่านั้น ผลปัจจุบันให้ใช้window-restored.json

ผลreviewจำกัดobservations ไม่ใช่currentProof/final fence pins approval. ไม่มีcheck-only/activation/restore/SQLwrites/password/membership/session/deploy/migrationในรอบนี้. ขั้นถัดไปต้องเตรียมschema-complete current proof/historical bindingsจากหลักฐานที่มีและรับคำตัดสินตามcontractก่อนขอuser decision-only approval. ข้อมูลที่ต้องสดต้องเก็บในช่วงที่อนุมัติจริง ไม่เปลี่ยนtimestampของชุดเก่าหรือทำhistorical fence/UATซ้ำ
