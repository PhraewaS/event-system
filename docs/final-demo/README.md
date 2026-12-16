# Current status after actual PR128 staging merge

PR128 APPROVED oncf1e7d0 and MERGED by guluJa into4bd6b63;actualstagingCI49803403035SUCCESS. [Current mainpromotion packet](main-promotion-20261216/README.md), [new213-pagePDF](main-promotion-20261216/R8_STAGING_MERGED_PROMOTION_REVIEW.pdf), [remaining evidence](main-promotion-20261216/remaining-evidence.json). Mainpromotion is still reviewpending and issues118/127 remainOPEN. This does not create human attestation or new production/UAT/video acceptance.

<details><summary>Earlier preparation/current-status snapshots before PR128merge — retained with their original dates</summary>

# Final demo / current normal-workflow review

**16December2026: OPEN / AWAITING REAL PEER ACCEPTANCE.** PR128 and #118/#127 were reopened to complete the normal process, correcting the administrative closure. [Current packet](finalization-20261216/README.md), [Thai steps](finalization-20261216/NORMAL-WORKFLOW-TH.md), [peer ZIP](finalization-20261216/Gather_PR128_Peer_Review_F.zip), [updated actual clip index](demo-index.json).

PR129 is already APPROVED/MERGED and final productF has recorded mainCI/build/deploy evidence. PR128 is the separate pending docs/UI/report review and staging integration; it is not approved by the PR129 review. The existing clipH/old report/unchanged accepted evidence retain their versions. No human sign-off/production result/merge is fabricated from the machine setup checks.

Actual H video URL/duration/index are now recorded with their limits; this is no longer a claim that no recording exists. Human UI results/report sign-offs, fresh footage/access observations and normal PR128→staging→reviewed docs promotion are still pending. Use the current packet before the dated notes below.

<details><summary>Historical preparation notes through13December — preserve original acceptance scope and capture-time statuses</summary>

# PR8 preparation packet / Final handoff

**Latest Cloud round:** [actual one-rollout PRE/POST](persistence-20261213/README.md): newReadyrevision/100%traffic; config/IAM/DBledger/16records/firstactor-time/counts preserved;23PRE+23POSTchecks/saved sessions PASS. **OPERATOR_PASS_REVIEW_PENDING**, not independent/wholeFinalacceptance. Earlier stops remain history. Draft/#118/#127OPEN/no merge.


Issue [#127](https://github.com/PhraewaS/event-system/issues/127), parent [#118](https://github.com/PhraewaS/event-system/issues/118). Branch codex/final-demo-index starts from accepted staging ca6d988. **Draft: actual video and final operational evidence are still missing.**

- [บทและ shot list ภาษาไทย](demo-script.md): proposed 3:50-minute joint demo; ยังไม่ใช่วิดีโอจริง
- [Video index](demo-index.json): actual URL/duration/timestamps คงเป็น null/empty จนมีผลจริง
- [ตาราง contribution และคำชี้แจง AI-use สำหรับ Part B](contribution-review.md): ใช้เฉพาะส่วน “B3. การมีส่วนร่วมของสมาชิกและการใช้เครื่องมือ AI” ใน PDF; ประวัติ PR เป็นหลักฐานประกอบใน repository [Source inventory](contribution-evidence.json)
- [FD-02 actual authenticated readback and account locator](fd02-authenticated-readback.md): Organizer/Participant reported UI reads accepted in review6319004004; persistence/Compose/final acceptance still pending
- [FD-02 read-only SQL baseline packet](fd02-baseline-readonly.md): actual execution is recorded in the combined batch; missing CANCELLED fixture and operation remain explicit
- [FD-02 database access follow-up](fd02-access-check.json): dated earlier login/metadata-only receipt; later authorized credential use and SQL result are in the combined batch
- [FD-02 runtime identity/configuration follow-up](fd02-runtime-readback.md): service/revision UIDs and fresh serving Secret references read without payload access; dated partial config; later DB result is in the combined batch, persistence/Compose still pending
- [Remaining seven groups and config extension](remaining-seven-groups.md): actual probe/network/security/scaling observations; earlier config extension and seven-group map; see combined batch for later authenticated DB progress
- [Authorized execution results and Cloud request](execution-20261213/README.md): Config/fixture/DB/Full Compose actual results; exact request/diff/regional dry-run200, no Cloud apply
- [Combined groups 1-4 batch](groups-1-4-batch.md): actual read-only DB/actor baseline and more config metadata; CANCELLED fixture/operations/Compose remain blocked, one combined review held until consolidated
- [FD-02 pre/post receipt template](fd02-round-template.json): operation และผลยังเป็น null
- [Final defect disposition draft](final-defect-disposition.md): แยก historical fix/re-test และ known limits จาก final acceptance
- [Offline report preview and reproducible patch](report-preview/README.md): ตรวจร่างแยกแล้ว โดย approved PDF เดิมยังไม่เปลี่ยนและ human/video/operation gates ยัง pending
- [Remaining-work/current-status overlay](final-handoff-register.md): งานเดิมที่รับแล้ว งานที่ต้องทำ และ dated board receipt

[guluJa reviewed exact head fb51b48](https://github.com/PhraewaS/event-system/pull/128#pullrequestreview-6313922968) with no blocking finding in the preparation scope (COMMENTED). The review applies to its recorded head; current contribution text summarizes responsibilities, engineering changes and verification with source references.

[guluJa has confirmed their own contribution/AI use and named limitation decisions](https://github.com/PhraewaS/event-system/pull/128#issuecomment-7668655938); see [confirmation receipt](human-confirmation.json). PhraewaS has also personally confirmed own B3 contribution/AI-use directly in chat on13December2026. Both personal B3 confirmations are recorded; actual joint video, operational results and human final report sign-off remain pending. Final PDF assembly and later reviewed docs promotion remain separate gates. No product files, accepted PDF snapshot, tag, deploy workflow, DB, runtime config or credentials are changed by this packet. No fabricated PASS, video or human sign-off. Keep PR #128 Draft and #118/#127 open until real acceptance.

## การนำข้อความไปใช้ใน PDF

PR #128 เป็นชุดเตรียมงาน จึงยังไม่เปลี่ยน approved PDF snapshot โดยอัตโนมัติ ในการจัด Final PDF revision ให้ใช้ตาราง contribution สองแถวและย่อหน้า AI-use จากส่วนที่กำหนดแทน B3 เดิมเพียงจุดเดียว พร้อมปรับหน้าอ้างอิงตามผล render จริง ไม่เพิ่มประวัติ PR ทั้งชุด บทสนทนา แบบตอบ หรือคำอธิบายเครื่องมือหลายย่อหน้าในส่วนนี้ ผลปฏิบัติการและวิดีโอให้บันทึกผลจริงในส่วนที่เกี่ยวข้องก่อนส่ง ไม่ลบข้อจำกัดของหลักฐานเพื่อเปลี่ยนสถานะงานให้ดูผ่าน

Historical [review6319135795](https://github.com/PhraewaS/event-system/pull/128#pullrequestreview-6319135795) accepts the unchanged5041b42 PDF-preview delta within scope. Its one SQL actor-flag NULL finding is corrected with COALESCE(...,FALSE); [seven-case offline expression check](check_fd02_actor_scope.py) passes and [review6319221499](https://github.com/PhraewaS/event-system/pull/128#pullrequestreview-6319221499) accepted that correction/access/metadata scope. [Review6319307751](https://github.com/PhraewaS/event-system/pull/128#pullrequestreview-6319307751) accepted the later partial runtime receipt. The new combined batch records an actual read-only execution with a missing CANCELLED fixture; Secret metadata is not a connection/persistence/Final PASS. No repeat B3/readback/unchanged-preview review is needed.


</details>


</details>
