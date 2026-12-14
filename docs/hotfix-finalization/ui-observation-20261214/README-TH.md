# Gather — ผลตรวจ UI สองกรณี

Source: b7e877df03e3e2dcde2f9f6c64a3df7b50ae3452  
วันที่ 14 ธันวาคม 2026 เวลา 23:11–23:14 น. (UTC+7)  
วิธี: ผู้ช่วย Codex ควบคุม Chromium browser ผ่าน UI ของ built client กับ mock API ในเครื่อง

| กรณี | ผลที่เห็นจริง | ภาพ |
| --- | --- | --- |
| UI-01: private401 ระหว่าง navigation | Loading หาย มี expiry notice/หน้า signed out; ปล่อย response เก่าแล้วบัญชีเดิมไม่กลับมา | case1-after401.jpg, case1-after-old-response.jpg |
| UI-02: logout อีกแท็บ | กด Sign out ที่ B ครั้งเดียว; A ล้างรายการส่วนตัว ไม่ต้อง refresh ไม่มี expiry notice ผิดเหตุหรือ Loading ค้าง | case2-after-logout.jpg |

ไฟล์ ui-observation.json มี full SHA, เวลา, browser/ขนาดภาพแต่ละจุด, mock HTTP trail, attempt IDs และ SHA256 ของภาพครบ ตรวจ ZIP 14 hashes และ source inputs 12 รายการตรง Git b7e877d

ภาพหลัง401และหลังปล่อย response เก่ามี bytes เหมือนกัน เพราะหน้าจอยังคง signed out ตาม expected แต่เป็นการ capture คนละจุดในลำดับการกด ใช้ mock trail/attempt เดียวกันยืนยันลำดับ 401 ก่อน late identity200 ไม่อ้างว่าภาพเหมือนกันเพียงอย่างเดียวพิสูจน์การปล่อย response

ผลสองกรณีคือ PASS_OBSERVED โดยผู้ช่วยผ่าน UI ไม่ใช่ human sign-off, production test หรือ independent UAT ใหม่ ไม่ลงชื่อแทนสมาชิกและไม่เปลี่ยนผล UAT เดิม หลักฐานหมด scope ที่ local built client/mock API บน desktop in-app browser (ภาพกรณี1 1280×720; ภาพกรณี2 657×598; ไม่ได้วัด CSS viewport และไม่ใช่ mobile emulation) ไม่มี Cloud/DB/business writes, Approve, merge หรือ deploy

แบบฟอร์มของชุดทดสอบสงวนช่องรับรองให้คนตรวจ จึงไม่ได้ลงนาม human attestation ใช้ JSON ผลของผู้ช่วยในชุดนี้เป็น supporting evidence แทนการอ้างว่ามนุษย์ทำแล้ว

## ขั้นต่อไปที่ยังต้องเกิดจริง
1. PhraewaS ตรวจรับสอง code findings บน b7e877d และพิจารณาหลักฐานนี้ตามวิธีที่เปิดเผย ไม่ให้ CI/ผู้ช่วยลงนามแทน
2. หลัง reviewer ยอมรับและมีคำอนุมัติ integration จึงรวม PR129 ตามกฎ repository และเก็บ main SHA/CI จริง
3. โค้ดแก้ยังไม่อยู่บนเว็บ H เดิม หากจะส่งรุ่นแก้เป็น Final ต้อง build/push/deploy จาก main ที่อนุมัติ พร้อม PRE/POST/persistence และระบุ image/revision จริง การ deploy ต้องได้รับอนุมัติแยก
4. เติมรายงาน Final ด้วยผล review/main/deployment ที่เกิดจริง คงคลิปเดิมเป็นเดโมของ H ไม่อ้างว่าคลิปถ่ายจากโค้ดแก้ใหม่ แล้วรวมรายงานใน PR128/ปิด Issue ส่งมอบตามเงื่อนไข

ไม่ต้องรัน DB fence, UAT เดิม หรือขอ external UAT ทั้งชุดใหม่ และไม่กำหนดให้ทำซ้ำเพียงเพราะบันทึกเอกสารเพิ่ม
