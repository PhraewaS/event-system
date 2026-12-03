# Named exceptions — historical binding review

ตอบ review ของ PhraewaS ใน Issue #8 วันที่ 3 ธันวาคม 2026 เวลา18:54 น. เฉพาะ inventoryComplete, noUncontrolledPaths และ replacementSecretIsolationVerified

**สิ่งที่เพิ่ม:** ตารางเชื่อมเส้นทางที่พบในหลักฐานเดิมกับ principal/resource, ผู้ควบคุม, วิธีควบคุม, เวลา และ source IDs E01–E26. `NAMED-PATHS.csv` ใช้อ่านเร็ว; `NAMED-PATHS.json` มีรายละเอียดและ exact nine-tuple boundaries; `SOURCE-INDEX.json` ระบุไฟล์/hash/เวลา/ข้อจำกัดของแต่ละต้นทาง

| กลุ่ม | รายการ |
| --- | --- |
| Human/admin | H01 guluJa, H02 PhraewaS/Owner+organization admin, H03 postgres login |
| WIF/deploy | W01 github-main→v2 binding, W02 old/v2 deployer scoped-denial evidence |
| Workloads | L01 old runner/revisions/seed-reset, R01 allowed runtime-v2, R02 migrator→owner SET |
| Platform | B01 Cloud Build execution SA, G01 Build agent, G02 Run agent, G03 Pub/Sub agent, G04 registry agents, G05 default Compute SA, G06 Cloud SQL system roles |
| Dispatch | S01 Scheduler-disabled/manual/external boundary |

ผู้รับผิดชอบการดำเนินงานของทีมคือ guluJa; PhraewaS ควบคุมการกระทำผ่านบัญชี/ช่องทางของตนและเป็น independent reviewer. Google ควบคุม managed service agents/system roles. การระบุ project entrypoint owner ไม่ได้แปลว่าทีมควบคุม Google-internal process หรือถอนสิทธิ์ platform แล้ว

## เวลาและขอบเขตที่ต้องแยก

1. Policy/asset/SQL snapshots ก่อน fence29พ.ย. มีเวลาเดิม; event facts รักษา window13:15–14:15และverified13:46ตามต้นฉบับ
2. Snapshot1ธ.ค. และ commitment3ธ.ค. ใช้อ้างตามเวลาจริง ไม่ย้อนให้เป็นหลักฐานว่าทุก privileged actor ถูกควบคุมตลอด29พ.ย.
3. Window3ธ.ค.18:15–19:00 เป็นคำมั่นควบคุมช่องทางที่ผู้ใช้รายงาน; actual public maintenance18:18–18:34เท่านั้น ไม่มีการเริ่ม maintenance ใหม่ในรอบนี้
4. Audit segments เป็น available metadata ไม่ใช่ประวัติทุก SQL write/token issuance; no-log/zero-session/zero-indexed-resource ไม่เท่ากับไม่มีเส้นทางทั้งหมด

## ขอผู้รีวิวตัดสินเฉพาะ named scope

ตรวจ matrix นี้ร่วมกับ draft/proposalเดิม. หากขอบเขต named exceptions รองรับ contract ให้ยืนยันเป็นข้อ ๆ และ exact resulting body hashตามproposalเดิม พร้อมworkflow hashที่ตรวจแล้ว. ถ้ายังไม่พอให้ระบุ **row ID + field + ช่วงเวลาที่ขาด + เหตุผลว่าเป็นเส้นทางที่เกี่ยวข้องกับ Gather อย่างไร** เพื่อแก้เฉพาะจุด ไม่กลับไป auditทั้งระบบหรือทำfence/UATซ้ำ

G03 Pub/Sub ยังคงข้อจำกัด runtime/in-flight/alternate delegation; H02/H03/S01 ยังคงข้อจำกัด personal/external/retrospective coverageตามแถว. ไม่เติมข้อความว่าได้รับคำยืนยันแล้วหากต้นทางไม่มี. Reviewer อาจยอมรับ bounded platform trust ที่ contract รองรับ หรือระบุ relevant residual path; ไม่ขอให้ waive unknownเป็นtrue

ข้อมูล owner SET ที่รับรองเป็นข้อเท็จจริงแล้วถูกเชื่อมใน R02. **ยังไม่ apply patch ทั้ง5fields ไม่เปลี่ยน migrationProfileVerified/privilegedPathReviewedแทนคำตัดสิน** และไม่สร้างtrusted pin. Draft/proposal/workflowเดิมคงbytes/hashทุกไฟล์

## ตรวจออฟไลน์

รัน `python verify-matrix.py` หลังแตก ZIP: ตรวจ hashes, reference coverage, mapping ของ principalทุกตัวใน project+six-SA snapshots, row IDs และ draft/proposal/workflowที่ไม่เปลี่ยน. นี่เป็นการตรวจเอกสาร/ความสัมพันธ์ ไม่ใช่ effective IAM test หรือ GCP acceptance

ไม่มี cloud/SQL calls, check-only, deploy, DB changes, lifecycle changes, PR หรือ main/staging changes ในรอบนี้. Current proofเดิมยังไม่สดและไม่พร้อมรันgate; รอบนี้เพิ่มเฉพาะข้อมูลให้ตัดสิน historical scope
