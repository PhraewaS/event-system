# Operator tool source review before the activation window

ตอบคำขอ PhraewaS ใน Issue#8#7383438550: ชุดนี้มี source ของ operator wrappers, static collection scripts, restore policy, tests และ actual offline output22กรณี เป็นการตรวจขอบเขตเครื่องมือ ไม่ใช่ currentProof/activation approval

## ขอบเขตที่ต้องตรวจ
- `activation-tools/round.py`: แยก collect/review/execute/restore ไม่มีการอนุมัติexecutionโดยอัตโนมัติ
- `activation-tools/execute.py`: ตรวจactualindependentreview/actualprivateuserapproval/target-hash-window ก่อนเรียกconfiguration_from_environment/evaluate_live_release(execute=True) จากcoreที่รับรองแล้ว;localenvdictไม่แก้GitHubvariables
- `activation-tools/operations.py`: credential-routing whitelist, markerก่อนpossiblePATCH, exact-operationjournal, state-awarepairedingressrestoration
- `activation-tools/restore_policy.py`: unknown sendไม่มีverifiedresultห้ามเปิดpublic แม้ยังเห็นflagfalse;หลังsuccessอนุญาตเฉพาะsingleflag/newrevision/LATEST100และค่าอื่นคงเดิม
- `activation-tools/watchdog.py`: ไม่แข่งคืนpublicระหว่างexecutionattempt/unknown outcome
- staticactivation-collect/current-channels/current-delta/assemble/retain-review scripts: ต้องได้รับwindow/readinessจริงก่อนเก็บชุดสด ใช้historyเดิมและdeltaหลังcutoff ไม่ทำfence/UATซ้ำ ไม่กรอกapprovalล่วงหน้า

## ทดสอบที่แนบ
`activation-tools/OFFLINE-TEST-OUTPUT.txt` และ `OFFLINE-TEST-RESULT.json`: actual22tests passed/0failed/0skipped บนoperatorWindowsworkspace เป็น17syntheticrestorationguardsและ5pending-approval/command-capability tests ส่วน5testsใช้mockเฉพาะpendingauthorizationเพื่อให้การรันทดสอบไม่อาจใช้liveauthorizationdispatchCloudstageจริง ไม่มีCloud/SQL callsหรือactualactivation

รัน `python verify-package.py` ได้เพื่อตรวจทุกfilehash/AST และรัน17purepolicytestsแบบportable ส่วน5operator-contexttestsอ้างworking-tree/dependencylayoutตามเครื่องoperator ผลจริงแนบไว้แล้ว ไม่อ้างว่าZIPเป็นstandaloneGCPinstallerหรือขอให้reviewerล็อกอินDB/Cloudเพื่อลองใช้งาน

## Accepted core and limits
ไฟล์ `accepted-core/` ตรงกับ clean main89d0d065dddfe015c74c001c76da47981ceb4bf1 ไม่มีการแก้core/contract/STS/applicationหรือPRใหม่ `operator-dependencies/` เป็นsourceของcredential-routing/earlierreaderที่ใช้ก่อนหน้านี้ ไม่มีtoken/password/secretpayloadในชุดนี้

Actualnewwindow/userapproval/readinessยังอยู่ในoperatorcontextนอกpacket ไม่ใส่futurecurrentProof/review/APPROVED_EXECUTIONลงชุดsourceนี้ การreviewsourceไม่อนุมัติactivation ต้องactualfreshcurrentreviewและbounduserexecutionapprovalตามแผนอีกครั้ง

ขอรับรองหรือระบุข้อแก้เฉพาะขอบเขตเครื่องมือก่อนเริ่มใช้ จากนั้นจึงเก็บcurrentProofสดครั้งเดียวและส่งactualhashesในwindowเดิม22:40–23:55 ไม่เริ่มmaintenanceขณะรอคำตอบscopeนี้
