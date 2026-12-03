# Accepted historical bindings

**จบส่วน historical bindings แล้ว** ตาม [actual independent acceptance ของ PhraewaS](https://github.com/PhraewaS/event-system/issues/8#issuecomment-7378220944) วันที่3ธันวาคม2026 เวลา19:25:52น.ไทย

## ผล apply และ hash

Applyเฉพาะ inventoryComplete, noUncontrolledPaths, replacementSecretIsolationVerified, migrationProfileVerified และ migrationProfile.privilegedPathReviewed จากfalseเป็นtrueตามexact proposal. Recursive diffยืนยันเปลี่ยนเพียง5pathsนี้; method/target/implementation/flags/baselines/event timesคงเดิม

| Binding | Accepted full-body canonical SHA256 |
| --- | --- |
| Fence | `sha256:59d7591ebe334f5283fa7a48d0fc3b2dcc48851211e68895cee5ab7b9d2bcc7e` |
| Workflow | `sha256:86bf8e66ce803a621f8950504dbe86f19c9778cb4c30e00a228d6fb3be40a3b5` |

Fenceผลจริงตรงทั้งreviewed resulting hashและproposal. Workflowคงไฟล์เดิมbyte-for-byte. ตรวจsupported historical schemasจากaccepted sourceโดยpure helper functions ไม่เรียกcoordinator/check-only

ไฟล์หลัก: `historicalEvidence.ACCEPTED.json`, `historical-fence.ACCEPTED.json`, `historical-workflow.json`, `HISTORY-PATCH-READBACK.json`, `HISTORY-ACCEPTANCE-RECEIPT.json`. คำยอมรับจริง/เวลาserverอยู่ใน`independent-history-acceptance.json`; เวลาreviewไม่ถูกย้ายไปเป็นเวลาfence29พ.ย.

## ขอบเขตที่รับรอง

Named human/admin/platform exceptionsและcontrolled migrator SET owner pathตามmatrixได้รับการยอมรับ ไม่ได้แปลว่าถอนprivileged pathsทั้งหมด. G03เป็นGoogle-managed exceptionโดยจำกัดการอนุมานย้อนหลังที่project-owned configuration/available audit records ไม่ใช่runtime snapshotย้อนหลังหรือทุกmessage/token/foreign-project route; Eventarc disabledไม่ใช่proofว่าไม่มีstored/in-flight triggers

## การใช้ต่อ

`NEXT-CURRENT-PROOF-INPUTS.json` ระบุhistory hashesที่ต้องใช้แทนdraft hashเก่า. CurrentProofเดิมยังไม่สดและไม่ถูกอนุมัติย้อนหลัง. เหลือเฉพาะfresh current-window evidence/review/backup-recovery exposure decisionและuser decision-only approvalก่อนcheck-only. ไม่ต้องทำhistorical fence/UAT/hash reviewเดิมซ้ำหากเนื้อหา/ขอบเขต/คำยอมรับไม่เปลี่ยน

เก็บindependent history receiptแยกนอกexecutable checkoutและนอกZIPด้วย; ไม่ติดตั้งCP_V2_TRUST_PATH/เปลี่ยนenvironmentหรือสร้างexecutionApprovers/activation approval. Future operatorต้องใช้trusted selectionจากคำยอมรับจริง ไม่เชื่อเพียงhashที่bundleส่งมาเอง

แตกZIPแล้วรัน `python verify-accepted-history.py` เพื่อตรวจfile/body hashes, exact5-field patch, unchanged event facts/time, actual review binding และhistorical schemasแบบoffline

ไม่มีGCP/SQL calls, fence/UAT rerun, check-only, deploy, DB/lifecycle/permissions/variables changes หรือPRใหม่ในรอบนี้. Main/stagingและsource89d0d06คงเดิม
