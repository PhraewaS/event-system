> Status update, 2 December 2026: authorized traffic-only promotion is complete, lifecycle remains false. [Actual result and configuration export](../candidate107-traffic-promotion-20261202/README.md). The preparation below records the earlier pre-promotion state; its original ZIP/workflow/fence evidence remains unchanged.

# Candidate107 release / activation gate preparation

Accepted application and gate source: `89d0d065dddfe015c74c001c76da47981ceb4bf1`. Candidate: `gather-00016-wvx`.

This branch stores evidence only. It does not replace accepted source, change main/staging, open a PR, deploy, promote traffic, execute check-only, approve proof or activate lifecycle.

[Download prepared ZIP](Gather-Candidate107-Release-Gate-Preparation-2026-12-02.zip) — SHA256 `ebbf8252c2051f065570097b953d66c44d525ebb19c3fc9f201ed427460fa59d`. The ZIP includes original historical fence files, retained prior supporting observations, completed candidate acceptance and a portable offline verifier. Original dates and historical bodies are retained.

Workflow canonical hash: `sha256:86bf8e66ce803a621f8950504dbe86f19c9778cb4c30e00a228d6fb3be40a3b5`. Schema/hash validation passed against accepted source modules; the workflow artifact is **not independently approved** and is not fresh current proof.

Latest actual candidate acceptance: https://github.com/PhraewaS/event-system/issues/8#issuecomment-7347893055

## Next authorized step required

Traffic-only promotion of `gather-00016-wvx` to100% and removal of candidate107 test tag, preserving lifecycle=false and the existing template/identities/secrets. This is proposed only; current recorded production traffic remains `gather-00015-84s`100%.

The corrected metadata reader reports `TRAFFIC_NOT_EXCLUSIVE` under the current intentionally split main/test routes. This is an expected guard, not a source defect or check-only result. Do not bypass it or rerun the completed DB fence/journey.

After independently reviewed historical mapping and an explicitly authorized current window, collect current/config observations, obtain exact-hash independent approval and decision-only authorization, then check-only. Execution/activation needs separate authorization. No reviewer state, current-proof hash or execution approval is fabricated here.

Existing backup reference1796180400000 was observed SUCCESSFUL; it predates migration004/new candidate data. Recovery needs explicit scope/reconciliation and is not a claim of tested restore/PITR or zero data loss.

## Operator sequence

Release / activation gate — candidate107
2 ธันวาคม 2026 · Issue #8 · เตรียมเท่านั้น ยังไม่อนุมัติหรือดำเนินการเปลี่ยนระบบ

รุ่นที่ใช้ต่อ
main / accepted gate source: 89d0d065dddfe015c74c001c76da47981ceb4bf1
candidate: gather-00016-wvx
image digest: sha256:37dd0a6285618c9ce0467ce6a0f5e85eae24ac29a587b71df9776e52824dee62
runtime: gather-runtime-v2 / gather-runtime-database-url-v2:2
migrator: gather-migrator-v2 / gather-migrator-database-url-v2:1
workflow history hash: ดู workflow-history-v2.json และตรวจ canonical hash ซ้ำได้

สิ่งที่เสร็จแล้ว — ใช้ต่อ ไม่ทดสอบซ้ำ
- Code review/staging/main CI, build/push, migration004 และ candidate startup/readiness ผ่านแล้ว
- Normal journey / selected F-06 ผ่านจริงบน image นี้: publish/capacity → จอง/own/reload → owner roster/report → SQL persistence และ access restrictions
- DB fence วันที่29พ.ย. คงต้นฉบับทั้งไฟล์/เวลา/hash. ภาพรุ่นใหม่ไม่ใช่เหตุให้ reset/revoke/terminate หรือทำ fence ซ้ำ
- เตรียม clean checkout สำหรับ gate ที่ main89d0d06 แยกจากไฟล์หลักฐานแล้ว ไม่เปลี่ยน source ไม่สร้าง PR

A. คำอนุมัติที่ต้องขอถัดไป: traffic-only promotion โดยคง false
ผู้ใช้อนุมัติให้ gather-00016-wvx รับ traffic100% แทน gather-00015-84s และถอด tag candidate107 เท่านั้น.
ก่อน PATCH อ่าน UID/etag/template/digest/identities/DB-secret versions/flag และ traffic ปัจจุบันเทียบกับชุดที่ตรวจแล้ว. ส่ง conditional PATCH เฉพาะ traffic และติดตาม operation เดิมจน terminal; ห้าม retry PATCH แบบไม่ทราบผล.
หลัง PATCH ตรวจ traffic100% ไม่มี tag, template/false flag เดิม และ GET readiness. ไม่ build/migrate/seed, ไม่เปิด Deploy demo, ไม่แก้ GitHub variables/WIF/SHA allowlist.
ขอบเขตนี้ยังไม่รวม maintenance หรือ activation. proposed-promotion.NOT-EXECUTED.json เป็นรายการเปลี่ยนแปลงที่เสนอ ไม่ใช่คำสั่งที่รันแล้ว.

B. Historical supporting review — ทำจากหลักฐานเดิมเพียงครั้งเดียว
ผู้ตรวจอิสระที่กำหนดไว้คือ PhraewaS ตรวจ workflow artifact/target/hashes และ mapping ของ historical fence รวม controlled migration owner SET path จากต้นฉบับ. No self-approval.
ยังไม่สร้าง normalized fence ที่ตั้ง checks ทุกตัวเป็น true หรือ privilegedPathReviewed=true แทนคำตัดสิน reviewer.
ใช้ retained v4 packet เฉพาะขอบเขต/เวลาที่ระบุ: IAM/scheduler/continuity ไม่กลายเป็น current PASS เพราะถูกแนบซ้ำ. ไม่รัน audit IAM ทั้งชุดซ้ำ; ปิดเฉพาะ mapping/control decisions ที่เหลือหรือหลักฐาน drift ที่เจาะจง.
scope ที่ต้องตกลงสำหรับ window: operatorควบคุม GitHub/Cloud Shell/SQL Studio/local terminal; ผู้ถือ admin/migration/impersonation งด deploy/DB writes/jobs/IAM/credentials/secret changes และคง Scheduler disabled. หลักฐานที่มองไม่เห็นต้องมีคำยืนยันหรือวิธีควบคุมที่ reviewer ยอมรับ ไม่ใช้การคาดเดาว่าไม่มีงานค้าง.
SESSION_SECRET ยังคง latest ตามรุ่นที่ทดสอบ: ห้ามเปลี่ยน version/alias ใน window. ไม่เพิ่มการ pin/deploy โดยปริยาย.
Backup: เลือก reference ที่ยังใช้ได้จริงและทบทวน recoverability/recovery scope กับ migration004/ข้อมูลหลัง backup. ไม่อ้างว่าทดสอบ restore/PITR แล้ว. ระบุผู้รับผิดชอบ recovery และการเก็บ/reconcile ข้อมูลหลัง backup; ถ้าต้องสร้าง backup ใหม่ขออนุมัติพร้อม window ไม่ทำตอนเตรียมนี้.
ข้อมูลเตรียมล่าสุดแบบอ่านอย่างเดียว: backup1796180400000 ของ gather-pg เป็น SUCCESSFUL จบ2ธ.ค.2026 เวลา10:36:15น.ไทย; retention7backups. Snapshotนี้อยู่ก่อน migration004/การจองของ candidate จึงต้องวางแผน reapply004 และ reconcile ข้อมูลหลัง backup หากกู้คืน ไม่อ้างว่า snapshotนี้มีข้อมูล candidate ครบ. เก็บต้นทางใน backup-preparation-readback.json.

C. Current gate ใน window เดียว เมื่อ reviewer พร้อม
หลัง A/B พร้อม ขอผู้ใช้อนุมัติ window maintenance แบบ internal-ingress พร้อม recovery/downtime scope และการตัดสิน check-only ตาม exact target/hashes; ไม่กำหนดเวลาอนุมัติล่วงหน้าเอง.
เก็บเฉพาะสิ่งที่ต้องเป็นปัจจุบัน: corrected full config export/hash, inventory/continuity ช่วงต่อจาก cutoff เดิม, SQL role/profile/isolation, old sessions count, persisted registration IDs และ backup applicability. ไม่มี reset/revoke/terminate.
PhraewaS ตรวจ actual normalized bodies / canonical hashes ของ history/current/config และส่ง trusted pins นอก evidence/checkout. จึงเก็บ readback และรัน coordinator แบบ check-only: proof<=900s, readback<=300s, live observation<=60s ภายใน window เดียวกัน.
ผู้ใช้อนุมัติ decision-only แยกให้ชัด. CP_CHECK_ONLY=true และ CP_EXECUTE_APPROVED_ACTIVATION=false; check-only ไม่ถือ locks และไม่ PATCH.
ไม่รัน check-only ตอนนี้: เว็บหลักยังเป็นรุ่นเดิมและมี tag, ไม่มี approved window/currentProof/review/pins. metadata diagnostic มี TRAFFIC_NOT_EXCLUSIVE เป็น guard ที่คาดหมาย ไม่ใช่บั๊กและไม่ต้องเปิด PR แก้.

D. Activation และจบ acceptance — อนุมัติแยก
เมื่อ check-only ผ่าน เสนอ exact target/current/history/config hashes, operator, accepted execution SHA และ window เดียวกันให้ผู้ใช้อนุมัติ execution. ยังไม่สร้าง APPROVED_EXECUTION record ในชุดเตรียมนี้.
รัน flag-only update ตาม coordinator ภายใต้ maintenance และ six-table SHARE barrier ตาม contract. คง image/identities/secrets เดิม; ไม่มี build/migration/password/session changes.
ก่อนส่งผิดเงื่อนไขให้หยุดโดยไม่ PATCH; หลังอาจส่งแล้วต้อง settle exact operation ตาม recovery runbook ไม่ retry/คืนpublic ingress/ปล่อย barrier โดยอัตโนมัติเมื่อผลไม่แน่นอน. การคืน public ingress ต้องอยู่ในขอบเขตที่อนุมัติ.
หลังเปิดสำเร็จตรวจเฉพาะ cancel/reactivate และ acceptance ที่ยังค้าง แล้วสรุป #8/#9 และ Deliverable2 PDF. ไม่ตรวจ publish/book/check-in เดิมซ้ำหากไม่มี drift.

ไฟล์นี้ไม่ใช่ current-proof approval, check-only result หรือ activation approval. หลักฐาน workflow ที่ complete เป็น historical same-candidate evidence ใช้ต่อได้ แต่ไม่ใช้แทน fresh current checks ที่ contract กำหนด.

