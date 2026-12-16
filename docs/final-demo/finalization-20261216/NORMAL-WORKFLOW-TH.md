# ตรวจ PR128 ตามขั้นตอนปกติ

ชุดนี้เตรียมให้ guluJa ทดลองเองและรีวิว ไม่ใช่ผล PASS/Approve ที่ทำแทนเพื่อน

## 1. ทดลอง UI สองกรณี (ประมาณ10–15นาที)

1. แตก ZIP ทั้งหมดลงโฟลเดอร์ปกติ ต้องมี Node24.x และ Chrome/Edge
2. เปิด START-WINDOWS.cmd แล้วเปิด http://127.0.0.1:4187/__review ตาม READ-FIRST-TH.md
3. ทำกรณี1 private401ระหว่างเปลี่ยนหน้า แล้วปล่อยresponseเก่า: Loadingต้องหาย/ยังsigned out ถ่ายภาพ2ภาพ
4. ทำกรณี2 Sign outในแท็บBแล้วดูแท็บAโดยไม่refresh:ข้อมูลส่วนตัวหาย/ไม่แสดงsession-expiredผิด ถ่ายภาพ1ภาพ
5. กรอกชื่อ/เวลา/browser/expected-actualของตนเอง บันทึกJSON ส่งพร้อมภาพ3ภาพใน Conversation ของPR128 ถ้าทำไม่ได้ให้เลือกBLOCKED/NOT_RUN

Clientถูกbuildใหม่จาก exact Ff52be2d;mock APIอยู่ในเครื่อง ไม่ต้องGit/npm install/Docker/DB/รหัสผ่านจริง ไม่ต้องทำproductionหรือexternalUATทั้งระบบใหม่ ผลที่ได้เป็นhuman UI observationเฉพาะสองกรณีเท่านั้น

## 2. ตรวจรายงานและคลิปเดิม

- เปิด report/R8-normal-review-20261216.pdf 212หน้า สถานะล่าสุดและmissingevidenceอยู่ในPDFเดียวแล้ว หน้า17/195/211/212; CURRENT-ADDENDUMเป็นสรุปเสริม
- PDFนี้เป็นreviewcopyวันที่16ธ.ค. หน้า211เก็บclosurehistory15ธ.ค. หน้า212ระบุOpen/requiredgatesปัจจุบัน ไม่อ้างว่าworkflowเสร็จหรือเป็นpostmergefinalsubmission
- ตรวจPartB/DoD/knownlimits/PartE/หน้า195/211 ไม่ใช้ code approval ของPR129แทนการรับรองเนื้อหารายงาน
- เปิด https://youtu.be/o4NO_Ko2YMI ตรวจว่าเข้าดูได้จริง ระบุว่าภาพการนำเสนอร่วมและrejected/failure caseอยู่ช่วงใด หากเห็นเพียงคำอธิบายหรือvideoconferenceสองช่องให้บันทึกตามจริง ไม่ติ๊กผ่านจากจำนวนคนอย่างเดียว
- คลิปเป็น H3248728ก่อนสองfixes ปัจจุบันappFf52be2d ไม่มีคลิปFใหม่ การรับreviewเอกสารไม่เปลี่ยนข้อกำหนดคลิปfinal-versionของผู้สอนและไม่รับประกันคะแนนE
- กรอก/คัดข้อความใน REVIEW-RESPONSE-TEMPLATE-TH.md เฉพาะที่ได้ตรวจจริง รายงานข้อบกพร่องถ้าพบ

## 3. Review และ merge PR128

1. ลงชื่อ GitHub ด้วยบัญชีguluJa เปิด https://github.com/PhraewaS/event-system/pull/128/files
2. ตรวจว่าheadตรงกับที่แสดงในPRล่าสุด/CI ผ่าน อย่าApproveจากลิงก์headเก่า
3. เลือก Review changes → Approve → Submit review เฉพาะเมื่อรับขอบเขตที่ตรวจได้ ถ้าพบปัญหาเลือกRequest changes
4. เมื่อPRพร้อมreview, required approval/checksผ่าน และไม่มีfindingค้าง ให้guluJaใช้ปุ่มMerge pull requestตามกฎปกติเข้า sprint3-staging ไม่ใช้admin override ไม่เปลี่ยนprotection
5. ส่งลิงก์review/ผลUI/mergeกลับ ไม่กดClose PRแทนMerge

## 4. หลัง PR128 merge ยังมีขั้นตอนจริง

ผู้จัดทำตรวจactualstagingCI/merged SHA แล้วเตรียมPR9 docs/evidence promotionเข้าmainจากผลstagingจริง ตรวจว่าไม่ย้อนappFเป็นรุ่นเก่า และแยกimmutableproductFจากdocscommit เพื่อนตรวจ/ApprovePRpromotionตามกฎปกติอีกครั้ง จากนั้นตรวจmainCIและเติมผลจริงในPDF

PR128เป็นdocs branchจากstagingเก่าCIของbranchนี้ไม่ใช่การรันfinalFใหม่ ตัวทดสอบUIในZIPถูกbuildจากFแยกต่างหาก FinalFเดิมมีmainCI49345398367 PASS130/395/50

ปิดIssue127/118เป็นCompletedได้เมื่อมีหลักฐานตรงเงื่อนไขจริง หากvideo/report acceptanceหรือข้อใดยังไม่ผ่านให้คงOPENและระบุสิ่งที่ขาด การยอมรับข้อจำกัดของทีมไม่ใช่การยกเว้นเกณฑ์อาจารย์ ไม่สร้างผลส่งLEB2ถ้ายังไม่มีreceipt
