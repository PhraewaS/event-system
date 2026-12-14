## ขอบเขตหลัง review 14 ธันวาคม 2026

รอบนี้เป็นการแก้ code review ใน PR #129 เดิมและรัน CI เท่านั้น ยังไม่ merge/deploy หรือเปลี่ยนฐานข้อมูลจริง
- ใช้ independent UAT เดิมตาม scope เดิม; การตรวจ hotfix เป็น teammate verification ไม่ขอ external UAT เพิ่มจากรอบนี้
- หัวแก้ใหม่ต่างจาก deployed H ตาม [review-fixes-20261214.md](review-fixes-20261214.md) จึงต้องแยก candidate CI/ผลแก้กับ image/คลิป H เดิม ห้ามอ้าง source equality หรือ post-deploy PASS ของโค้ดใหม่
- `verify_release.py` เปรียบเทียบกับ immutable H; เมื่อมี delta ต้องเก็บผลจริงพร้อมเหตุผลและผล review/test ไม่เปลี่ยน manifest ให้เท่ากันหรือแปล mismatch ว่า deploy แล้ว
- ผล merged main/main CI และการเปลี่ยน runtime ยังไม่เกิดขึ้นจากรอบนี้ หากต้อง deploy โค้ดแก้จริงให้ขออนุมัติแยก

รายการ numbered ด้านล่างคือแผนก่อน review; ข้อ external retest และเงื่อนไข sourceEquivalent=true ถูกแทนด้วยขอบเขตข้างต้น ไม่ใช่งานให้ทำซ้ำ

---

# ขั้นตอนรวม main และอัปเดตรายงาน

สถานะ: PREPARED - ยังไม่ได้ merge หรือสร้างผล acceptance

0. ผู้ใช้อนุญาตให้อัปโหลดไป branch codex/integrate-session-hotfix บน M และเปิด Draft PR -> main พร้อมรัน CI แล้ว ยังไม่อนุญาต merge/deploy; ดูสถานะจริงจาก PR ที่แนบเอกสารนี้
1. เปิด PR ที่แนบชุดนี้ ตรวจฐาน main และ full head SHA
2. ให้เพื่อนร่วมทีมอ่าน 3 client files + 2 tests; ตรวจว่าไม่มี backend/session lifetime/business rule changes และไม่มี auto replay mutation
3. รอ CI ของ PR head ปัจจุบัน SUCCESS ทั้ง test-and-docker/build-and-test; อ่าน test counts จริง ไม่คัดลอก counts ของ H เป็นผลใหม่
4. ให้ผู้ตรวจต่างทีมทำ independent retest ตาม README และกรอกแบบผลจริง หาก FAIL/BLOCKED ห้ามรับรองครบ
5. บันทึก review/acceptance URLs และ SHA ที่ตรวจ หาก push เพิ่มจน head เปลี่ยน ให้ตรวจผลกระทบและ review/test ส่วนเปลี่ยน
6. เจ้าของ repoกด Ready for review เมื่อพร้อม และ merge ผ่าน PR ตาม protection ปกติ ห้าม force push main/bypass reviews
   เลือกวิธี merge ตาม policy repo; เก็บ exact main SHA หลัง merge
7. ตรวจ CI ของ main SHA ใหม่ให้ SUCCESS พร้อม execution counts/date; PR merge check ไม่ใช่ main build
8. รัน verifier โดยใช้ main SHA จริง:
   python docs/hotfix-finalization/verify_release.py --ref FULL_MAIN_SHA
   ต้องได้ sourceEquivalent=true และ 0 mismatches จึงใช้ source-level equivalence กับ H ได้
9. ตรวจว่า URL ที่ผู้ตรวจใช้งานยังตรงรุ่น/assetที่มี receipt อยู่ หาก live verification ยังไม่ได้ทำให้ระบุ pending
   Deploy demo workflow ตอนเตรียมเป็น disabled_manually; การ merge PR นี้ไม่เปิด workflowหรือยืนยัน deploy อัตโนมัติ
   ไม่จำเป็นต้องสร้าง revision ใหม่เพียงเพื่อให้มีชื่อ SHA ใหม่ หากเกณฑ์ยอมรับ source equivalence แต่ต้องบอกชื่อ image/sourceจริง
   ถ้าผู้สอนต้องการ deployed image ที่สร้างจาก main SHA โดยตรง ต้องทำ release/deploy ที่ได้รับอนุญาตแยก พร้อม pre/post checks
10. ปรับรายงาน R3 cover/หน้า12/17/18 และ187-196 ให้ตรงผลใหม่:
   - เพิ่ม PR/reviewer/head/merge/main CI + manifest hash และยังแยก video H / main SHA / image source H
   - D04: automated/operator PASS + independent retest actual status; ระบุ tester/date/environment/เคส/defects
   - DoD เปลี่ยนเป็น PASS เฉพาะข้อที่มีหลักฐานจริง เก็บข้อจำกัดที่ยังเหลือ
   - คง UAT เก่า/ผลCIเก่าเป็นประวัติ ไม่แก้วันหรือชื่อผู้ตรวจย้อนหลัง
   - เพิ่มผล independent retest ฉบับจริงใน PDF และปรับ index/page map; render ตรวจหน้าที่เปลี่ยน
11. ส่งฉบับใหม่โดยระบุการแก้หลังdeadlineและเวลาส่งจริง; เกณฑ์ที่มีไม่ระบุสูตรหักเลท

PR นี้จัดเตรียมเพื่อ review; ไม่ใช่ independent acceptance และไม่ทดแทนงานตรวจของเพื่อน
ไม่ต้องให้เพื่อนอนุมัติรายงานทั้งฉบับเป็นเงื่อนไขเพิ่ม: ขอ code review และ UAT เฉพาะส่วนที่เปลี่ยน/ได้รับผลกระทบ
