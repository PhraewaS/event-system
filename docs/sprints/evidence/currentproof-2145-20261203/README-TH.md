# Actual currentProof — independent review

รอบวันที่3ธ.ค.2026 เวลา21:45–22:30น.ไทย · สถานะ **รอผลรีวิว ไม่ใช่ approval หรือ check-only receipt**

currentProof เก็บจริงเวลา **21:48:17.310935น.** ครบ13fields/11checks; ใช้ประวัติที่รับรองแล้วโดยไม่ทำ fence/UAT ซ้ำ

| เนื้อหา | Canonical body hash |
| --- | --- |
| currentProof.json | `sha256:e63de35ab1f1995cecb86245037f3a6e6e13b2e2f0328543c463560acb1a665c` |
| full-config.json | `sha256:b7f5691efc42d91ff1ae8b3653918af565b0fd9cf67184077a2807b72400ba5d` |
| Historical fence ที่รับรองแล้ว | `sha256:59d7591ebe334f5283fa7a48d0fc3b2dcc48851211e68895cee5ab7b9d2bcc7e` |
| Historical workflow ที่รับรองแล้ว | `sha256:86bf8e66ce803a621f8950504dbe86f19c9778cb4c30e00a228d6fb3be40a3b5` |

## วิธีตรวจ

1. แตก ZIP แล้วรัน `python verify-current-content.py` ตรวจ raw file manifest, canonical bodies, full config และ schema helpers แบบ offline ไม่เรียก gate/Cloud/SQL
2. อ่าน currentProof.json, inventoryEvidence.json, continuityEvidence.json และ actual-hash-index.json เทียบหลักฐานสดในแพ็กเกจ โดยเฉพาะ DELTA-ASSESSMENT.json กับ current-audit-delta.json และ user-authorization.json
3. config-export-verification.json บอกข้อจำกัดของ cloud reader; SQL identities/OIDs/ACL/ledger และ persistence รองรับแยกใน current-sql-profile/current-registration-persistence ไม่อ้าง cloud reader ตัวเดียวตรวจครบทุกอย่าง
4. ใช้ historical hashes ที่รับรองใน Issue#8#7378220944 และ receipt โดยไม่ตรวจประวัติใหม่ทั้งหมด ต้นทางประวัติครบอยู่ที่ [accepted-history packet](https://github.com/PhraewaS/event-system/issues/8#issuecomment-7378443030)
5. ตอบใน Issue#8 ว่า APPROVED หรือ NEEDS CHANGES **หลังตรวจเนื้อหาจริง** พร้อม currentProofHash/configReviewHash/historical hashes ข้างต้นและระบุขอบเขตที่รับรอง เวลาของคำตอบใช้ GitHub server time ไม่ใส่เวลาย้อนหลัง

## ผลที่สังเกตและขอบเขต

- Service revision16/traffic100/no tags/config hashเดิม/lifecycle=false; เข้า maintenance ด้วย ingress-only operation จริง ไม่มี deployment
- Backup1796266800000ยัง SUCCESSFUL; ผู้ใช้ยอมรับ exposure/untested restore และ recovery owner guluJa แล้ว ไม่มี backup/restore ใหม่
- Replacement profiles/roleOIDs/ACL/ledger ผ่าน; old sessions0, LOGIN=trueตามวิธี credential retirement, membershipsว่าง; runtimeไม่เป็นowner ส่วน migrator SET owner pathคงตาม scope ที่รับรอง
- Tracked registration IDs3รายการยังอยู่; invariantsที่ตรวจเป็น0; ไม่สร้าง/จอง/ยกเลิก/เช็กอินใหม่
- Jobs/actions/build snapshotsไม่พบงานactiveในscopeที่ตรวจ Scheduler/EventarcยังDISABLED; Pub/Subtopics/subscriptionsไม่มีรายการในproject scope ไม่อ้างว่าdisabledแปลว่าไม่มีstored/in-flight trigger
- Auditdelta9eventsประเมินตามmetadataแล้ว เป็นการคืนingressเดิม/เข้าingressรอบนี้/actAs authorizationที่เกี่ยวข้อง/expected SQL connections ไม่มีunresolved relevant changeตามnamed scope ทั้งนี้logsไม่ครอบคลุมทุกSQLwrite/message/token/foreignproject
- Querycutoffจริง21:46:40.586357; terminalmaintenanceobservation21:48:17.310935 ช่วงท้ายอ้างrenewednamed-channel controls ไม่เพิ่มเวลาauditqueryย้อนหลัง
- ความพร้อมreviewerช่วงใหม่บันทึกจากคำยืนยันผู้ใช้ ไม่อ้างว่าคอมเมนต์ช่วง20:15เดิมเป็นคำรับรอง21:45 และยังไม่สร้างreview.state=APPROVED

อายุ900/300/60วินาทีตามcontractยังใช้ หากทำขั้นต่อไปต้องมีactual review/readbackและuser authorizationแยก รอบนี้ยังไม่check-only/activation/deploy/DBwrites/รหัส/roles/sessions/IAM/WIF/variables changes คืนingressภายใน22:30; ไม่มีDBrestoreอัตโนมัติ
