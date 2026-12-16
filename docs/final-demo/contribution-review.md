# การมีส่วนร่วมของสมาชิกและการใช้เครื่องมือ AI

## B3. การมีส่วนร่วมของสมาชิกและการใช้เครื่องมือ AI

ทีมพัฒนา Gather ต่อเนื่องตลอดสามสปรินต์ โดยแบ่งความรับผิดชอบด้านระบบหลัก กฎธุรกิจ การทดสอบ และการส่งมอบ พร้อมใช้ Issue และ Pull Request ติดตามการเปลี่ยนแปลงและการทบทวนงานร่วมกัน ตารางต่อไปนี้สรุปหน้าที่ของสมาชิกและหลักฐานที่เกี่ยวข้อง

| สมาชิก | ความรับผิดชอบและผลงาน | หลักฐานที่เลือก |
| --- | --- | --- |
| **PhraewaS** | พัฒนาระบบหลักของ Sprint 1 ครอบคลุมฐานข้อมูล การยืนยันตัวตนและสิทธิ์ การเผยแพร่และค้นหากิจกรรม การลงทะเบียน และรายชื่อผู้เข้าร่วม เตรียม Docker, CI/CD และการส่งมอบบน GCP รวมทั้งรวบรวมข้อกำหนด ผล QA หลักฐาน release และรายงาน Final พร้อมทบทวนและรวมงาน Sprint 2–3 ของสมาชิกอีกคน | PR #14–21, #28–29, #39–40, #50, #65, #72, #111, #113, #115, #117, #122, #124, #126 |
| **guluJa** | แก้ข้อบกพร่องจาก Lab 6 พัฒนากฎโควต้ารายวัน การยกเลิกและกลับมาลงทะเบียน การปรับความจุ และเครื่องมือตรวจความพร้อม release ใน Sprint 2 พัฒนาการเช็กชื่อและรายงานการเข้าร่วมใน Sprint 3 พร้อมทบทวนงาน Sprint 1, Lab 5 และ Final และตรวจสอบหลักฐาน CI/การส่งมอบ | Issue #76; PR #77–80, #82–84, #87–88, #93–100, #102–103, #106, #108–109; ประวัติ review ใน source inventory |

**การใช้เครื่องมือ AI:** ทีมใช้ Codex ช่วยวิเคราะห์ข้อกำหนด พัฒนาและปรับปรุงโค้ดกับชุดทดสอบ ตรวจสอบผล CI และเรียบเรียงเอกสาร ผลงานได้รับการตรวจสอบกับข้อกำหนด ผลทดสอบ และการทบทวนของสมาชิกอีกคนตามประวัติ Issue/PR โดยทีมรับผิดชอบความถูกต้องของงานและการนำเสนอ ผล UAT อิสระระบุผู้ทดสอบและรุ่นตามรายงานของทีม CrustCraft

## สถานะคำยืนยันส่วนบุคคล

[guluJa ยืนยันส่วนของตนเองแล้ว](https://github.com/PhraewaS/event-system/pull/128#issuecomment-7668655938) เมื่อ 13 ธันวาคม 2026 เวลา 15:04:32 Asia/Bangkok: contribution และการใช้ Codex ใน B3 ตรงกับงานจริง โดยอ้างชุดข้อความที่ไม่เปลี่ยนระหว่าง 208441b และ 8e9806c ใช้ฉบับย่อในรายงานได้ ไม่ต้องกลับไปกรอกแบบเดิม

PhraewaS ยืนยันโดยตรงในแชทวันที่ 13 ธันวาคม 2026 ว่า contribution/AI-use ส่วนของตนเองใน B3 ตรงกับงานจริง พร้อมระบุว่ายังไม่รับรองรายงาน Final ทั้งฉบับ บันทึกแหล่งเป็น DIRECT_USER_CHAT_STATEMENT ไม่สร้าง GitHub comment/review หรือ URL สมมติแทนคำยืนยันนี้

**ทั้งสองคนยืนยัน B3 ของตัวเองแล้ว** จึงไม่ต้องขอยืนยันข้อความเดิมซ้ำ ชุดเตรียม/isolated preview หัว0bba0db ได้รับ [รีวิวตามscopeแล้ว](https://github.com/PhraewaS/event-system/pull/128#pullrequestreview-6318882036) ส่วน human final report sign-off, วิดีโอและผลปฏิบัติการที่ยังขาดยังแยก pending ดู [structured receipt](human-confirmation.json) สำหรับขอบเขตและคำตัดสินข้อจำกัด B3 ข้างต้นคงข้อความเดิม ไม่คัดบทสนทนาทั้งชุดลงรายงาน

## หลักฐานประกอบใน repository

ส่วนนี้ใช้ตรวจย้อนกลับประกอบตารางข้างต้น ให้ใช้เฉพาะตารางผลงานและย่อหน้า AI-use ใน Part B ของ PDF ไม่คัดลอกบันทึกการเตรียมงาน รายการ PR ทั้งหมด หรือข้อความรอยืนยันลงในย่อหน้า contribution ของรายงาน

- [Source inventory](contribution-evidence.json) บันทึก 84 PR ก่อน PR8, 141 formal reviews และ 274 commits ที่เข้าถึงได้จาก accepted staging ca6d988 เป็น snapshot เดิม ไม่รวม PR #128
- ข้อมูลระบุบัญชีผู้เปิด PR ผู้ review และผู้ merge ตามหลักฐาน ไม่ใช้จำนวนงานแทนสัดส่วนแรงงาน และไม่ถือว่าผู้เปิด PR พิมพ์ทุกบรรทัดเอง
- PhraewaS: 53 authored / 33 reviewed / 35 merged PRs; guluJa: 31 authored / 48 reviewed / 44 merged PRs Formal reviews รวม COMMENTED/DISMISSED จึงต้องดูสถานะและ reviewed commit เมื่ออ้าง approval
- Commit attribution: PhraewaS 130, guluJa 43, UNMAPPED 99, poom2548 1 และ meebotsompurin-stack 1 รวม merge commits ไม่ใช่การประเมินเวลา แรงงาน หรือผู้เขียนโค้ดรายบรรทัด
- ข้อความ AI-use ระบุขอบเขตการใช้เครื่องมือตามงานและหลักฐานที่ตรวจ ไม่เพิ่มเครื่องมืออื่น เปอร์เซ็นต์ หรือการทดสอบด้วยมือที่ไม่มีหลักฐาน และไม่เปลี่ยน assistant-assisted verification เป็น independent UAT
- ตารางสรุปหน้าที่เชื่อมกับหลักฐาน Issue/PR ส่วนผลปฏิบัติการ วิดีโอ และ final report sign-off ใช้หลักฐานแยกตามหัวข้อที่เกี่ยวข้อง
- หลักฐานเพิ่มเติม: [Issue #118 image-binding review](https://github.com/PhraewaS/event-system/issues/118#issuecomment-7651277803) และ [PR #128 preparation review](https://github.com/PhraewaS/event-system/pull/128#pullrequestreview-6314187641)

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
