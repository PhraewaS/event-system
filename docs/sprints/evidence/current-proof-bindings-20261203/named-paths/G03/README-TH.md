# G03 — Pub/Sub configuration scope

ตอบข้อค้างเฉพาะ G03 จาก [PhraewaS review](https://github.com/PhraewaS/event-system/issues/8#issuecomment-7377812757) โดยอ่าน configuration/audit เฉพาะจุด ไม่มี fence/UAT ซ้ำ

## ผลที่ตรวจได้จริง

| รายการ | ผล |
| --- | --- |
| Pub/Sub API | ENABLED เดิม; ไม่เปิดหรือเปลี่ยน API |
| Current topics/subscriptions | GET HTTP200 ครบทุกหน้า ทั้งคู่เป็น0 เมื่อ3ธ.ค.ประมาณ19:16น.ไทย |
| Push endpoint / OIDC auth SA | ไม่มี subscription ในรายการ จึงไม่มี endpoint/auth SA ที่ configured ผ่าน project-owned subscriptionให้เชื่อมถึงGather/runtime/migrator |
| Eventarc | API DISABLED; ไม่เปิดเพื่ออ่าน stored triggers และไม่อ้างว่าจึงไม่มี stored/in-flight trigger |
| Targeted configuration audit | pubsub.googleapis.com + eventarc.googleapis.com, project+organization, 2026-11-29T05:34:41.605634Z ถึง 2026-12-03T12:16:43.388398+00:00; HTTP200, ครบทุกหน้า,0entries |
| Log retention | _Required ACTIVE/locked,400วันตามmetadataปัจจุบัน; ไม่เปลี่ยนsettings |

ไฟล์ `pubsub-subscriptions.json`, `pubsub-topics.json`, `pubsub-eventarc-audit.json` เก็บendpoint/filter/resources/เวลา/ครบหน้าตามจริง ไม่ใช่asset-index inference. Queryใหม่นี้เติมserviceที่E14เดิมไม่รวม โดยไม่แก้filterหรือtimestampไฟล์เก่า

## ขอบเขตข้อสรุป

หลักฐานปัจจุบันไม่พบ project-owned configured Pub/Sub delivery routeไปGather และquery configurationย้อนหลังไม่พบrecordในช่วงที่ระบุ. เสนอให้reviewerประเมิน G03 เป็น **Google-managed platform exception ที่ไม่มี observed project-owned configured Gather route** ไม่ใช่บัญชีที่ถูกถอนtoken/signing permissionsแล้ว

การอนุมานย้อนหลังจากcurrent empty config + no recorded config changesจำกัดอยู่ในaudit resource/service/ช่วงเวลาที่ระบุ ไม่ใช่snapshotruntimeย้อนหลัง. ไม่มีข้อมูลครบทุกmessage/token/foreign project. เก็บข้อจำกัดนี้ ไม่ย้อนวันที่ผลGETใหม่เป็น29พ.ย. และไม่ใช้API disabledแทนคำยืนยันว่าไม่มี storedEventarc triggers

ตาม[Pub/Sub audit documentation](https://docs.cloud.google.com/pubsub/docs/audit-logging) การสร้าง/ลบ/แก้topic/subscription/PushConfigและpolicyเป็นAdmin Activity แต่ messagePublish/Subscribe/Acknowledgeไม่ได้มีData Access auditครบแบบเดียวกัน. [Cloud Audit Logs](https://docs.cloud.google.com/logging/docs/audit#admin-activity) ระบุว่าAdmin Activityไม่สามารถปิดหรือexcludeได้; [required sink](https://docs.cloud.google.com/logging/docs/routing/overview#required) ต่างจากdefault sink. จึงใช้ผลนี้อธิบายconfiguration coverageเท่านั้น ไม่อ้างประวัติทุกการส่งข้อความหรือSQLwrite

## Bindings และคำตัดสินที่ยังต้องมี

H02/S01 เพิ่มคำยืนยันโดยตรงจากPhraewaSว่าไม่เคยตั้งautomationภายนอกเอง ตามขอบเขตส่วนตัวเท่านั้น. หลักฐานเดิมและremaining row scopesคงไว้

`historical-fence.DRAFT.json`, proposal และworkflowในZIPนี้คงbytesเดิม. **ยังไม่apply5field patch/ไม่ติดตั้งtrusted pin**. หากreviewerยอมรับnamed G03 scopeตามcontract ให้ยืนยันexact proposalและresulting fence body hash `sha256:59d7591ebe334f5283fa7a48d0fc3b2dcc48851211e68895cee5ab7b9d2bcc7e` พร้อมworkflowhashเดิมจากการตรวจจริง ไม่ใช้การคำนวณhashตรงแทนcontent approval

Current proofเดิมยังไม่สด; การอ่านG03ครั้งนี้ไม่refreshcurrentProofหรืออนุมัติwindowใหม่. ไม่มีmaintenance/check-only/deploy/DB/lifecycle/permission changes

## ตรวจไฟล์

แตกZIPแล้วรัน `python verify-G03.py` เพื่อตรวจhash/ช่วงquery/filter/จำนวนรายการและความคงเดิมของbindingsแบบoffline. `G03-UPDATED-ROW.json` และ`G03-SCOPE-RESULT.json`เป็นจุดอ่านหลัก; sourceJSONมีค่าจริงประกอบ ไม่ต้องอ่านpacketอื่นใหม่ทั้งหมด
