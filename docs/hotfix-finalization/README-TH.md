## อัปเดตหลัง review 14 ธันวาคม 2026

แก้สอง findings ของ PhraewaS ใน PR #129 แล้วตาม [บันทึกการแก้และ regression](review-fixes-20261214.md): ปลด Loading เมื่อ expiry ยกเลิก navigation read และแยก deliberate cross-tab logout จาก session expiry โดยตรวจบัญชีจริงกับเซิร์ฟเวอร์เสมอ

**รุ่นแก้รอบนี้ต่างจาก H ที่ deploy/ใช้ในคลิป** ใน 3 client files และ tests ที่ระบุในบันทึก จึงห้ามใช้คำว่า sourceEquivalent=true กับ H สำหรับหัวใหม่โดยไม่ดูผลเปรียบเทียบจริง `runtime-manifest.json` คง baseline H เดิมไว้ ไม่แก้ hash ให้ดูเหมือนตรงกัน ตัว verifier เดิมยังเป็น baseline comparator และคาดว่าจะรายงาน delta รอบนี้ ไม่ใช่หลักฐานว่าเกิด deploy แล้ว

ตามขอบเขตผู้รับผิดชอบล่าสุด ใช้ independent UAT เดิมตามรุ่นที่รับรองไว้ ไม่ขอทีมภายนอกทดสอบเพิ่ม รอบ hotfix ขอ teammate verification เฉพาะส่วนที่แก้ โดยแยก code/automated/browser-mocked checks จากการลอง UI ของผู้ตรวจจริง ไม่เขียนว่าเป็น independent UAT ใหม่

หัว PR/CI/ผล reviewer ใช้สถานะล่าสุดจาก PR #129; ยังไม่ Approve/merge หรือ deploy ในรอบแก้โค้ดนี้ รายละเอียดแผนก่อน review ด้านล่างเก็บไว้เป็นประวัติและไม่แทนขอบเขตปัจจุบัน

---

# ปิดช่องว่าง hotfix / main และ independent retest โดยใช้คลิปเดิม

จัดเตรียม 14 ธันวาคม 2026 (Asia/Bangkok) - สถานะ PREPARED_FOR_REVIEW, NOT_ACCEPTED
รายงานส่งปัจจุบัน R3 ยังคงเป็นหลักฐานก่อนการรวม hotfix; เอกสารนี้ยังไม่ใช่ผล UAT

## รุ่นและขอบเขต
- main ก่อนรอบนี้ M: d3911aa0c8bb7858a4a42baf118d11f67e4c1159
- เว็บ/คลิป H: 324872803761e8ef2fcdc502d1656364dfc08d64
- revision ตาม receipt เดิม: gather-sn-3248728-p1
- image ตาม receipt เดิม: sha256:327a2c8a05303b5862c7b05aafbe2df24f371d5df1690fe9acb4671536908c87
- เว็บ https://gather-75thi3dqbq-as.a.run.app
- คลิปเดิม https://youtu.be/o4NO_Ko2YMI (ไม่ต้องถ่ายใหม่เพื่อทำงานสองข้อนี้)
- PR นี้นำโค้ดตรง H จำนวน 5 ไฟล์มาวางบน M พร้อมชุดตรวจใหม่ ไม่รวมเอกสารเก่า/รายงานค้างจากอีก 28 commits
- โค้ดแอปและ tests ตรง H; commit ใหม่ของ PR ไม่ใช่ SHA H และไม่ใช่ image build ใหม่
- Manifest ตรวจ 37 Docker build-source inputs และ 128 application/test/config/script inputs; ไม่รับรอง binary reproducibility, config, DB state หรือ independent acceptance จาก hash

## ไฟล์เตรียมส่งเข้า repo
hotfix-main.patch เป็นแพตช์ 11 ไฟล์: client 3 + tests 2 + เอกสาร/แบบผล 6
ปลายทางที่ผู้ใช้อนุญาต: PhraewaS/event-system, branch codex/integrate-session-hotfix, Draft PR -> main
ผู้ใช้อนุญาตให้อัปโหลด สร้าง branch/เปิด Draft PR และรัน CI แล้ว โดยยังไม่ merge หรือ deploy
ดูหมายเลข PR/full head SHA และสถานะ CI ล่าสุดจาก PR ที่แนบเอกสารนี้ ผลเก่าตาม receipt ไม่ใช่ผล CI ของ PR ใหม่
ผู้ตรวจเริ่มได้จาก source H และเว็บเดิม แต่ต้องแนบ PR/head ที่ตรวจจริงเพื่อปิด release chain

## ใครทำส่วนไหน
ผู้จัดทำ: เตรียม branch/PR, manifest, CI, แบบบันทึก และปรับรายงานหลังมีผลจริง
เพื่อนร่วมทีมที่ไม่ได้เขียนแพตช์: code review PR (ต้องอ่านและให้ข้อคิดเห็นจริง)
ทีมภายนอกเดิม เช่น CrustCraft หรือเพื่อนต่างทีม: independent manual retest ตามเคสด้านล่าง (ควรใช้คนเดิมเพื่อเทียบ UAT เก่า)
เจ้าของ repo: รวม PR หลังได้ review/CI ที่ตรง head; ดู integration.md
การ review โค้ดและการ UAT เป็นคนละหลักฐาน เพื่อนร่วมทีม review อย่างเดียวไม่ทดแทน independent UAT

## เตรียมก่อนเริ่ม 5 นาที
1. ผู้ตรวจบันทึกชื่อ/ทีม เวลาเริ่ม เขตเวลา URL อุปกรณ์/browser, PR URL และ full SHA ที่ตรวจ
2. รับบัญชีทดสอบผ่านช่องทางส่วนตัวเดิม: Participant P1/P2 และ Organizer O1 (ถ้ามี O2 ใช้ตรวจ owner เพิ่ม)
3. ใช้ข้อมูลสังเคราะห์ บัญชีตนเอง และกิจกรรมทดสอบเฉพาะ ห้ามใช้ event/registration ที่เป็นหลักฐานเดโมเดิมเป็นเป้าหมายธุรกรรม
4. เปิด Chrome profile เดียวกันสองแท็บ T1/T2 เพื่อทดสอบ cookie ร่วมกัน; Edge/profile อื่นใช้ตรวจการแยกบัญชี
5. Hard refresh ครั้งเดียวก่อนเริ่ม หลังจากนั้นเคสข้ามแท็บต้องตรวจว่า T1 เปลี่ยนได้เองโดยไม่ manual reload
6. กรอก result-template.md และ results.csv จากสิ่งที่เห็นจริง พร้อมไฟล์ภาพตาม ID เคส ปิดข้อมูลลับในภาพ
7. ถ้า URL/revision/asset เปลี่ยน ให้บันทึกรุ่นจริงและระงับข้อสรุปว่าเป็น H จนตรวจ identity ได้ ไม่เดารุ่นจากหน้าตา

## เคสที่ต้องตรวจจริง (ประมาณ 25-40 นาที)
อ่านขั้นตอน/expected ของแต่ละเคสใน results.csv และกรอก actual + status + เวลา + evidence
- UAT-H01: nav/Back/focus ทั้ง Participant และ Organizer; unchanged identity รักษาฟอร์ม
- UAT-H02: P1 ใน T1, เปลี่ยน T2 เป็น O1, กลับ T1 ต้องเป็น O1 และเมนู/ข้อมูลถูกต้อง
- UAT-H03: สลับ O1 -> P1 เช่นเดียวกัน; ไม่มีหน้า organizer ค้าง
- UAT-H04: สลับ P1 -> P2 ซึ่ง role เหมือนกัน; ห้ามมีข้อมูลส่วนตัว P1 ปะปน
- UAT-H05: Logout ที่ T2; T1 กลับมาเป็น anonymous และไม่แสดง private data
- UAT-H06: legitimate forbidden read ยังคงถูกปฏิเสธ; เก็บ HTTP status/error code
- UAT-H07: offline แล้ว navigate ต้องไม่เข้า private route ใหม่ด้วย identity ที่ยืนยันไม่ได้; online แล้วผู้ตรวจเริ่มใหม่เอง
- UAT-H08: จอง/ยกเลิกข้อมูลทดสอบหนึ่งรายการ; focus/switch ไม่ส่งธุรกรรมซ้ำ ตรวจ final state
- UAT-H09: แยก browser profile/cookie context แล้วบัญชีไม่เปลี่ยนตามกัน
- UAT-H10: ตรวจ source/test ของ expiry notice และ late-response fence ตาม CI; ถ้าไม่มี controlled fixture ให้บันทึกว่า inspection + CI เท่านั้น ไม่อ้าง manual expiry

### ตัวอย่างเก็บข้อปฏิเสธ UAT-H06
ล็อกอิน Participant แล้วเปิด DevTools บน origin ของเว็บเท่านั้น GET organizer roster ของกิจกรรมสังเคราะห์ที่ทราบ ID
ใช้ route จริงจาก client API/Network (อย่าเดา endpoint); คัดลอกเฉพาะ method/path/status/error.code
ห้ามส่ง cookie/token/Authorization headers, credential หรือ response ข้อมูลผู้ใช้ในรายงาน
ถ้า status=200 ให้บันทึก FAIL และตรวจว่าทดสอบ route ที่มีข้อจำกัดถูกต้อง ห้ามปรับผลเป็น PASS

### เกณฑ์ผล
PASS = ผู้ตรวจทำและผลตรง expected พร้อมหลักฐาน
FAIL = ผลผิดจาก expected พร้อม reproduction/impact
BLOCKED = ทำไม่ได้ เช่น ไม่มีบัญชี/fixture/URLเข้าถึงไม่ได้ ระบุเหตุ
NOT_RUN = ยังไม่ได้ทำ
INSPECTED = อ่าน source/CI เท่านั้น ไม่ใช่ manual PASS
ห้ามเติม PASS จากผล operator เก่า/การรันของ AI หรือถือว่า GitHub APPROVED เท่ากับ UAT ผ่าน
หากยังมี FAIL/BLOCKED สำคัญ ให้บันทึก issue/แนวทางแก้และ re-test หลังแก้ ไม่เซ็น Accepted เหมารวม

## ให้เพื่อนส่งกลับ
1. results.csv ที่กรอกครบ พร้อมภาพ/บันทึก HTTP ที่ปลอดภัย
2. result-template.md ที่มี full SHA, รุ่นเว็บ/assetที่ยืนยันได้, ขอบเขตและเวลาจริง
3. ผล GitHub code review ที่ตรง PR head; independent reviewer ระบุว่าเป็นคนต่างทีมและทำเคสใดเอง
4. Acceptance decision: ACCEPTED / ACCEPTED_WITH_LIMITATIONS / REJECTED พร้อม known defects และเหตุผล
5. ถ้าตรวจหลักฐาน deploy โดยไม่ได้เปิด Cloud เอง ต้องเขียนว่า inspected deployment receipt ไม่ใช่ live provider verification

## คลิปเดิมและคะแนน
คงลิงก์/วิดีโอเดิม; คำพูด v1.0.0/d3911aa ในคลิปเป็น baseline เก่า รายงานระบุ actual H
หลังรวม main และรับรอง hotfix ต้องเพิ่มตารางเชื่อม H -> PR head -> main merge SHA -> CI -> deployed image โดยใช้ผลจริง
หากไม่มีการเปลี่ยน runtime หลังคลิป ให้คง digest/revisionเดิมและแนบ source-equivalence manifest ไม่อ้างว่า image สร้างจาก merge SHA
หากผู้สอนต้องการ image ที่ build จาก main SHA โดยตรง การเทียบ source อย่างเดียวอาจไม่พอ ต้องวางแผน deploy รุ่น main แล้วเก็บผลใหม่อย่างชัดเจน คลิปเก่ายังคงเป็นเดโมของ H
งานเตรียมยังไม่ทำให้คะแนนเพิ่มอัตโนมัติ; ประมาณหลังปิดสองช่องว่างอย่างมีหลักฐานราว 92-95/100 ก่อนหักเลท ยังขึ้นกับผู้สอนและส่วน E จากคลิปเดิม
