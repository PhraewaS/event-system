# HISTORY-RECEIPTS - selected original process evidence

These authenticated GitHub review bodies are source records, not new claims about undisclosed work.

## PR28 - [Sprint 1 Fix] Await completed browser account switch before roster checks

{
  "number": 28,
  "title": "[Sprint 1 Fix] Await completed browser account switch before roster checks",
  "html_url": "https://github.com/PhraewaS/event-system/pull/28",
  "state": "closed",
  "merged": true,
  "merged_at": "2026-11-10T13:35:36Z",
  "merge_commit_sha": "6db75f1544dd648b1818bbcf876f2b9b3daf9490",
  "author": "PhraewaS",
  "head": "a4df49fb926edaca200c535fb3e22145a650e254",
  "branch": "fix/browser-auth-synchronization-27",
  "base": "sprint1-staging",
  "mergedBy": "guluJa"
}

## PR29 - [Sprint 1 Release] Integrate reviewed browser account-switch fix into main

{
  "number": 29,
  "title": "[Sprint 1 Release] Integrate reviewed browser account-switch fix into main",
  "html_url": "https://github.com/PhraewaS/event-system/pull/29",
  "state": "closed",
  "merged": true,
  "merged_at": "2026-11-10T13:55:53Z",
  "merge_commit_sha": "7532716bbe96b8d7d9cea33b3b063ba16bf746d2",
  "author": "PhraewaS",
  "head": "6db75f1544dd648b1818bbcf876f2b9b3daf9490",
  "branch": "sprint1-staging",
  "base": "main",
  "mergedBy": "guluJa"
}

## PR102 - [F-06 · Sprint 3] Implement organizer check-in and attendance reporting

{
  "number": 102,
  "title": "[F-06 · Sprint 3] Implement organizer check-in and attendance reporting",
  "html_url": "https://github.com/PhraewaS/event-system/pull/102",
  "state": "closed",
  "merged": true,
  "merged_at": "2026-12-01T12:18:32Z",
  "merge_commit_sha": "3ce5bac2f3691f3ecf39d2d793c9a10e61f45329",
  "author": "guluJa",
  "head": "13466c845f8f40109c85a8432ce2e9f64cca7a13",
  "branch": "codex/sprint3-attendance",
  "base": "sprint2-staging",
  "mergedBy": "guluJa"
}

## PR103 - [Release · Sprint 3] Integrate F-06 check-in and attendance reporting

{
  "number": 103,
  "title": "[Release · Sprint 3] Integrate F-06 check-in and attendance reporting",
  "html_url": "https://github.com/PhraewaS/event-system/pull/103",
  "state": "closed",
  "merged": true,
  "merged_at": "2026-12-01T13:17:50Z",
  "merge_commit_sha": "ef8f71becd5e211b978a09cec7a188a46e1433b3",
  "author": "guluJa",
  "head": "e3d32fb041de0320364eb2e7f0dd59b5f40f584c",
  "branch": "sprint2-staging",
  "base": "main",
  "mergedBy": "PhraewaS"
}

## Review 5842541718 on PR28

Author guluJa;state COMMENTED;commit a4df49fb926edaca200c535fb3e22145a650e254;submitted 2026-11-10T13:22:52Z;source https://github.com/PhraewaS/event-system/pull/28#pullrequestreview-5842541718

ตรวจ PR #28 ที่ commit a4df49f แล้วค่ะ เทียบกับ trace ของ main รอบที่ล้มเหลว พบว่ามีการเปิดหน้า Login ต่อก่อน Logout เสร็จ และ Login ครั้งถัดไปตอบ 403 สอดคล้องกับสาเหตุที่อธิบายไว้ค่ะ  

การแก้ครั้งนี้รอ Logout 204 ตรวจว่าหน้าจอออกจากระบบแล้วและ /api/auth/me ตอบ 401 ก่อนสลับบัญชี ส่วน Login ตรวจทั้งสถานะ 200 อีเมลของบัญชีที่ต้องการ และหน้าปลายทาง จึงป้องกันการใช้ปุ่ม Sign out ของบัญชีเดิมเป็นหลักฐานว่าเข้าใช้บัญชีใหม่สำเร็จค่ะ  

ตรวจ diff แล้วเงื่อนไขผู้จองสำเร็จ ผู้จองไม่สำเร็จ ข้อมูลในฐานข้อมูล และรายชื่อของผู้จัดยังอยู่ครบ ไม่มีการเพิ่ม Timeout หรือ Retry ส่วน CI ของ commit นี้ผ่าน Build, 43 tests, 12 Browser cases, Compose config และ Docker image build แล้วค่ะ ไม่พบประเด็นที่ต้องแก้เพิ่มเติมค่ะ

## Review 5842710053 on PR28

Author guluJa;state APPROVED;commit a4df49fb926edaca200c535fb3e22145a650e254;submitted 2026-11-10T13:35:22Z;source https://github.com/PhraewaS/event-system/pull/28#pullrequestreview-5842710053

ขอบคุณที่ยืนยันค่ะ ตรวจแล้ว revision ยังเป็น a4df49f และ CI ผ่าน ประเด็นการรอ Logout และตรวจบัญชีที่ Login ใหม่ครบตามที่ตรวจไว้ โดยคง assertions, Timeout และ Retry เดิมไว้ 

## Review 6130924996 on PR102

Author PhraewaS;state CHANGES_REQUESTED;commit 1da5ac09ed10a44a15cfba23387eb8e31dcc0f05;submitted 2026-12-01T12:05:09Z;source https://github.com/PhraewaS/event-system/pull/102#pullrequestreview-6130924996

ขอบคุณที่ทำ F-06 และเก็บหลักฐานให้นะคะ CI ผ่านครบแล้วค่ะ เหลือฝากแก้สองจุดก่อน Approve นะคะ ขอให้เทียบเวลาเริ่มงานใน PostgreSQL โดยตรง แล้วเพิ่มเทสต์ก่อนเริ่มกับตรงเวลาเริ่มค่ะ อีกจุดฝากทดสอบอัปเกรดจาก 003 ที่มีข้อมูลอยู่แล้วไป 004 จริง ๆ ให้เห็นว่าข้อมูลเดิมยังครบ ช่อง attendance เป็น NULL และ FK กัน actor ที่ไม่มีจริงได้ค่ะ


## Review 6131090361 on PR102

Author PhraewaS;state APPROVED;commit 13466c845f8f40109c85a8432ce2e9f64cca7a13;submitted 2026-12-01T12:16:50Z;source https://github.com/PhraewaS/event-system/pull/102#pullrequestreview-6131090361

ขอบคุณที่แก้และเพิ่มเทสต์ให้นะคะ ตรวจ 13466c8 แล้วครบทั้งเรื่องเวลาเริ่มเช็กอินกับการอัปเกรดจาก 003 ไป 004 ค่ะ CI รอบล่าสุดก็ผ่านครบแล้ว รอบนี้ Approve นะคะ ฝากเก็บผลทดสอบบน GCP ต่อใน Issue #9 ค่ะ

## Review 6131867009 on PR103

Author PhraewaS;state COMMENTED;commit e3d32fb041de0320364eb2e7f0dd59b5f40f584c;submitted 2026-12-01T13:08:53Z;source https://github.com/PhraewaS/event-system/pull/103#pullrequestreview-6131867009

ขอบคุณที่รวมงาน F-06 ให้นะคะ ตรวจหัว e3d32fb แล้ว โค้ดตรงกับที่ Approve ใน #102 และ CI หลังรวม #105 ผ่านทั้ง staging กับ #103 แล้วค่ะ ฝากอัปเดต SHA กับลิงก์ CI ในคำอธิบาย PR ให้เป็นรอบล่าสุดนะคะ พอเปลี่ยนเป็น Ready แล้วค่อยกด Approve ค่ะ ก่อน merge เข้า main ฝากเช็กอีกครั้งว่า Deploy demo ยังพักอยู่และไม่มี run ค้างนะคะ

## Review 6131999479 on PR103

Author PhraewaS;state APPROVED;commit e3d32fb041de0320364eb2e7f0dd59b5f40f584c;submitted 2026-12-01T13:17:36Z;source https://github.com/PhraewaS/event-system/pull/103#pullrequestreview-6131999479

ขอบคุณที่อัปเดตให้นะคะ ตรวจหัว e3d32fb แล้ว โค้ดตรงกับที่รีวิวใน #102 และ CI ล่าสุดผ่านทั้ง staging กับ release ค่ะ รอบนี้ Approve สำหรับรวมโค้ดเข้า main นะคะ ก่อนกด merge ฝากเช็กว่า Deploy demo ยังพักอยู่และไม่มี run ใหม่หรือค้างอีกครั้งค่ะ ผลทดสอบบน GCP ฝากเก็บต่อใน #8 กับ #9 หลังได้รับอนุมัติให้ deploy นะคะ