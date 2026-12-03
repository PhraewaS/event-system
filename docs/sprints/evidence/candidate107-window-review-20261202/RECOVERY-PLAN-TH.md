# Recovery scope และการตรวจ migration004

ปรับตาม [PhraewaS review วันที่ 3 ธันวาคม 2026](https://github.com/PhraewaS/event-system/issues/8#issuecomment-7367667475). เป็นแผนเตรียม ไม่ใช่คำสั่งกู้คืนหรืออนุมัติเริ่ม window.

## ผู้รับผิดชอบ

| หน้าที่ | ผู้รับผิดชอบ | ขอบเขต |
| --- | --- | --- |
| ตัดสินใจหยุดงาน ยอมรับ downtime/ความเสี่ยง และอนุมัติกู้คืนฐานข้อมูล | **guluJa — ผู้ใช้/ผู้รับผิดชอบหลัก** | ต้องอนุมัติ recovery target, backup, ขอบเขตข้อมูลและผลกระทบแยกก่อน restore จริง |
| ควบคุมการดำเนินการและเก็บ/reconcile ข้อมูลหลัง backup | **guluJa** | ควบคุมช่องทางของตน เก็บหลักฐาน/ข้อมูลที่ได้รับอนุญาต ตรวจ diff และตัดสินใจรายการที่จะคืน; agent ช่วยดำเนินการได้ภายในคำอนุมัติ |
| Independent review ของหลักฐานและผลตรวจ | **PhraewaS** | ตรวจ source/body/hash/ผลกระทบตามจริง; supporting review ไม่ใช่การอนุมัติ restore หรือ current proof แทนผู้ใช้ |

การระบุหน้าที่ตาม work allocation ไม่ใช่การประกาศว่ารับความเสี่ยงหรือมี IAM restore permission ครบแล้ว. สิทธิ์และขอบเขตการดำเนินการจริงต้องพร้อมเมื่อมีเหตุจำเป็น; ไม่เปลี่ยนสิทธิ์ในรอบนี้.

## Backup ที่เลือก

- Project `cpe334-omega-3`, instance `gather-pg`, backup **`1796180400000`**.
- Last recorded metadata: SUCCESSFUL, automated snapshot, PostgreSQL17; จบ **2 ธันวาคม 2026 เวลา10:36:15น. (UTC+7)**. อ้าง `backup-preparation-readback.json` ในแพ็กเกจเตรียมเดิม; ตรวจ availability อีกครั้งใน approved window โดยไม่สร้าง backup ใหม่โดยปริยาย.
- Snapshot อยู่ก่อน migration004 และข้อมูล candidate ที่สร้างภายหลัง จึงไม่รับรองว่ามีข้อมูลล่าสุดครบ ไม่อ้าง tested restore/PITR หรือ zero loss.

## เมื่อ window/check-only ไม่ผ่าน

หยุดก่อน activation คง lifecycle=false และติดตาม operation เดิมให้ทราบผล. คืน ingress ALL เฉพาะเมื่ออยู่ใน paired authorization และยืนยัน UID/config/false flag/operation state ปลอดภัย. Check-only ไม่ถือ write barrierและไม่แก้ข้อมูล จึงไม่เริ่ม DB restore/reset/seed หรือย้อนไฟล์ migration เพียงเพราะ check-only ถูกบล็อก.

## หากจำเป็นต้องกู้คืนฐานข้อมูลจริงในภายหลัง

1. guluJa ตัดสินใจและอนุมัติแยก โดยระบุ backup1796180400000, recovery target, downtime และข้อมูลหลัง backup ที่เสี่ยง. การ restore จะทับข้อมูลปลายทางตาม [เอกสาร Cloud SQL PostgreSQL](https://docs.cloud.google.com/sql/docs/postgres/backup-recovery/restoring); พิจารณาพื้นที่กู้คืนแยกก่อนอนุมัติทับระบบหลัก. ยังไม่สร้าง instance/restore/export ในชุดเตรียมนี้.
2. ก่อน restore เก็บข้อมูลหลัง backup ที่ได้รับอนุญาตอย่างครบขอบเขต ณ จุดหยุดเขียนจริง พร้อม counts/IDs/status/timestamps/attendance และ hashes. จัดเก็บข้อมูลเต็มในพื้นที่ส่วนตัวที่ได้รับอนุญาต ไม่โพสต์ credentials, session data, password hashes หรือข้อมูลส่วนบุคคลลง GitHub. หลักฐานที่มีเพียง IDs/counts/hashes และ HTTP logs ไม่ใช่ logical backup และไม่รับรองการสร้างข้อมูลกลับได้ครบ.
3. guluJa ดูแล reconciliation ของ events/registrations และความสัมพันธ์ users: preserve IDs, ACTIVE/CANCELLED state, registration/cancellation/attendance times และ actor. จัดทำรายการ missing/changed/conflict ให้ผู้ใช้ตัดสินใจ ไม่สร้างข้อมูลที่ไม่มีต้นทางหรือแปลง CANCELLED เป็น ACTIVE เพื่อรองรับโค้ดเก่า. ข้อมูลที่ไม่สามารถกู้ได้ต้องบันทึกตามจริงก่อนยอมรับ recovery.
4. ตรวจ ledger/roles/identities/secret references ของ target ที่กู้จริง ไม่สมมติว่าทุกอย่างเหมือนเดิม. ถ้าขาด004 ให้ใช้ migratorของ source `89d0d065dddfe015c74c001c76da47981ceb4bf1` เฉพาะใน recovery authorization; ไม่ seed/reset ไม่ย้อน migration ไม่คืน credentials เดิม และไม่รัน004ซ้ำหาก ledger/checksumตรงแล้ว.
5. ก่อนเปิดใช้งาน ตรวจตาม `POST004-VERIFY.READONLY.sql` และเก็บ baselineก่อน/หลังการ reapply004 ใน recovered target. คืนเฉพาะข้อมูลหลัง backupที่ตรวจทาน/อนุมัติแล้ว แล้วตรวจ referential/state integrity และ selected fixture IDs/counts/report ให้ตรงข้อมูลที่ตัดสินใจยอมรับ. ยังไม่อนุมาน current-proof PASS หรือ activation approval จากการ restore สำเร็จ.

## วิธีตรวจหลัง004และหลักฐานที่มีแล้ว

**การ upgrade ระบบจริงวันที่2ธันวาคมทำสำเร็จแล้ว ไม่ต้องรันซ้ำตอนเตรียมนี้:** execution `gather-migrate-xl2kr` สำเร็จ, ledger001–004 checksumตรง source, attendance columnsครบ และ hashes ของคอลัมน์เดิมใน users/events/registrationsก่อน–หลังตรงกัน. [หลักฐาน source/image/migration และ candidate](https://github.com/PhraewaS/event-system/issues/8#issuecomment-7347342547), [owner/Participant/SQL completion](https://github.com/PhraewaS/event-system/issues/8#issuecomment-7347893055).

SQL ที่แนบเป็น SELECT-only recipe สำหรับตรวจหลัง recovery/reapply ที่ได้รับอนุมัติในอนาคต:

- Ledger001–004 มีครบและ checksumตรง actual deployed source bytes; ไม่พบ migrationที่ไม่คาดหมาย.
- คอลัมน์ใหม่ถูกชนิด/nullable และ FK/check constraints validated; จำนวนคู่ attendanceที่ผิดหรือ checked-in/CANCELLED ขัดกันเป็น0.
- เทียบ counts/hash ของคอลัมน์เดิมก่อน–หลัง004ใน recovered databaseเดียวกัน ไม่เทียบ snapshotคนละเวลาแล้วอ้างว่าไม่เปลี่ยน.
- ก่อนเปิดระบบ ตรวจ post-backup reconciliation และ fixture IDs ที่ต้องคงอยู่. ข้อมูลที่สร้างหลัง backupอาจยังไม่อยู่จนกว่าจะคืนอย่างได้รับอนุมัติ จึงไม่ใช้การหายไปนั้นเป็นเหตุให้ insert/seedอัตโนมัติ.

แผนนี้ไม่รวม maintenance/check-only/activation/DB restore/SQL writes หรือ password/session operations ใดที่ได้รับอนุมัติแล้ว. Windowและactual hash reviewยังต้องขออนุมัติตามขั้นตอนเดิม; คง Issue #8 เปิดจน cancel/reactivateบน GCPครบ.
