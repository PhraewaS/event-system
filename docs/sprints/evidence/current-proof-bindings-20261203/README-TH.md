# Current proof / historical bindings — review packet

สถานะ: **จัดครบรูปแบบเพื่อรีวิว ยังใช้รัน gate ไม่ได้** · source `89d0d06` · Issue#8 · 3ธันวาคม2026

## ไฟล์หลัก

| ไฟล์ | เนื้อหา |
| --- | --- |
| `currentProof.DRAFT.json` | ครบ13fieldตามcontract; checksครบ11ชื่อ; inventory/continuityแนบbody/hash/evidenceRef |
| `historicalEvidence.DRAFT.json` | fence/workflowสองattachments พร้อมfull-body hashes; ไม่ใช้ZIP hashแทนbody |
| `historical-fence.DRAFT.json` | schema CP_FENCE_HISTORY_V2ครบfields; method/target/flags/OIDs/28P01/window29พ.ย.เดิม |
| `historical-workflow.json` | ไฟล์เดิมbyte-for-byte; candidate89d0d06/revision16; เวลาและhashไม่เปลี่ยน |
| `historical-scope-decision.PROPOSAL.json` | รายการdecision patchที่ขอreviewerรับรอง พร้อมhashผลลัพธ์ที่คำนวณล่วงหน้าแบบconditional; ยังไม่apply/อนุมัติ |
| `source-to-field-map.json` / `current-check-sources.json` | ต้นทางและขอบเขตของ16historical/11current checks |
| `hash-index.json` / `SHA256.json` | แยกcanonical body hashesกับraw-file hashesชัดเจน |

`false` ในdraftที่ระบุว่าdecision pendingหมายถึงยังไม่มีการรับรองขอบเขต ไม่ใช่การรายงานว่าfence/UATเดิมทดสอบไม่ผ่าน. ไม่มีreview.state=APPROVED, post-review readbackหรือoperational trust-fileสร้างขึ้น

## เวลาและข้อมูลเดิม

- Fence:29พ.ย.13:15–14:15น.; facts verified/completed13:46:05ตามต้นฉบับ. LOGINยังtrueตามcredential-retirement method; ไม่อ้างNOLOGIN
- Normal/access baselineภายในfence draftอ้างselected casesก่อนfenceของsource3e48a9e วันที่28พ.ย.UTC/29พ.ย.ไทย เวลาจริง. ไม่ย้ายpost-fence journeyเวลา16–17น.มาอ้างว่าเกิดก่อน13:46น. ส่วนworkflow89d0d06เป็นartifact2ธ.ค.แยกและหลังfenceจริง
- Current snapshot: `verifiedAt=2026-12-03T11:19:49.994423+00:00` ใช้เวลาfinal data collectionที่มีอยู่ ไม่ใช้เวลาassembleไฟล์วันนี้ต่ออายุ. ข้อมูลliveหลักเก็บ18:18น.; auditquerycutoff18:19:43 และresponsecollected18:19:49. ช่วงท้ายอ้างreported window controlsแยกจากaudit coverage ไม่เพิ่มช่วงqueryย้อนหลัง
- คืนingressแล้ว18:34:40น. snapshotนี้เกิน900วินาทีตอนจัดไฟล์ จึงไม่ใช่current operational proof แม้fields/hashถูกต้อง. การใช้จริงต้องมีfresh current observations/reviewในwindowที่อนุมัติ ไม่ทำhistorical fence/UATซ้ำ

## ขอdecisionครั้งเดียวสำหรับส่วนที่ใช้ซ้ำได้

ให้PhraewaSตรวจhistoryทั้งหมดและsource mapping โดยเฉพาะ4checkที่ยังไม่established: inventoryComplete, noUncontrolledPaths, replacementSecretIsolationVerified, migrationProfileVerified และcontrolled owner SET path (`privilegedPathReviewed`). Human/admin exceptionsไม่ถูกอ้างว่าลบสิทธิ์หมด; migrator SET=true/ADMIN=false/INHERIT=falseยังอยู่ตามcontract

หากยอมรับครบ ให้ตรวจexact patchในproposalและยืนยัน **resulting fence hash `sha256:59d7591ebe334f5283fa7a48d0fc3b2dcc48851211e68895cee5ab7b9d2bcc7e`** พร้อมworkflow hash `sha256:86bf8e66ce803a621f8950504dbe86f19c9778cb4c30e00a228d6fb3be40a3b5` จากการตรวจเนื้อหาเอง. นี่เป็นข้อเสนอhashไม่ใช่trusted pin. หลังactual decisionจึงapplyเฉพาะpatchที่รับรองและเทียบhashเดิม ไม่มีการแก้fence/เวลา/ทดสอบซ้ำ

ถ้าไม่ยอมรับ ให้ระบุfield/source/ขอบเขตที่ไม่รองรับเฉพาะ ไม่ขอauditทั้งระบบหรือรันfence/UATใหม่โดยไม่จำเป็น. CurrentProof draftไม่ขอAPPROVEDย้อนหลัง เพราะmaintenanceจบและข้อมูลไม่สดแล้ว

ก่อนfuture check-onlyยังต้องมีuserยอมรับbackup/recovery exposureอย่างเฉพาะเจาะจง หรืออนุมัติแนวทางbackupที่เหมาะสมแยก. Successful backup metadata/การรับทราบข้อจำกัดโดยreviewerไม่ใช่การยอมรับความเสี่ยงแทนผู้ใช้. รอบนี้ไม่ขอ/ไม่ทำbackupหรือrestore

## ตรวจoffline

แตกZIPแล้วรัน `python verify-bindings.py`. ตรวจfile hashes, canonical bodies,exact field names,scope/chronology,unchanged workflow และการrejectdraftที่ยังไม่approvedโดยpure schema helpersจากaccepted source. ไม่เรียกcoordinator/check-only/GCP/SQL ไม่ใช้mock approvalทำให้proofผ่าน. Testของconditional proposed hashตรวจรูปแบบเท่านั้น ไม่รับรองfactsแทนreviewer

ไม่มีการแก้main/staging/contract/STS/code ไม่สร้างPR ไม่deploy ไม่เปลี่ยนDB ไม่เปิดlifecycle. เก็บoperational trusted pinsนอกcheckoutเฉพาะหลังactual independent acceptance; ไม่คัดลอกcandidatehashจากpacketมาเป็นtrustโดยอัตโนมัติ
