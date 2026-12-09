# เริ่มจากหน้านี้ — แพ็กพร้อมเตรียม UAT 6 ชุด

วันที่จัดเตรียม: 9 ธันวาคม 2026

**ให้ทีมใช้ commit `f9f824f8af4247cb4dd2fe4d38c9b199b905779e` เท่านั้นสำหรับรอบที่เสนอนี้** ไม่ต้อง merge เข้า main และไม่ต้อง deploy เพื่อเปิด local รุ่นนี้ [source ที่ตรึงไว้](https://github.com/PhraewaS/event-system/tree/f9f824f8af4247cb4dd2fe4d38c9b199b905779e)

## operator ทำก่อนนัด
1. อ่าน RUNBOOK.md และตกลงผู้ทดสอบ/เวลา/เครื่องที่จะรัน ยังไม่มีผู้ทดสอบตอบรับจากแพ็กนี้
2. Clone ใหม่ → checkout SHA เต็ม → แตกแพ็กนี้ไว้ `artifacts/uat-kit/` ใน clone
3. เปิด PowerShell7 ที่ repository root แล้วรัน:

```powershell
pwsh -NoProfile -File artifacts/uat-kit/setup-local.ps1
npm run smoke -- http://127.0.0.1:3186
$env:UAT_LOCAL_ACK='isolated-synthetic-only'
node artifacts/uat-kit/prepare-fixtures.mjs main
```

ต้องมี Node24/Git/PostgreSQL17 ตาม RUNBOOK และ ports3186/55476 ว่าง Setup สร้างเฉพาะ cluster/DB/config ใหม่ของ clone นี้ ไม่ใช้ฐานเดิมหรือระบบจริง

เมื่อใกล้เริ่ม session จึงรัน:

```powershell
node artifacts/uat-kit/prepare-fixtures.mjs boundaries
node artifacts/uat-kit/prepare-fixtures.mjs attendance
node artifacts/uat-kit/prepare-fixtures.mjs inspect
```

แต่ละโหมดเตรียมเพียงครั้งเดียว ไม่ใช้ seed เป็น reset ไม่ลบ manifest แล้วรันซ้ำโดยไม่ตรวจ quota/state ใช้ fixture IDs/วัน/เวลาจาก `.local/uat-handoff/*fixtures.json` ของเครื่องนั้น ไม่ใช้ IDs จาก dry-run ใน PREPARATION-RESULT.json

## ส่งอะไรให้ผู้ทดสอบเมื่อยืนยันนัดแล้ว
- ZIPนี้ + repository/commitเต็ม + วันเวลาที่ตกลง + ชื่อoperator/ผู้ทดสอบ
- บัญชี O1/O2/P1/P2ตาม RUNBOOK; operatorดูค่าDEMO_PASSWORDในlocal.envแล้วส่งส่วนตัว ไม่ส่งไฟล์.envทั้งชุดและไม่ใส่รหัสในIssue
- URL `http://127.0.0.1:3186` ใช้ได้เฉพาะเครื่องที่รันแอป ถ้าเพื่อนอยู่คนละเครื่องต้องติดตั้งlocalเอง ไม่ใช้URLนี้เป็นเว็บremote และไม่เปิดtunnel/publicportจากแพ็กนี้
- RESULT-TEMPLATE.md และ API-NOTES.md เป็นแบบบันทึก/คำแนะนำให้ผู้ทดสอบทำเอง ไม่มีผลPASSล่วงหน้า

## ลำดับที่ช่วยลดเวลารอ
หลังเตรียมboundaries/attendance: ตรวจfuture check-in denialของR4ก่อน → ทำR1/R2/R3/R5ที่ไม่ต้องรอ → เมื่อพ้นdeadlineจริงอีกประมาณ10นาที ตรวจcancel/capacity cutoff → เมื่อถึงevent startจริงอีกประมาณ20นาที ตรวจcheck-in/report/repeat → เก็บR6สองviewport/keyboardระหว่างjourneysตามจริง

R2/R3 fixture สำหรับcutoffแยกจากfixtureอนาคต อย่าcancelตัวที่ต้องใช้ตรวจCANCELLATION_CLOSEDก่อนdeadline และอย่าให้raceใช้eventที่มีคนจองไปแล้ว

R1 ใช้วันไทยเดียวกัน+10วันและnextday+11วัน; R2lifecycle+13วัน/duplicate+14วัน; R3race+15วัน/capacity+16วัน; R4กับcutoffใช้วันใกล้session จึงไม่ปนquotaวันอื่น รายการR3capacityเริ่มACTIVE2/cap4;R4เริ่มACTIVE1+CANCELLED1 และผู้ทดสอบเป็นผู้check-inจริงหลังstart

## จบแล้ว
บันทึกactual SHA/tester/time/expected/actual/response/IDs/evidence/defects ตามแบบฟอร์ม ส่งผลเข้าการตรวจรับของ#116โดยไม่ปิดเอง จากนั้นoperator:

```powershell
pwsh -NoProfile -File artifacts/uat-kit/stop-local.ps1
```

เก็บข้อมูลไว้ อย่าdelete/seed/resetsharedDB ภาพ/HARต้องปกปิดpassword/token/cookie

## สิ่งที่ตรวจแล้วและยังไม่ตรวจ
ผู้จัดเตรียมลองfresh setup/migrate/seed/build/smoke/HTTPfixturecreation/read-onlyfixturecountsจริงบนWindows/PG17.11/Node24.19.0;ตรวจsourceinputs113ไฟล์/11fixtureevents/guards4กรณี/PowerShellparse แล้วหยุดownruntimeโดยเก็บdataไว้ ผลรายละเอียดอยู่PREPARATION-RESULT.json

**ไม่ได้รอเวลาจริงเพื่อรับรองafter-cutoff/started-attendance outcomes และไม่ได้ทำindependent UATแทนทีม** งานเหล่านั้นยังNOT_VERIFIEDจนผู้ทดสอบทำจริง PDFไม่ได้บังคับ6ชุดหรือ21เคสใหม่;นี่คือแผนตามimpactที่ยังต้องให้ทีมยืนยัน ข้อจำกัดDockerเดิมยังคงอยู่ ไม่มีmerge/deploy/activationและ#9/#116ยังเปิด
