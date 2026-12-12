# Contributions จากหลักฐาน GitHub ทั้งโครงการ — รอตรวจถ้อยคำ Final

ผู้ใช้ขอวิเคราะห์จากงานทั้งหมดใน GitHub วันที่12ธันวาคม2026 รายการนี้อ่าน **84 PR ก่อนเริ่ม PR8** แบบครบทุกหน้าของ API พร้อม formal reviews/ผู้ merge และ commit ที่เข้าถึงได้จาก accepted staging ca6d988 แยกการเป็นผู้เขียนPR ผู้review และผู้merge ไม่ถือว่าผู้เปิดPRเขียนทุกบรรทัดเอง

## สรุปหน้าที่ที่มีหลักฐานรองรับ

| คน | ผลงานที่สังเกตจากประวัติ | ตัวอย่างหลักฐาน |
| --- | --- | --- |
| **แพร / PhraewaS** | Sprint1: โครงสร้าง/ฐานข้อมูล/authentication, publish/discovery, capacity-safe registration, private records/owner roster, UI/browser checks และแก้account-switch; Lab5: Docker/GCP-readiness/CI/WIF/deployworkflowและหลักฐานpersistence; Final: baseline/matrix/reproduction/QA/main-tag release/evidence/PDF และรวบรวมUATกับworkflow; ทำindependentreviewและmergeงานSprint2–3ของจ้า | PR14–21,28/29,39/40,50/52,57/59/65/68/72,111/113/115/117/120/122/124/126; formalreviewsของPR87/88/94/98/102/108 |
| **จ้า / guluJa** | Lab6: แก้Locationvalidationและoverflow พร้อมseverity/retestworkflow; Lab7/Sprint2: quota, lifecycle/cancel-reactivate/capacity, credential-retirement/contracts/readback/releasegates และแก้operatorpostcheck; Sprint3: check-in/attendance/aggregateและrelease; ทำindependentreview/mergeงานSprint1,Lab5และFinalของแพร รวมreviewFD02imagebindingในIssue118 | PR77–80,82–84,86–109โดยเฉพาะ87/88/93–100/102–103/106/108; reviews PR28/39/50/65/111/113/115/117/120/122/124/126; Issue118comment7651277803 |

รายละเอียดreviewstates/commit/วันที่และURLอยู่ใน [source inventory](contribution-evidence.json) และตารางครบทุกPRด้านล่าง ตัวอย่างข้างต้นคัดตามaccountauthorและหัวข้อจริง ไม่เพิ่มบทบาทUATของทีมCrustCraftให้เป็นงานของทั้งสองคน ไม่อ้าง automatic-coordinator successจากmanualrecovery

## ตัวเลขเพื่อบอกขอบเขตข้อมูลเท่านั้น

| Account | PR author | Distinct PR ที่มี formal review | PR ที่เป็นผู้ merge |
| --- | ---: | ---: | ---: |
| PhraewaS | 53 | 33 | 35 |
| guluJa | 31 | 48 | 44 |

Commit ที่เข้าถึงได้จาก staging ที่รับแล้ว: 274 รายการ (รวม merge commits); GitHub author mapping: guluJa=43, PhraewaS=130, UNMAPPED=99, poom2548=1, meebotsompurin-stack=1. จำนวนเหล่านี้ **ไม่ใช่สัดส่วนeffort/คะแนน/เวลาทำงาน** และ formal review รวมCOMMENTED/DISMISSEDด้วย ต้องอ่านstate/commitเมื่ออ้างacceptance

## ถ้อยคำ contribution เสนอสำหรับรายงาน

**PhraewaS:** รับผิดชอบการพัฒนาและตรวจระบบหลักSprint1 งานเตรียมcontainer/clouddeliveryและCI รวบรวมbaseline/traceability/reproduction/QA/evidence/finalreport ตลอดจนreviewและintegrationงานSprint2–3ของเพื่อน ตามIssue/PRที่อ้าง

**guluJa:** รับผิดชอบการแก้defectจากLab6 การพัฒนากฎquota/lifecycle/capacityและเครื่องมือตรวจreleaseในSprint2 งานcheck-in/attendance/reportในSprint3 พร้อมreviewและintegrationงานของแพรและตรวจรับหลักฐานFinal ตามIssue/PRที่อ้าง

ทั้งสองคนมีบทบาทเขียนงานและตรวจงานของอีกฝ่าย ข้อมูลบัญชีGitHubเป็นaccountattribution ไม่ยืนยันเวลาแรงงาน/ผู้พิมพ์โค้ดรายบรรทัดหรือความเข้าใจส่วนบุคคล ให้ทั้งสองคนตรวจถ้อยคำก่อนfinalhumancontribution/reportsign-off

## AI-use declaration ที่ยืนยันได้ / ข้อจำกัด

ในsessionส่งมอบนี้ใช้Codexช่วยตรวจและเรียบเรียงเอกสาร จัดmatrix/evidence ตรวจhash สร้างPDFdraft/เครื่องมือตรวจและร่างworkflow/ข้อความ ตามที่มีบันทึกจริง มนุษย์รับผิดชอบreview/sign-off/การนำเสนอและส่งงาน ไม่อ้างAIเป็นผู้ทดสอบอิสระ ไม่อ้างว่าAIทำUATแทนCrustCraft

GitHubhistoryเพียงอย่างเดียว **พิสูจน์ไม่ได้** ว่าแต่ละคนใช้AIกับงานใดบ่อยเท่าใด/สัดส่วนเท่าไร จึงไม่แต่งindividualAIdeclarationหรือเซ็นยืนยันแทน ทั้งสองคนต้องยืนยันข้อมูลส่วนนี้ก่อนส่งFinal

## รายการ PR ที่ตรวจครบ

| PR | Author | Merged by | Formal reviewers / states | หัวข้อ |
| --- | --- | --- | --- | --- |
| [#10](https://github.com/PhraewaS/event-system/pull/10) | PhraewaS | not merged | none recorded | [Superseded] Combined Sprint 1 implementation — separated into PRs #14–#21 |
| [#14](https://github.com/PhraewaS/event-system/pull/14) | PhraewaS | meebotsompurin-stack | meebotsompurin-stack:APPROVED | [Sprint 1] Engineering baseline, project foundation and persistent database |
| [#15](https://github.com/PhraewaS/event-system/pull/15) | PhraewaS | poom2548 | poom2548:APPROVED | [Sprint 1] Authentication, sessions and authorization foundation |
| [#16](https://github.com/PhraewaS/event-system/pull/16) | PhraewaS | guluJa | guluJa:APPROVED; guluJa:COMMENTED | [Sprint 1] Publish and discover validated events |
| [#17](https://github.com/PhraewaS/event-system/pull/17) | PhraewaS | guluJa | guluJa:APPROVED; guluJa:COMMENTED | [Sprint 1] Capacity-safe registration and private registration access |
| [#18](https://github.com/PhraewaS/event-system/pull/18) | PhraewaS | guluJa | guluJa:APPROVED; guluJa:COMMENTED | [Sprint 1] Owned event management and registration rosters |
| [#19](https://github.com/PhraewaS/event-system/pull/19) | PhraewaS | guluJa | guluJa:APPROVED; guluJa:COMMENTED | [Sprint 1] Participant and organizer screens |
| [#20](https://github.com/PhraewaS/event-system/pull/20) | PhraewaS | guluJa | guluJa:APPROVED; guluJa:COMMENTED | [Sprint 1] Browser verification and execution evidence |
| [#21](https://github.com/PhraewaS/event-system/pull/21) | PhraewaS | guluJa | guluJa:APPROVED; guluJa:COMMENTED | [Sprint 1] Repository delivery conventions and local containers |
| [#24](https://github.com/PhraewaS/event-system/pull/24) | PhraewaS | PhraewaS | guluJa:APPROVED; guluJa:CHANGES_REQUESTED | [Sprint 1 Release] Publish accepted event-system application to main |
| [#26](https://github.com/PhraewaS/event-system/pull/26) | PhraewaS | guluJa | guluJa:APPROVED | [Sprint 1 Fix] Correct release README status and browser evidence attribution |
| [#28](https://github.com/PhraewaS/event-system/pull/28) | PhraewaS | guluJa | guluJa:APPROVED; guluJa:COMMENTED | [Sprint 1 Fix] Await completed browser account switch before roster checks |
| [#29](https://github.com/PhraewaS/event-system/pull/29) | PhraewaS | guluJa | guluJa:APPROVED | [Sprint 1 Release] Integrate reviewed browser account-switch fix into main |
| [#31](https://github.com/PhraewaS/event-system/pull/31) | PhraewaS | guluJa | guluJa:APPROVED; guluJa:COMMENTED | [Sprint 1 Docs] Reconcile accepted release status and preserve evidence history |
| [#33](https://github.com/PhraewaS/event-system/pull/33) | PhraewaS | guluJa | guluJa:APPROVED; guluJa:COMMENTED | [Sprint 1 Docs] Promote reviewed release documentation to main |
| [#35](https://github.com/PhraewaS/event-system/pull/35) | PhraewaS | guluJa | guluJa:APPROVED; guluJa:CHANGES_REQUESTED | [Sprint 1 Docs] Complete product baseline and three-sprint plan |
| [#37](https://github.com/PhraewaS/event-system/pull/37) | PhraewaS | guluJa | guluJa:APPROVED; guluJa:COMMENTED | [Sprint 1 Docs] Promote reviewed baseline and three-sprint plan to main |
| [#38](https://github.com/PhraewaS/event-system/pull/38) | PhraewaS | PhraewaS | none recorded | Syncing staging with main |
| [#39](https://github.com/PhraewaS/event-system/pull/39) | PhraewaS | guluJa | guluJa:APPROVED; guluJa:CHANGES_REQUESTED | Prepare the app for Cloud Run (#7) |
| [#40](https://github.com/PhraewaS/event-system/pull/40) | PhraewaS | guluJa | guluJa:APPROVED; guluJa:COMMENTED | Verify Episode 3 Docker startup and database persistence |
| [#50](https://github.com/PhraewaS/event-system/pull/50) | PhraewaS | guluJa | guluJa:APPROVED; guluJa:CHANGES_REQUESTED | [Lab 5][Ep.4] Add reusable PR CI and offline deployment checks |
| [#51](https://github.com/PhraewaS/event-system/pull/51) | PhraewaS | guluJa | guluJa:APPROVED; guluJa:COMMENTED | [Lab 5 Release] Promote reviewed cloud readiness, Docker and Episode 4 CI |
| [#52](https://github.com/PhraewaS/event-system/pull/52) | PhraewaS | guluJa | guluJa:APPROVED; guluJa:COMMENTED | fix(deploy): support short secret IDs and document first GCP deployment |
| [#53](https://github.com/PhraewaS/event-system/pull/53) | PhraewaS | guluJa | guluJa:APPROVED; guluJa:COMMENTED | release: รวมการแก้ Secret parser และเอกสารผล deploy จาก #52 |
| [#54](https://github.com/PhraewaS/event-system/pull/54) | PhraewaS | guluJa | guluJa:APPROVED | docs: record live C-04 verification for Lab 5 |
| [#55](https://github.com/PhraewaS/event-system/pull/55) | PhraewaS | PhraewaS | guluJa:APPROVED | release: record live C-04 verification for Lab 5 |
| [#56](https://github.com/PhraewaS/event-system/pull/56) | PhraewaS | not merged | none recorded | [Lab 5][C-02] Demonstrate required check blocking merge |
| [#57](https://github.com/PhraewaS/event-system/pull/57) | PhraewaS | PhraewaS | guluJa:APPROVED | [Lab 5][Ep.6] Record WIF, demo environment and C-02 evidence |
| [#58](https://github.com/PhraewaS/event-system/pull/58) | PhraewaS | PhraewaS | guluJa:APPROVED | [Lab 5][Ep.6] Release WIF, demo environment and C-02 documentation |
| [#59](https://github.com/PhraewaS/event-system/pull/59) | PhraewaS | PhraewaS | guluJa:APPROVED | [Lab 5][Ep.7] Add main-only Gather deployment workflow |
| [#60](https://github.com/PhraewaS/event-system/pull/60) | PhraewaS | guluJa | guluJa:APPROVED | [Lab 5][Ep.7] Release the Gather deployment workflow |
| [#61](https://github.com/PhraewaS/event-system/pull/61) | PhraewaS | guluJa | guluJa:APPROVED | [Lab 5][Ep.7] Verify repeatable deploy with a homepage copy change |
| [#62](https://github.com/PhraewaS/event-system/pull/62) | PhraewaS | guluJa | guluJa:APPROVED | [Lab 5][Ep.7] Release homepage change for C-06 deploy proof |
| [#63](https://github.com/PhraewaS/event-system/pull/63) | PhraewaS | guluJa | guluJa:APPROVED | [Lab 5][Ep.7] Record verified C-06 deployment evidence |
| [#64](https://github.com/PhraewaS/event-system/pull/64) | PhraewaS | guluJa | guluJa:APPROVED | [Lab 5][Ep.7] Release verified C-06 deployment evidence |
| [#65](https://github.com/PhraewaS/event-system/pull/65) | PhraewaS | guluJa | guluJa:APPROVED | [Lab 5][Ep.8] Add digest-verified rollback and roll-forward workflow |
| [#66](https://github.com/PhraewaS/event-system/pull/66) | PhraewaS | guluJa | guluJa:APPROVED | [Lab 5][Ep.8] Release digest-verified manual image workflow |
| [#67](https://github.com/PhraewaS/event-system/pull/67) | PhraewaS | guluJa | guluJa:APPROVED; guluJa:CHANGES_REQUESTED | [Lab 5][Ep.8] Separate demo account credentials |
| [#68](https://github.com/PhraewaS/event-system/pull/68) | PhraewaS | guluJa | guluJa:APPROVED | [Lab 5][Ep.8] Record C-05 cloud persistence evidence |
| [#69](https://github.com/PhraewaS/event-system/pull/69) | PhraewaS | guluJa | guluJa:APPROVED | [Lab 5][Ep.8] Release verified C-05 persistence evidence |
| [#70](https://github.com/PhraewaS/event-system/pull/70) | PhraewaS | guluJa | guluJa:APPROVED | [Lab 5][Ep.8] Document verified rollback and roll-forward |
| [#71](https://github.com/PhraewaS/event-system/pull/71) | PhraewaS | guluJa | guluJa:APPROVED | [Lab 5][Ep.8] Release rollback and roll-forward evidence |
| [#72](https://github.com/PhraewaS/event-system/pull/72) | PhraewaS | guluJa | guluJa:APPROVED | [Lab 5] Finalize deployment guide and C-03 evidence |
| [#73](https://github.com/PhraewaS/event-system/pull/73) | PhraewaS | guluJa | guluJa:APPROVED | [Lab 5] Sync main history into staging for the docs release |
| [#74](https://github.com/PhraewaS/event-system/pull/74) | PhraewaS | guluJa | guluJa:APPROVED | [Lab 5] Release the final deployment guide |
| [#77](https://github.com/PhraewaS/event-system/pull/77) | guluJa | PhraewaS | PhraewaS:APPROVED; PhraewaS:COMMENTED | [Lab 6] แก้ Location validation และหน้า Event Detail ล้น (#76) |
| [#78](https://github.com/PhraewaS/event-system/pull/78) | guluJa | PhraewaS | PhraewaS:APPROVED; PhraewaS:COMMENTED | [Lab 6] รวมการแก้ไข Issue #76 เข้า Sprint 1 staging |
| [#79](https://github.com/PhraewaS/event-system/pull/79) | guluJa | PhraewaS | PhraewaS:APPROVED; PhraewaS:COMMENTED | [Lab 6] เติม severity ผู้รับผิดชอบ และสถานะข้อบกพร่อง #76 |
| [#80](https://github.com/PhraewaS/event-system/pull/80) | guluJa | PhraewaS | PhraewaS:APPROVED; PhraewaS:COMMENTED | [Lab 6] Release การแก้ไขข้อบกพร่อง #76 |
| [#82](https://github.com/PhraewaS/event-system/pull/82) | guluJa | PhraewaS | PhraewaS:APPROVED; PhraewaS:CHANGES_REQUESTED; PhraewaS:COMMENTED | [Lab 7] กำหนดกฎและแผนทดสอบการลงทะเบียนไม่เกิน 2 กิจกรรมต่อวัน |
| [#83](https://github.com/PhraewaS/event-system/pull/83) | guluJa | PhraewaS | PhraewaS:APPROVED; PhraewaS:CHANGES_REQUESTED; PhraewaS:COMMENTED | [Lab 7] จำกัดการลงทะเบียนไม่เกิน 2 กิจกรรมต่อวันเริ่มกิจกรรม |
| [#84](https://github.com/PhraewaS/event-system/pull/84) | guluJa | PhraewaS | PhraewaS:APPROVED | [Lab 7] ปล่อยกฎลงทะเบียนไม่เกิน 2 กิจกรรมต่อวันขึ้น main |
| [#86](https://github.com/PhraewaS/event-system/pull/86) | guluJa | PhraewaS | PhraewaS:APPROVED; PhraewaS:CHANGES_REQUESTED; PhraewaS:COMMENTED | [Sprint 2] กำหนด contract การยกเลิก ลงทะเบียนซ้ำ และปรับความจุ |
| [#87](https://github.com/PhraewaS/event-system/pull/87) | guluJa | PhraewaS | PhraewaS:APPROVED; PhraewaS:CHANGES_REQUESTED; PhraewaS:COMMENTED | [Sprint 2] เพิ่มการยกเลิกและกลับมาลงทะเบียน พร้อมคืนที่นั่งและโควต้า |
| [#88](https://github.com/PhraewaS/event-system/pull/88) | guluJa | PhraewaS | PhraewaS:APPROVED; PhraewaS:CHANGES_REQUESTED; PhraewaS:COMMENTED | [Sprint 2] เพิ่มการปรับความจุกิจกรรมโดย Organizer เจ้าของ |
| [#89](https://github.com/PhraewaS/event-system/pull/89) | guluJa | PhraewaS | PhraewaS:APPROVED; PhraewaS:CHANGES_REQUESTED | [Sprint 2] Release การยกเลิก ลงทะเบียนซ้ำ และปรับความจุกิจกรรม |
| [#90](https://github.com/PhraewaS/event-system/pull/90) | guluJa | PhraewaS | PhraewaS:APPROVED | [Sprint 2] ปรับ runbook และสถานะก่อน release |
| [#91](https://github.com/PhraewaS/event-system/pull/91) | guluJa | PhraewaS | PhraewaS:APPROVED; PhraewaS:CHANGES_REQUESTED | [Sprint 2] เพิ่มโหมดตรวจ WIF โดยไม่ build หรือ deploy |
| [#92](https://github.com/PhraewaS/event-system/pull/92) | guluJa | PhraewaS | PhraewaS:APPROVED | [Sprint 2] Release โหมดตรวจ WIF โดยไม่ build หรือ deploy |
| [#93](https://github.com/PhraewaS/event-system/pull/93) | guluJa | PhraewaS | PhraewaS:APPROVED; PhraewaS:CHANGES_REQUESTED | [Sprint 2] Specify Cloud SQL credential retirement contract and tests |
| [#94](https://github.com/PhraewaS/event-system/pull/94) | guluJa | PhraewaS | PhraewaS:APPROVED; PhraewaS:CHANGES_REQUESTED | [Sprint 2] Implement Cloud SQL credential retirement and proof validation |
| [#95](https://github.com/PhraewaS/event-system/pull/95) | guluJa | PhraewaS | PhraewaS:APPROVED; PhraewaS:CHANGES_REQUESTED | [Sprint 2] Add read-only cloud configuration checks for F-05A |
| [#96](https://github.com/PhraewaS/event-system/pull/96) | guluJa | PhraewaS | PhraewaS:APPROVED; PhraewaS:CHANGES_REQUESTED | [Sprint 2] เชื่อมการตรวจระบบจริงกับ CP release gate |
| [#97](https://github.com/PhraewaS/event-system/pull/97) | guluJa | PhraewaS | PhraewaS:APPROVED; PhraewaS:CHANGES_REQUESTED | [F-05A · Sprint 2] ปรับ contract และ STS ของ release gate RG-v2 |
| [#98](https://github.com/PhraewaS/event-system/pull/98) | guluJa | PhraewaS | PhraewaS:APPROVED; PhraewaS:CHANGES_REQUESTED | [F-05A · Sprint 2] รองรับ RG-v2 และตรวจ release gate ก่อนเปิด lifecycle |
| [#99](https://github.com/PhraewaS/event-system/pull/99) | guluJa | PhraewaS | PhraewaS:APPROVED; PhraewaS:CHANGES_REQUESTED; PhraewaS:COMMENTED | [Sprint 2] Release CP gate และ RG-v2 |
| [#100](https://github.com/PhraewaS/event-system/pull/100) | guluJa | PhraewaS | PhraewaS:APPROVED; PhraewaS:CHANGES_REQUESTED | [F-05A · Sprint 2] แก้การอ่าน execution reference แบบชื่อสั้น |
| [#101](https://github.com/PhraewaS/event-system/pull/101) | guluJa | PhraewaS | PhraewaS:APPROVED | [Release · Sprint 2] รวมการแก้ execution reference และ RB-14 เข้า main |
| [#102](https://github.com/PhraewaS/event-system/pull/102) | guluJa | guluJa | PhraewaS:APPROVED; PhraewaS:CHANGES_REQUESTED | [F-06 · Sprint 3] Implement organizer check-in and attendance reporting |
| [#103](https://github.com/PhraewaS/event-system/pull/103) | guluJa | PhraewaS | PhraewaS:APPROVED; PhraewaS:COMMENTED | [Release · Sprint 3] Integrate F-06 check-in and attendance reporting |
| [#104](https://github.com/PhraewaS/event-system/pull/104) | guluJa | not merged | none recorded | [Integration] Synchronize accepted main history into sprint2-staging |
| [#105](https://github.com/PhraewaS/event-system/pull/105) | guluJa | PhraewaS | PhraewaS:APPROVED | [Integration] Synchronize main history through staging-based branch |
| [#106](https://github.com/PhraewaS/event-system/pull/106) | guluJa | PhraewaS | PhraewaS:APPROVED; PhraewaS:COMMENTED | [F-05A] Reuse completed database fence for reviewed releases |
| [#107](https://github.com/PhraewaS/event-system/pull/107) | guluJa | PhraewaS | PhraewaS:APPROVED | [Release][F-05A] Reuse completed database fence for reviewed releases |
| [#108](https://github.com/PhraewaS/event-system/pull/108) | guluJa | PhraewaS | PhraewaS:APPROVED | fix(F-05): correct activation postcheck and recovery baselines |
| [#109](https://github.com/PhraewaS/event-system/pull/109) | guluJa | PhraewaS | PhraewaS:APPROVED; PhraewaS:COMMENTED | [Sprint 2 Release] Integrate reviewed activation postcheck correction |
| [#111](https://github.com/PhraewaS/event-system/pull/111) | PhraewaS | guluJa | guluJa:APPROVED; guluJa:COMMENTED | [Final · Baseline] รวมข้อกำหนด สถานะ และแบบระบบปัจจุบันครบ Sprint 1–3 |
| [#113](https://github.com/PhraewaS/event-system/pull/113) | PhraewaS | guluJa | guluJa:APPROVED; guluJa:CHANGES_REQUESTED | [Final · Coverage] เชื่อมข้อกำหนดกับผลทดสอบและหลักฐานตามรุ่นจริง |
| [#115](https://github.com/PhraewaS/event-system/pull/115) | PhraewaS | guluJa | PhraewaS:COMMENTED; guluJa:APPROVED; guluJa:CHANGES_REQUESTED | [Final · Reproduction] คู่มือติดตั้งซ้ำพร้อมหลักฐาน local runtime และข้อจำกัด |
| [#117](https://github.com/PhraewaS/event-system/pull/117) | PhraewaS | guluJa | guluJa:APPROVED | [Final · Candidate QA] ตรวจรุ่น candidate พร้อม UAT retest protocol และ DoD ที่ผูกหลักฐาน |
| [#120](https://github.com/PhraewaS/event-system/pull/120) | PhraewaS | guluJa | guluJa:APPROVED | [PR5] Prepare assessed app release in sprint3-staging with source-bound QA |
| [#122](https://github.com/PhraewaS/event-system/pull/122) | PhraewaS | guluJa | guluJa:APPROVED | [Release] Promote reviewed sprint3-staging 6132b2e to main |
| [#124](https://github.com/PhraewaS/event-system/pull/124) | PhraewaS | guluJa | PhraewaS:COMMENTED; guluJa:APPROVED; guluJa:DISMISSED | [PR6] Bind final tag to dated image/GCP evidence and scoped reuse |
| [#126](https://github.com/PhraewaS/event-system/pull/126) | PhraewaS | guluJa | PhraewaS:COMMENTED; guluJa:APPROVED; guluJa:COMMENTED | [PR7] Compile self-contained final delivery report A–E and appendices |
