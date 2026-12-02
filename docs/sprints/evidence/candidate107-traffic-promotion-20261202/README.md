# Authorized traffic-only promotion — 2 December 2026

ผล traffic-only promotion — PR #107

ดำเนินการตามอนุมัติผู้ใช้ วันที่2ธันวาคม2026
Source: 89d0d065dddfe015c74c001c76da47981ceb4bf1
Revision: gather-00016-wvx100%; tag candidate107 ถูกถอดแล้ว
Image: sha256:37dd0a6285618c9ce0467ce6a0f5e85eae24ac29a587b71df9776e52824dee62
Operation: projects/cpe334-omega-3/locations/asia-southeast1/operations/35c4cf93-0fd5-45c2-b1b2-48075e157c0d — terminal success

ก่อนส่งตรวจ service UID/etag/template/digest/identities/secrets/false flag เทียบรุ่นที่ทดสอบแล้ว จากนั้น PATCH updateMask=traffic ด้วย observed etag เพียงครั้งเดียว. อ่านกลับยืนยัน template+ingress และ migration jobไม่เปลี่ยน ไม่มี revisionใหม่.

GET health/ready/public fixture บนทั้งสอง hostname หลักผ่าน200; DB connected; registered1/remaining3/capacity4ตรงผล acceptanceเดิม. ไม่ทำ publish/book/check-in ซ้ำ.

Corrected metadata reader จาก accepted main89d0d06: readOnly=true, cloudFieldsMatch=true. ข้อ TRAFFIC_NOT_EXCLUSIVE ก่อนpromotionคลี่คลายแล้ว.
Config review hash: sha256:b7f5691efc42d91ff1ae8b3653918af565b0fd9cf67184077a2807b72400ba5d
full-config.json และ full-config.canonical.json คำนวณ hashตรงกับ accepted reader. ตรวจไม่พบ literal credentialsในenvironment export. นี่เป็น supporting configuration snapshot ไม่ใช่ independent currentProof approval; หลักฐานที่ต้องสดยังต้องเก็บในwindowตามcontract.

เว็บหลัก: https://gather-75thi3dqbq-as.a.run.app/events
hostnameอีกชุด: https://gather-297614851283.asia-southeast1.run.app/events
ลิงก์candidate107เดิมถูกถอดตามอนุมัติ ใช้เว็บหลักตั้งแต่นี้.

ยัง lifecycle=false. ไม่มี maintenance/check-only/activation, deploy/migration/seedเพิ่ม, password/membership change, session termination, GitHub variables/WIF/SHA allowlist change.

ขั้นถัดไป: supporting mapping/recovery scope กับ independent reviewer และwindowที่ผู้ใช้อนุมัติ จากนั้น actual current/config reviewและdecision-only check-only. ไม่ถือว่าmetadataผ่านเป็นการอนุมัติactivation และไม่รันgateเองในรอบนี้.


[Download evidence ZIP](Gather-Release107-Traffic-Promotion-2026-12-02.zip)

ZIP SHA256: `824bd45647b5033ca77303b9615ef46729fa4944edfdbcc4192b37ed5586064b`. Run `verify-promotion.py` after extraction for offline integrity/hash checks; it makes no cloud/SQL calls.
