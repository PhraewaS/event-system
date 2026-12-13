# PR8 preparation packet / Final handoff

Issue [#127](https://github.com/PhraewaS/event-system/issues/127), parent [#118](https://github.com/PhraewaS/event-system/issues/118). Branch codex/final-demo-index starts from accepted staging ca6d988. **Draft: actual video and final operational evidence are still missing.**

- [บทและ shot list ภาษาไทย](demo-script.md): proposed 3:50-minute joint demo; ยังไม่ใช่วิดีโอจริง
- [Video index](demo-index.json): actual URL/duration/timestamps คงเป็น null/empty จนมีผลจริง
- [ตาราง contribution และคำชี้แจง AI-use สำหรับ Part B](contribution-review.md): ใช้เฉพาะส่วน “B3. การมีส่วนร่วมของสมาชิกและการใช้เครื่องมือ AI” ใน PDF; ประวัติ PR เป็นหลักฐานประกอบใน repository [Source inventory](contribution-evidence.json)
- [FD-02 actual authenticated readback and account locator](fd02-authenticated-readback.md): Organizer/Participant reported UI reads accepted in review6319004004; persistence/Compose/final acceptance still pending
- [FD-02 read-only SQL baseline packet](fd02-baseline-readonly.md): source-prepared only, not executed; Cloud SQL access blocker recorded
- [FD-02 database access follow-up](fd02-access-check.json): Studio login reached; authorized metadata lists Secret versions1/2 Enabled, with no payload access or verified DB session/SQL execution
- [FD-02 runtime identity/configuration follow-up](fd02-runtime-readback.md): service/revision UIDs and fresh serving Secret references read without payload access; partial config only, DB/persistence/Compose still pending
- [Remaining seven groups and config extension](remaining-seven-groups.md): actual probe/network/security/scaling observations; DB still requires existing authenticated session, operations/video/Final prerequisites explicit
- [FD-02 pre/post receipt template](fd02-round-template.json): operation และผลยังเป็น null
- [Final defect disposition draft](final-defect-disposition.md): แยก historical fix/re-test และ known limits จาก final acceptance
- [Offline report preview and reproducible patch](report-preview/README.md): ตรวจร่างแยกแล้ว โดย approved PDF เดิมยังไม่เปลี่ยนและ human/video/operation gates ยัง pending
- [Remaining-work/current-status overlay](final-handoff-register.md): งานเดิมที่รับแล้ว งานที่ต้องทำ และ dated board receipt

[guluJa reviewed exact head fb51b48](https://github.com/PhraewaS/event-system/pull/128#pullrequestreview-6313922968) with no blocking finding in the preparation scope (COMMENTED). The review applies to its recorded head; current contribution text summarizes responsibilities, engineering changes and verification with source references.

[guluJa has confirmed their own contribution/AI use and named limitation decisions](https://github.com/PhraewaS/event-system/pull/128#issuecomment-7668655938); see [confirmation receipt](human-confirmation.json). PhraewaS has also personally confirmed own B3 contribution/AI-use directly in chat on13December2026. Both personal B3 confirmations are recorded; actual joint video, operational results and human final report sign-off remain pending. Final PDF assembly and later reviewed docs promotion remain separate gates. No product files, accepted PDF snapshot, tag, deploy workflow, DB, runtime config or credentials are changed by this packet. No fabricated PASS, video or human sign-off. Keep PR #128 Draft and #118/#127 open until real acceptance.

## การนำข้อความไปใช้ใน PDF

PR #128 เป็นชุดเตรียมงาน จึงยังไม่เปลี่ยน approved PDF snapshot โดยอัตโนมัติ ในการจัด Final PDF revision ให้ใช้ตาราง contribution สองแถวและย่อหน้า AI-use จากส่วนที่กำหนดแทน B3 เดิมเพียงจุดเดียว พร้อมปรับหน้าอ้างอิงตามผล render จริง ไม่เพิ่มประวัติ PR ทั้งชุด บทสนทนา แบบตอบ หรือคำอธิบายเครื่องมือหลายย่อหน้าในส่วนนี้ ผลปฏิบัติการและวิดีโอให้บันทึกผลจริงในส่วนที่เกี่ยวข้องก่อนส่ง ไม่ลบข้อจำกัดของหลักฐานเพื่อเปลี่ยนสถานะงานให้ดูผ่าน

Latest [review6319135795](https://github.com/PhraewaS/event-system/pull/128#pullrequestreview-6319135795) accepts the unchanged5041b42 PDF-preview delta within scope. Its one SQL actor-flag NULL finding is corrected with COALESCE(...,FALSE); [seven-case offline expression check](check_fd02_actor_scope.py) passes and independent recheck remains pending. Baseline SQL is still unexecuted; Secret metadata is not a connection/persistence/Final PASS. No repeat B3/readback/unchanged-preview review is needed.
