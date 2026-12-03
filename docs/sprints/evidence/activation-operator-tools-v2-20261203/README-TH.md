# Operator restoration guards — corrected source v2

แก้เฉพาะ2ข้อในPhraewaS review#7383746707 ก่อนใช้เครื่องมือ ไม่มีการเปลี่ยนacceptedcore/contract/STS/applicationหรือทำfence/UATซ้ำ ยังไม่เริ่มmaintenance/activation

## R1 — atomic per-window synchronization
- coordination.StageClaims ใช้O_CREAT|O_EXCL; collect/execute/restore/watchdogเข้าผ่านclaimเดียวกันตลอดstage ไม่ตรวจไฟล์แล้วค่อยPATCHโดยไม่มีclaim
- executeถือclaimตั้งแต่ก่อนpre-sendจนยืนยันผล; actualPATCHcallbackตรวจclaimซ้ำ Unknown/crashไม่stealclaimตามเวลา/PID และไม่คืนpublic
- pre-send failureที่stackจบแล้วบันทึกSTOPPED_BEFORE_SENDและstageClaimIdตรงattemptเท่านั้น จึงcleanupได้ ไม่เหมารวมactive/unknownเป็นfailureที่ปลอดภัย
- directrestoreและwatchdogเรียกrestorefrontdoorเดียวกัน; regressionใช้fake transportยืนยันzero publicPATCHระหว่างactive execution

## R2 — phase/attempt-bound journals
- entryและrestorationมีคนละjournal ผูกphase/attemptId/windowKey/serviceUID/targetIngress
- receiptผูกกับattemptนั้นและoperationของentryห้ามใช้เป็นrestoration operation
- MAY_SENDที่ไม่มีreceiptของphase/attemptนั้นหยุด ไม่อ่านoldfalseมาอนุมานว่าส่งไม่สำเร็จ ไม่PATCHซ้ำ
- settle_ingressรับphase/attemptชัดเจน ไม่เขียนrestoration receiptตอนsettleentry; legacy pendingfilesไม่ถูกใช้แทนjournalใหม่
- fake lost-response regressionยืนยันส่งrestorationครั้งแรกเพียง1ครั้ง และการเรียกครั้งถัดไปไม่ส่งซ้ำ

## Verification
ผลactual34tests=17restorationpolicy+7atomic/journalpolicy+5pending/capability+5fake-transportregressions ผ่าน0failed/0skipped บนoperatorWindowsworkspace ไม่มีCloud/SQL/realPATCHหรือactualapprovalจากtests

รันpython verify-package.pyเพื่อตรวจmanifest/ASTและรัน24portablepuretests(17+7) อีก10operator-contexttestsมีsource/actualoutputแนบ ไม่อ้างว่าZIPเป็นstandaloneGCPinstaller

sourceที่ตรวจหลัก: activation-tools/coordination.py,operations.py,execute.py,round.py,watchdog.py และactivation-collect.py ผลและtestnamesอยู่OFFLINE-TEST-OUTPUT.txt/OFFLINE-TEST-RESULT.json. accepted-core4ไฟล์คงcleanmain89d0d06 ไม่ใช้การคงcoreแทนการreviewwrapper

formerbuild_collection_tools.pyเปลี่ยนเป็นsyntax-verification-only ไม่สร้างwrapperเก่าหรือapprovalขึ้นใหม่ ตัวดำเนินการliveทั้งหมดเป็นstaticfilesที่เตรียมก่อนwindow

ขอreviewเฉพาะR1/R2 sourceใหม่ก่อนใช้ จากนั้นจะเก็บcurrentProofสดครั้งเดียวและขอactualhashreview/ผู้ใช้executionapprovalแยกในwindow22:40–23:55เดิม ไม่อนุมัติexecutionจากsource reviewนี้
