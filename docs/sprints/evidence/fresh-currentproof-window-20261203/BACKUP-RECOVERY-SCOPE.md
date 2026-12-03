# ขอบเขต backup/recovery สำหรับรอบเก็บ currentProof

| รายการ | ขอบเขตที่เสนอ |
| --- | --- |
| Instance | `cpe334-omega-3:asia-southeast1:gather-pg` |
| Existing backup | `1796266800000` — AUTOMATED, POSTGRES_17, location asia |
| สถานะที่ตรวจ | SUCCESSFUL; metadata GET วันนี้ 3 ธ.ค. 19:35:55 น. |
| ช่วง backup เวลาไทย | เริ่ม 10:31:29.903 น.; สิ้นสุด 10:32:10.587 น. วันนี้ |
| ผู้ตัดสินใจและรับความเสี่ยง | เสนอ guluJa; ต้องได้รับคำยอมรับจริงก่อนเริ่ม |
| ผู้รับผิดชอบข้อมูลหลัง backup/reconciliation | เสนอ guluJa; ไม่มีการมอบหมาย restore ให้ reviewer โดยปริยาย |

**ข้อจำกัด:** SUCCESSFUL เป็นผล metadata ไม่ใช่ผลทดสอบ restore/PITR และไม่ได้ยืนยัน recovery point ที่แน่นอนหรือ zero data loss เวลา backup อยู่หลัง migration 004 และ fixtures ที่ทราบตามลำดับเวลาเท่านั้น ไม่ใช่การเปิดตรวจ contents ภายใน backup

ใช้เวลา **เริ่ม backup 10:31:29 น.** เป็นจุดเริ่มความเสี่ยงแบบ conservative: หากกู้คืนจริง ข้อมูลหลังเวลานี้อาจไม่อยู่ครบและต้องเก็บ/reconcile เพิ่ม จำนวนรายการ/IDs/hashes/logs ไม่ทดแทน logical backup หรือรับรองว่ากู้ข้อมูลล่าสุดได้ครบ

ผล list ที่แนบยืนยัน availability ณ เวลาตรวจ ไม่รับประกัน retention ต่อไปโดยไม่มีกำหนด ไม่อ้าง PITR/restore test หรือ RTO ที่ยังไม่พิสูจน์ ก่อนเก็บ proof ต้อง GET ยืนยัน backup ID เดิมยัง SUCCESSFUL/available หากหายหรือเปลี่ยนสถานะให้หยุด ไม่เลือกตัวอื่นหรือสร้าง backup ใหม่เอง

**Recovery ที่รวมใน window:** คืน ingress เดิมของ service เดิมภายใน 21:00 น. หลังตรวจ UID/operation และ configuration ที่คงเดิม lifecycle=false การเก็บ proof/รีวิวไม่ผ่านไม่เป็นเหตุให้ restore ฐานข้อมูลอัตโนมัติ

**หากจำเป็นต้อง DB restore จริง:** หยุดการดำเนินการและขออนุมัติแยก พร้อม target, permissions, วิธีเก็บข้อมูลหลัง backup ในพื้นที่ส่วนตัวที่อนุญาต, downtime, ขั้นตอนกู้คืนและ reconciliation ก่อนเขียนทับปลายทาง ห้าม restore/export/reapply migration/seed/reset หรือ reconciliation writes ภายใต้คำอนุมัติรอบนี้

หากผู้ใช้ไม่ยอมรับ exposure ตามนี้ ต้องตกลงแผน backup/recovery ใหม่ก่อน maintenance รอบนี้ ไม่ถือว่าการมี backup เป็นการยอมรับความเสี่ยงแทนผู้ใช้
