# Gather — แพ็กเตรียม independent UAT 6 ชุด

จัดเตรียม 9 ธันวาคม 2026 · Issue #116 · ยังไม่ใช่ผล independent UAT/การนัดที่ยืนยัน

## รุ่นที่ให้ใช้

**Actual tested commit ที่เสนอให้ทีมใช้: `f9f824f8af4247cb4dd2fe4d38c9b199b905779e`**

เป็น actual merge ของ PR117 เข้า sprint3-staging มี [CI47361135581](https://github.com/PhraewaS/event-system/actions/runs/47361135581) ผ่าน Python130/application370/browser46 รวม source/case audit ส่วน runtime inputs113ไฟล์ตรง candidate7a98679เดิม แพ็กนี้เป็นเครื่องมือเตรียมของoperatorอยู่นอกtracked source ไม่เปลี่ยนผลิตภัณฑ์ ไม่สร้างfinal release tag ไม่ใช้เว็บcloudเดิมแทนcommitนี้

ต้องบันทึกSHAเต็มจากเครื่องที่รันจริง ไม่ใช้ชื่อbranchลอยๆ หากเปลี่ยนcommitให้หยุดและทบทวนimpact/bindingก่อน แผน6ชุดเป็นข้อเสนอจากimpact ไม่ใช่จำนวนเคสขั้นต่ำที่อาจารย์กำหนด

## สิ่งที่ส่งให้ทีม

- ZIPนี้:คู่มือ/scripts/checklist/template ไม่มีnode_modules/.env/password/token/cookie/DB
- Repositoryและcommitเต็มตามด้านบน
- ชื่อผู้ทดสอบ/เวลา/เครื่องที่รัน:ตกลงก่อนเริ่ม ยังไม่ยืนยันจากแพ็กนี้
- บัญชีsynthetic O1/O2/P1/P2ตามด้านล่าง รหัสสร้างบนเครื่องที่ติดตั้งและส่งกันส่วนตัวเท่านั้น
- ผลoperator dry-runและhashesในPREPARATION-RESULT.jsonเป็นหลักฐานว่าการเตรียมใช้ได้บนเครื่องผู้จัดเตรียม ไม่ใช่UAT PASSและไม่รับรองเครื่องเพื่อนจนpreflightผ่าน

## สภาพแวดล้อม

Windows +PowerShell7, Git/full history, Node24.x/npm, PostgreSQL17 server/client binaries (default `C:/Program Files/PostgreSQL/17/bin`). app loopback3186 /PG55476ต้องว่าง ห้ามหยุดprocessอื่นเพื่อแย่งport ถ้าต้องเปลี่ยนport/pathต้องปรับทุกscriptและตรวจใหม่ แพ็กนี้ยังไม่ได้ทดสอบLinux/macOS; ใช้คู่มือrepoประกอบและบันทึกenvironmentต่างกันหากเลือกแพลตฟอร์มอื่น

วิธีที่ตรวจคือ**host local** ไม่ใช้Docker เนื่องจากPR3container routeยังมีNOT VERIFIED/NOT CONFIRMED อย่าอ้างว่าseed/Composeครบจากแพ็กนี้ ไม่deploy/เปิดtunnel/เปิดportสาธารณะเพื่อส่งให้เพื่อน เพื่อนรันlocalเองหรือทดสอบบนเครื่องที่ตกลงร่วมกัน ต้องบันทึกว่าใครเห็น/ทำจริง

## ติดตั้งบนเครื่องผู้ทดสอบ

สร้างcloneใหม่ อย่าใช้working directoryที่มีข้อมูลเดิม ถ้าเคยมีpath/envให้inspectหรือเลือกcloneใหม่ ห้ามลบฐาน/รีเซ็ตshared dataจากคำสั่งชุดนี้

```powershell
git clone https://github.com/PhraewaS/event-system.git gather-independent-uat
Set-Location gather-independent-uat
git checkout --detach f9f824f8af4247cb4dd2fe4d38c9b199b905779e
git rev-parse HEAD
git status --short
```

แตกZIPนี้ลง `artifacts/uat-kit/` ในcloneใหม่ (เป็นignored folder; ไม่commitเครื่องมือoperatorเข้าproductsource) แล้วรันจากrepository root:

```powershell
pwsh -NoProfile -File artifacts/uat-kit/setup-local.ps1
# หากPGอยู่pathอื่น ใช้ -PgBin 'path/to/PostgreSQL/17/bin'
npm run smoke -- http://127.0.0.1:3186
```

`setup-local.ps1`ปฏิเสธwrongcommit/dirtytrackedfiles/existing.env,node_modules,distหรือfolderoperator/portที่ใช้แล้ว สร้างnewlocalclusterSCRAM, DB `pr4_repro_uat_dev`, randomprivate.env, freshnpmci,migrate001–004/explicitseed/build/start ตั้งNODE_ENVdevelopmentและlifecycle=trueเฉพาะDBlocalนี้ ข้อมูล/logอยู่ignored.local ไม่มีTEST_DATABASE_URLเพราะไม่รันautomatedtestsบนฐานUAT

ถ้าคำสั่งใดfailหยุดอ่านlocal logก่อน อย่ารันsetupซ้ำทับenv/cluster หากเปิดclusterไปแล้วและงานถัดไปfail ให้operatorตรวจเฉพาะpathนี้และปิดด้วยpg_ctlตามคู่มือrepo ไม่หยุดเครื่อง/PGอื่น ไม่approveinstallscriptแบบเหมา ไม่bypasshostsecuritypolicy

## บัญชีและการแยกcontext

| Actor | Email | ความหมาย |
| --- | --- | --- |
| O1 | organizer@example.test | เจ้าของfixtureทั้งหมด |
| O2 | organizer2@example.test | Organizerคนอื่นต้องไม่เข้าถึงprivatefixtureของO1 |
| P1 | participant@example.test | Participantหลัก |
| P2 | participant2@example.test | อีกParticipantแยกquota/privacy |
| V | ไม่login | Incognito/contextใหม่ |

Local seedใช้random DEMO_PASSWORDในprivate.envของเครื่องนี้เท่านั้น Operatorอ่านให้ทีมทางช่องทางส่วนตัว ห้ามโพสต์env/password/token/cookie/HARไม่ปกปิดลงIssue รหัสในcloneเก่าใช้ไม่ได้กับcloneใหม่ การเปิดหลายtabในprofileเดียวแชร์session ให้ใช้คนละbrowser profile/contextสำหรับO1/O2/P1/P2/V

## เตรียมข้อมูลชุดหลัก (operator ก่อนเริ่ม)

```powershell
$env:UAT_LOCAL_ACK='isolated-synthetic-only'
node artifacts/uat-kit/prepare-fixtures.mjs main
node artifacts/uat-kit/prepare-fixtures.mjs inspect
```

ใช้คำสั่งmainครั้งเดียวบนfreshDBที่ยังไม่มีregistration Scriptตรวจcommit/loopback/DBชื่อเฉพาะ/ack/lifecycleแล้วpublishผ่านHTTPจริง สร้างเพียงfixture ไม่รันทดสอบอิสระและไม่สรุปPASS รูปแบบmanifestอยู่ `.local/uat-handoff/fixtures.json` มีprefix,EventIDs,URLs,วัน/เวลา/capacityและR3registrationIDs ไม่มีcredential/cookie/CSRF

| Labelในmanifest | จำนวน/วันตั้งต้น | สถานะก่อนผู้ทดสอบเริ่ม |
| --- | --- | --- |
| R1-A/B/C |3event วันเริ่มไทยเดียวกัน+10วัน,capacity4 | ทั้งหมดว่าง;P1/P2quotaวันนั้น0/2 |
| R1-next-day | วันถัดจากR1+11วัน,capacity4 | ว่าง;quotaแยกวัน |
| R2-lifecycle | อีกวัน+13วัน,capacity4 | ไม่มีregistration;P1เริ่มจองเอง |
| R3-last-seat | อีกวัน+15วัน,capacity1 | ว่าง;P1/P2quotaพร้อมสำหรับแข่ง |
| R3-capacity | อีกวัน+16วัน,capacity4 | P1/P2 ACTIVEคนละ1 รวม2registered/2placesleft;lowerbound2 |

วันคำนวณตอนเตรียมจริงจากUTCวันที่+offsetแล้วกำหนดstart12:00+07/deadlineวันก่อน12:00+07 ซึ่งปลอดภัยและแยกจากวันอื่น รายละเอียดexactอยู่manifest ไม่ใช้ID/วันที่dry-runไปทดสอบในอีกเครื่อง

## Fixture cutoff และattendance — เตรียมเมื่อใกล้เริ่มรอบจริง

```powershell
$env:UAT_LOCAL_ACK='isolated-synthetic-only'
node artifacts/uat-kit/prepare-fixtures.mjs boundaries
node artifacts/uat-kit/prepare-fixtures.mjs attendance
node artifacts/uat-kit/prepare-fixtures.mjs inspect
```

รันสองmodeนี้ใกล้เวลาเริ่มsessionเท่านั้น `boundaries`เพิ่มR2-duplicate-raceว่างคนละวัน+14, R2-cancel-cutoffที่มีP1ACTIVEหนึ่ง และR3-capacity-cutoffว่าง ทั้งสองcutoffมีdeadlineอีก10นาที/startอีก45นาที บันทึก `boundary-fixtures.json` ส่วน`attendance`publishstartอีก20นาที/deadlineอีก10นาที จองP1/P2แล้วcancelP2ผ่านHTTP บันทึก `attendance-fixtures.json` มีACTIVE P1หนึ่ง/CANCELLED P2หนึ่ง/checked0 ไม่เปลี่ยนนาฬิกาหรือDBวันเวลา

P1จึงมี2ACTIVEในวันไทยปัจจุบันจากR2cutoff+R4 (quota2/2) ซึ่งตั้งใจและไม่กระทบR1/R2lifecycle/R3ที่ใช้คนละวัน P2attendancecancelledไม่ใช้quotaวันนั้น อย่าเพิ่มcurrent-dayreservationให้P1ก่อนเตรียมสองmodeนี้

ก่อนstartให้ทดสอบfuturedenialก่อน แล้วใช้เวลารอทำR1/R2/R3/R5 จากนั้นหลังserverstartทำR4check-in/report รายงานcountต้องนับACTIVE1และไม่รวมCANCELLED หากถึงนัดวันอื่นอย่าใช้attendancefixtureที่หมดเวลาแล้ว:ทำfreshclone/databaseใหม่อย่างมีขอบเขต หรือให้operatorเตรียมfixtureใหม่ด้วยprefixที่แยกอย่างreviewed ไม่ลบmanifestเพื่อรันscriptซ้ำโดยไม่ประเมินquota/state

## ลำดับและexpected checkpoints6ชุด

### R1 — Quota + integrated booking (CQA11/01)
1. P1จองR1-AและBได้201ทั้งคู่ อ่านmine/ownerroster:แต่ละงานมี1ACTIVE
2. เปิดR1-C:quotaวันนั้น2/2;UIไม่ให้จอง DirectAPIต้อง409 DAILY_REGISTRATION_LIMIT/no newrow,Cยัง0registered
3. P1จองR1-next-dayได้201;P2จองR1-Cได้201เพราะquotaคนละคน
4. เก็บEvent/RegistrationIDsและowner/publiccountsก่อน/หลัง;อย่าไปจองR1-Cด้วยP1ล่วงหน้าก่อนเริ่ม

### R2 — Lifecycle/private history (CQA12/05/09/19 +06/17/18/20ส่วนเกี่ยวข้อง)
1. P1จองR2-lifecycle201 เก็บid/createdAt →cancel200→reload CANCELLED;ownerACTIVEcount0/quotaคืน
2. Logout/re-loginยังเห็นCANCELLED idเดิม;P2อ่านdetailของP1ได้404,V401 จากนั้นP1reactivate200ใช้id/createdAtเดิม/ACTIVE count1/quotaกลับ
3. ACTIVEduplicateAPI409 DUPLICATE_REGISTRATION/noextraallocation;raceใช้R2-duplicate-raceว่างวัน+14จากboundarymanifest quotaP1วันนั้น0/2 ต้องหนึ่ง201หนึ่ง409 ไม่ใช้fixtureที่activeแล้วแล้วอ้างว่าเป็นfirst-registrationrace
4. ตรวจcancelwrongrole/foreignregistration/CSRF-invalid/input-invalid no writesตามcontract ส่วนcancelcutoffใช้R2-cancel-cutoff/P1registrationจากboundarymanifest **อย่าcancelแถวนี้ก่อนdeadline** รอเวลาจริงแล้วPOSTcancelต้อง409 CANCELLATION_CLOSEDคงACTIVE (ต่างจากPOSTreserveหลังdeadlineที่เป็นREGISTRATION_CLOSED) ไม่ใช้deadlineของR2อนาคตแทนcutofftest
5. RawDBtimestampsถ้าต้องใช้ให้operatorread-onlyเฉพาะlocal;รูปUIอย่างเดียวไม่ยืนยันcreatedAt/ownershipbackend

### R3 — Capacity + last seat (CQA13/03 +01/06/17/18/20)
1. R3-capacityเริ่มcap4/ACTIVE2;O1ลดเป็น2ได้200เหลือ0/เพิ่มเป็น3ได้200เหลือ1 ตรวจregistrationIDsไม่เปลี่ยน
2. ขอcapacity1ต้อง409 CAPACITY_BELOW_ACTIVE_COUNT/no writes;O2 404,P1 403;CSRF/inputdenialตามcontract
3. P1/P2เปิดR3-last-seatก่อนแข่ง ส่งใกล้พร้อมกัน:หนึ่ง201หนึ่ง409 EVENT_FULL;ownerACTIVE1/remaining0;ผู้แพ้APIซ้ำยัง409
4. Capacitycutoffใช้R3-capacity-cutoffจากboundarymanifestจริง รอdeadlineแล้วO1PATCHต้อง409 CAPACITY_CHANGE_CLOSED/no-write RecordsubcheckBLOCKEDหากไม่ได้เตรียม/ไม่รอเวลา ไม่อ้างครบชุดจาก1–3เท่านั้น

### R4 — Attendance + new endpoint access (CQA14/15/04/17/18)
1. ก่อนstartตรวจP1ACTIVE futurecheck-inของO1ได้409 CHECK_IN_NOT_OPEN;V/P/O2privateGET/POSTได้401/403/404ตามauth/order ต้องไม่เปิดข้อมูล
2. หลังstart O1อ่านreportACTIVE1/checked0/not1/0%;check-inP1ได้200 แล้วreload/reportเป็น1/1/0/100% เก็บfirstactor/time
3. ส่งcheck-inP1ซ้ำAPIต้อง200คงfirstactor/time;P2CANCELLEDcheck-inหลังstartได้409 REGISTRATION_NOT_ACTIVE/not counted ไม่ฟื้นแถว/attendance
4. ตรวจCSRF/input/registration-eventscopeที่เลือกกับendpointใหม่และno writes ให้มั่นใจได้correcttime/statusfixtureก่อนแปลresponse ถ้าขาดsubfixtureให้ระบุPARTIAL/BLOCKED

### R5 — Session/account switch (CQA21/05)
1. P1logoutแล้วoldsessionprivateAPI401;loginP2ในcontextที่สลับบัญชีไม่เห็นmine/quota/identityของP1
2. ถ้าทดสอบquotaresponseเก่าค้างได้ให้บันทึกresponse/request/orderและผลจริง;ถ้าทำไม่ได้ใช้currentautomatedguardtestsเป็นsupportและระบุNOT_MANUALLY_TESTED ไม่อ้างindependentPASSเงื่อนไขนั้น
3. O1/P1role-switchnavigationถูก;คงO2และVแยกcontextเพื่อไม่สับสนnegativechecks

### R6 — Changed UI (CQA16, optional10spot)
ตรวจquotastatus,Cancelled/Confirmed,capacityform/feedbackและattendancereport/rosterที่1440×1000และ390×844 ใช้Tab/Shift+Tab/Enter/Spaceในcontrolsที่เกี่ยวข้อง เก็บlabels/loading/error/empty/focus/overflowเฉพาะที่เห็นจริง พร้อมภาพrole/case/SHA ไม่อ้างscreenreaderหรือexhaustiveaccessibility

## เพิ่ม fixture ด้วยUI เมื่อsubcheckต้องใช้

รายการmain+boundaries+attendanceเป็น**baseline** ไม่สร้างทุกmalformed/scopedenialแทนผู้ทดสอบ สำหรับforeign-eventscopeใช้สองeventที่manifestมีอยู่แล้ว:O1check-inส่งR4registrationไปR3eventต้องไม่พบตามscope ไม่ต้องสร้างข้อมูลcross-eventโดยแก้DB หากต้องเพิ่มfixtureจริงให้O1Publishปกติต่อท้ายprefixและเลือกวันให้quotaพร้อม กรอกstart>deadline>servernow เผื่อเวลาเก็บหลักฐาน ไม่แก้DB/clockข้ามกฎ

R1/R3raceที่ใช้ไปแล้วไม่freshอีก; rerunหลังพบdefectต้องบันทึกfixSHAและสร้างnewfixturesอย่างมีขอบเขต รักษาผลFAILแรก ไม่ใช้seedซ้ำเป็นreset เพราะseedidempotentไม่ล้างdata/quota

## API checksและแบบผล

ดูAPI-NOTES.mdสำหรับmanualrequestsที่ผู้ทดสอบเลือกทำเองและendpointmapping ดูRESULT-TEMPLATE.mdเพื่อบันทึก6sets/subchecks/historicalsupport/defect/retest/decision คงNOT_VERIFIEDจนทำจริง

เคส02/07/08/10/searchvalidationที่รับรองเก่าแล้วใช้historicalsupport+currentregressionพร้อมเหตุผล ไม่เสนอรันใหม่ทั้งหมด;หากพบผลกระทบจริงให้ขยาย ไม่เอาoldPASSมาเป็นnewPASS

## จบ session / เปิดใหม่

```powershell
node artifacts/uat-kit/prepare-fixtures.mjs inspect
pwsh -NoProfile -File artifacts/uat-kit/stop-local.ps1
```

stopตรวจcheckout/receipt/ownlistenerPID/clusterpathก่อนหยุด เก็บenv/data/manifest/logไว้ ไม่ลบvolume/DB ไม่หยุดDockerหรือPGprojectอื่น

หากต้องresumeข้อมูลเดิม operatorเปิดเฉพาะclusterpathนี้ด้วย `pg_ctl -D .local/uat-handoff/pgdata -l .local/uat-handoff/postgres.log -o '-h 127.0.0.1 -p 55476' -w start` แล้ว `npm run start` จากroot/.envเดิม ก่อนเริ่มให้เช็กports/identities หยุดappterminalCtrl+Cตอนจบ ถ้าใช้manualstart PIDเปลี่ยนห้ามใช้receiptเก่าstopแบบเหมา ต้องตรวจactualownPID/pathใหม่

**ยังไม่ปิด #9/#116 ไม่merge/deploy/activation/fenceหรือส่งข้อความให้ทีมจากแพ็กนี้** Local setup/fixture operator checksไม่ใช่independentUAT;assessed final release/livepersistenceแยกต่างหาก
