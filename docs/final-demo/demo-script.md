# Current reference — 16December2026

Current status is [normal-finalization packet](finalization-20261216/README.md); clip index is [demo-index.json](demo-index.json). PR129/F released; PR128/#118/#127 reopened for real review/integration. The original record below is historical, not a command to repeat accepted operations or a current assertion that no recording/Cloud/Compose evidence exists.

<details><summary>Original dated record retained</summary>

# PR8: บทและรายการถ่าย Final demo — Gather

Issue [#127](https://github.com/PhraewaS/event-system/issues/127) · parent [#118](https://github.com/PhraewaS/event-system/issues/118) · **PLANNED: ยังไม่มีวิดีโอจริง**

ผู้ใช้ยืนยัน12ธันวาคม2026ว่ายังไม่ได้อัด ให้เตรียมบท/รายการถ่ายก่อน ตารางเวลาเป็นบทประมาณการ ไม่ใช่timestampของวิดีโอจริง รุ่นแอป `v1.0.0` → `d3911aa0c8bb7858a4a42baf118d11f67e4c1159`; imageเดิม digest37dd0a…24dee62ได้รับversion-bindingacceptanceแล้ว ไม่อ้างว่าimagebuildจากtagใหม่

## การจัดฉากและเตรียมก่อนถ่าย

ทั้งสองคนอยู่presentร่วมกันในภาพจริง แนะนำกล้องเดียวเห็นทั้งคู่+screen captureของแอป ไม่ใช้วิดีโอประชุมที่ต่างคนต่างpresent ตัดช่วงพิมพ์/รอโหลดได้ แต่ไม่ตัดต่อจนให้ผลคนละรุ่นดูเป็นรอบเดียวกัน ตั้งเป้า3:50นาทีและตรวจfinaldurationไม่เกิน4:00ตามPartE ใช้ไมค์ชัดเจนและซ่อนnotifications/credentials/ข้อมูลส่วนบุคคล

- ใช้actualrunningfinalappURLและreadbackรุ่นก่อนถ่าย เก็บshootdate/URL/revision/digest/source-equivalence receiptในdemo-index
- เตรียมO1เจ้าของ/P1ผู้ร่วม/P2บัญชีwrongroleและsyntheticrecord IDsผ่านprivatehandoff ไม่โชว์password/cookies/CSRF/headersecrets
- การpublish/register/rulerejection/check-inระหว่างถ่ายเป็นbusinessrequests ต้องยืนยันขอบเขตsyntheticfixturesก่อนถ่าย แผนนี้ไม่อนุญาตให้เขียนGCP/seed/restart/deployโดยปริยาย ไม่มีข้อมูลที่เหมาะสมให้หยุดและเตรียมfixtureขอคำอนุญาตแยก
- ใช้futureeventที่publish/registerได้สำหรับS1; ใช้eventที่มีอยู่และstartผ่านแล้วสำหรับattendance หรือแสดงpersistedattendanceที่มีอยู่ ไม่แก้เวลาDB/ย้อนเวลาAPIเพื่อสร้างฉาก
- รอFD02targetedpersistence/authenticatedreceiptที่รับรองแล้วก่อนกล่าวว่าfinalpersistenceผ่าน ไม่ทำoperationบนกล้องเพื่อให้คลิปดูครบ ไม่claimbrowserreloadเป็นrestart

## บทประมาณการ 3:50 นาที

| เวลาบท | ผู้พูด/ภาพ | คำพูดเสนอและการกระทำจริง |
| --- | --- | --- |
| 0:00–0:20 | PhraewaS และ guluJa อยู่ร่วมกัน; title/version card + URL จริง | PhraewaS: “พวกเราเสนอ Gather ระบบลงทะเบียนและเช็กชื่อกิจกรรม รุ่นที่ประเมินคือ v1.0.0 commit d3911aa ค่ะ” guluJa: “ครอบคลุมการจัดกิจกรรม การลงทะเบียน โควต้า ยกเลิก–ลงทะเบียนใหม่ ปรับความจุ และรายงานผู้เข้าร่วมครับ/ค่ะ” |
| 0:20–1:00 | PhraewaS;O1/P1contexts | “ผู้จัดสร้างกิจกรรมตามเงื่อนไขความจุและเวลา ผู้เข้าร่วมค้นหาและเปิดรายละเอียดกิจกรรมได้ค่ะ” แสดงpublish/discoverจริงตามsynthetictransactionที่อนุมัติ หรือpreparedactualeventและกล่าวตรงว่าบันทึกไว้แล้ว ไม่ใช้slideแทนexecution |
| 1:00–1:35 | PhraewaS;P1myregistrations+refresh | “เมื่อลงทะเบียนแล้ว ระบบแสดงรายการส่วนตัวจากbackend พร้อมสถานะและวันเวลาเดิมค่ะ” แสดงsavedID/createdAt,ACTIVE/CANCELLEDที่มีอยู่;สาธิตcancel/reactivateเฉพาะเมื่ออนุมัติbusinesswritesและdeadlineยังเปิด ห้ามบอกว่าได้กดทำถ้าแสดงเฉพาะข้อมูลเดิม |
| 1:35–2:10 | guluJa;domainruleผลจริง | “กฎสำคัญคือป้องกันการจองเกินความจุ/เกินสองกิจกรรมต่อวัน ระบบปฏิเสธด้วยข้อความและAPIerrorโดยไม่เพิ่มรายการครับ/ค่ะ” เลือกหนึ่งruleที่fixtureพร้อม แสดงactualUI+filteredAPIstatusตามผลจริง ไม่สมมติโค้ด/ผลรัน;ไม่นับ403role-denialแทนdomainbusinessrule |
| 2:10–2:50 | guluJa;O1roster+attendance | “เฉพาะเจ้าของกิจกรรมเห็นรายชื่อและรายงานเช็กชื่อ ผลนับเฉพาะACTIVE และคงเวลาเช็กชื่อครั้งแรกครับ/ค่ะ” แสดงreportactualcounts;check-inwriteเฉพาะเมื่อได้รับอนุญาตและeligible ถ้าแสดงexistingattendanceให้บอกตรงว่าเป็นผลที่บันทึกแล้ว |
| 2:50–3:20 | guluJa;wrongrole/foreignownerGETและnegativecase | “การซ่อนปุ่มอย่างเดียวไม่พอ backendปฏิเสธParticipant403 และผู้จัดคนอื่น404ครับ/ค่ะ” แสดงactualprotectedGET/errorที่ไม่เผยprivatebody ไม่ใช้invalidUUID400แทนownership |
| 3:20–3:40 | PhraewaS;FD02before/afterreceipt+sameIDreadback | หลังมีreceiptจริงจึงกล่าว: “หลังoperationที่บันทึกไว้บนDBเดิม เรายังอ่านID เวลา สถานะ และattendanceเดิมได้ค่ะ” แสดงcondensedpre/postreceipt+liveexistingrecord ไม่ต้องทำoperationใหม่เพื่อถ่าย;หากยังไม่มีผลให้บอกpendingและยังไม่ประกาศคลิปพร้อมส่ง |
| 3:40–3:50 | ทั้งคู่ในภาพ | “เราใช้CIและindependentUATตามรุ่นที่ระบุ และเปิดเผยข้อจำกัดไว้ในรายงาน ขอบคุณค่ะ/ครับ” ไม่กล่าวว่าไม่มีdefectทั้งระบบ หรือautomaticcoordinatorผ่าน หากมีเพียงmanualrecovery |

## รายการไฟล์/ภาพที่ต้องถ่ายจริง

| Shot | เนื้อหา | Record ที่ต้องแนบเมื่อถ่ายแล้ว |
| --- | --- | --- |
| S01 | presentersร่วมกัน+theme+version/URL | ชื่อทั้งสอง/วันที่ถ่าย/fullcommit/digest |
| S02 | actualpublish/discover+registration journey | syntheticevent/regIDs,role,permissionของธุรกรรม |
| S03 | lifecycle/capacity/quotaruleที่เลือกและnegativecase | expected/actual/status/no-unexpectedrows;version |
| S04 | privateownerroster/attendance และbackenddenial | owner/participant/foreignalias,filteredresponse |
| S05 | durabledatareceiptและsame-recordliveview | FD02acceptedreceipt/operationID/date/pre-postIDs |
| S06 | limitationsและclosingร่วมกัน | ข้อจำกัดตรงfinalPDF |

หลังถ่าย: บันทึกfileSHA256/duration/actualtimestamps,ตรวจเสียง/อ่านหน้าจอได้,ตรวจว่าpresentร่วมกัน,อัปโหลดYouTubeผ่านบัญชีทีมตามคำอนุญาต,ตรวจviewpermissionจากผู้มีลิงก์,อัปเดตdemo-indexและPDFPartE guluJa ตรวจ exact head/CI ก่อน Ready ไม่tickDEMO02/03จากบทนี้


</details>
