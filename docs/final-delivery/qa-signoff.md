# QA-SIGNOFF - independent report and scoped reviewer acceptance

These are original dated report/acceptance comments, preserved verbatim. Requests to keep Issue116 open refer to their capture phase; later scoped completion/closure is separate. This report accepts only the documented local-UAT scope and retains all R2/R5.2/R6/report-attribution and cloud/Compose limits.


## Original comment 7559373977 by meebotsompurin-stack

## Independent UAT Final Report & Sign-Off (`R1`–`R6`) — Team TH-035 (CrustCraft)

### 1. Metadata & Environment Disclosure
- **UAT Team & Independent Testers:** Group **TH-035 (CrustCraft)** — Purin Mebotsom (`67070507214`, `@meebotsompurin-stack`) and Saksorn Buranatananun (`67070507208`, `@poom2548`)
- **Execution Window (UTC+7):** `09 Dec 2026 23:39 UTC+7` – `10 Dec 2026 00:00 UTC+7` (real wall-clock waits verified with zero clock/DB modification: 10-min cutoff `23:49:16 UTC+7`, 20-min event start `23:59:17 UTC+7`)
- **Human Review & Sign-Off Time (UTC+7):** `10 Dec 2026 00:07 UTC+7`
- **Assessed Version:** Product commit `f9f824f8af4247cb4dd2fe4d38c9b199b905779e` (fresh detached clone; UAT kit `Gather-UAT-six-sets-f9f824f.zip` SHA256 verified `ed08fa312a67992cff2d6080fac966a6c58815535897b531af007eb98267d484`)
- **Fixture Prefixes:** `main`: `UAT-2026-12-09-f59a4f` | `boundaries`: `UAT-2026-12-09-bf9814` | `attendance`: `UAT-2026-12-09-098513`
- **Environment:** Isolated local runtime on Windows + Node `v24.14.0` (`http://127.0.0.1:3186`, `NODE_ENV=development`, `REGISTRATION_LIFECYCLE_WRITES_ENABLED=true`) + isolated Docker `postgres:17-alpine` (`PostgreSQL 17.12`, container `gather-uat-pg17` bound exclusively to `127.0.0.1:55476`, DB `pr4_repro_uat_dev`; noted transparently as Docker PG17 due to no native PG17 binary / `pwsh` on host).
- **Execution Method Disclosure:** Isolated multi-context Playwright Chromium execution (`O1`, `O2`, `P1`, `P2`, `V` in separate contexts) + API and DB readback verification (`prepare-fixtures.mjs inspect`), followed by human visual inspection and approval of all **30 redacted PNG screenshots** by Team `TH-035`.

---

### 2. Execution & Evidence Summary (`R1`–`R6`)

| Set | Mapped Cases | Result | Verified Actual Observations (IDs, HTTP Codes, Timestamps & Counts) | Redacted Evidence (30 PNGs) |
| --- | --- | --- | --- | --- |
| **R1** | `CQA11 / 01` | **PASS** | `23:43 UTC+7`: P1 quota on `2026-12-19` started `0/2`; reserved `R1-A` (`9453985a...` → `201`, reg `2e91f4a2...`) & `R1-B` (`35b4da71...` → `201`, reg `001aeb17...`); `R1-C` (`88fe1a33...`) UI blocked at `2/2` & direct API returned `409 DAILY_REGISTRATION_LIMIT` (`0` rows); P1 reserved `R1-next-day` (`cd21eab7...` → `201`, reg `4b865385...`); P2 reserved `R1-C` (`201`, reg `03df03e4...`). DB readback confirmed `active=1` on all 4 events. | `R1-quota/` (**5 PNGs**: `R1-S01-E01`..`R1-S03-E02`) |
| **R2** | `CQA12 / 05 / 09 / 19` (+`06/17/18/20`) | **PASS** | `23:43 UTC+7`: P1 reserved `R2-lifecycle` (`52216047...` → `201`, reg `4e4e5bf9...`, `createdAt=16:43:02.615Z`) → cancelled `200` (quota restored `0/2`) → fresh re-login persisted `CANCELLED` (`P2` `404`, `V` `401`) → reactivated `200` preserving exact `id` & `createdAt` (`16:43:02.615Z`); ACTIVE dup `409 DUPLICATE_REGISTRATION`; simultaneous same-user race on `R2-duplicate-race` (`bf9b107e...`) returned one `201` (`e4b16b9c...`) + one `409`; cancel denials (`O1 403`, `P2 404`, invalid CSRF `403`, bad UUID `400`) wrote nothing. **Post-cutoff (`23:50:12 UTC+7`, after `23:49:16`):** cancel on `R2-cancel-cutoff` (`2d63638c...`, reg `1416c705...`) returned `409 CANCELLATION_CLOSED`; remained `ACTIVE`. | `R2-lifecycle/` (**5 PNGs**: `R2-S01-E01`..`R2-S04-E01`) |
| **R3** | `CQA13 / 03` (+`01/06/17/18/20`) | **PASS** | `23:43 UTC+7`: O1 edited `R3-capacity` (`d1cb69d5...`, initial cap `4`, `2` ACTIVE) `4→2` (`200`) & `2→3` (`200`), persisted with P1/P2 reg IDs (`a6ebb28c...`, `66210114...`) unchanged; cap `1` rejected `409 CAPACITY_BELOW_ACTIVE_COUNT`; denials (`O2 404`, `P1 403`, invalid CSRF `403`, `{capacity:-1}` `400`) left cap `3`. Concurrent last-seat race on `R3-last-seat` (`54f291f9...`, cap `1`): P2 won `201` (`b2714f8d...`), P1 got `409 EVENT_FULL` (retry `409`); DB `active=1`. **Post-cutoff (`23:50:14 UTC+7`, after `23:49:16`):** PATCH on `R3-capacity-cutoff` (`9cdb8c61...`) returned `409 CAPACITY_CHANGE_CLOSED`; cap stayed `4`. | `R3-capacity/` (**5 PNGs**: `R3-S01-E01`..`R3-S04-E01`) |
| **R4** | `CQA14 / 15 / 04 / 17 / 18` | **PASS** | **Pre-start (`23:42:56 UTC+7`, before `23:59:17`):** O1 check-in on `R4-attendance` (`5aefffad...`, P1 reg `c0f6a827...`) returned `409 CHECK_IN_NOT_OPEN`, report stayed `1/0/1/0%`; denials: `V 401/401`, `P1 403/403`, `O2 404/404`, cross-event `404`, CSRF `403`, bad UUID `400`. **Post-start (`00:00:03–00:00:06 UTC+7`):** first check-in `200` (`checkedInAt=17:00:03.925Z`, `checkedInBy=10000000...0001`), reload & report `1/1/0/100%`; repeat check-in `200` preserved exact first actor & timestamp; `CANCELLED` P2 (`0bc189cd...`) returned `409 REGISTRATION_NOT_ACTIVE` (counts stayed `1/1/0/100%`); post-start denials `V 401`, `P1 403`, `O2 404/404`, CSRF `403`. | `R4-attendance/` (**3 PNGs**: `R4-S01-E01`, `R4-S02-E01`, `R4-S02-E02`) |
| **R5** | `CQA21 / 05` | **PASS** *(R5.2 NOT_MANUALLY_TESTED)* | `23:43 UTC+7`: P1 logout invalidated old cookie (`GET /api/auth/me` `401`, `GET /api/registrations/mine` `401`); subsequent P2 login in the same context showed P2 identity, history, and quota (`1/2` on `2026-12-19`) with zero P1 leakage; subsequent O1 login showed Organizer role and navigation. Delayed stale quota-response race (`R5.2`) was `NOT_MANUALLY_TESTED` (relies on automated guard tests per `RUNBOOK.md`). | `R5-session/` (**3 PNGs**: `R5-S01-E01`..`R5-S02-E01`) |
| **R6** | `CQA16` | **PASS** | `23:43` & `00:00 UTC+7`: Quota (`R1-C`), History (`/my-registrations`), Capacity (`R3-capacity`), and Attendance (`R4-attendance` pre-start & post-check-in) rendered with `scrollWidth === clientWidth` at both desktop (`1440x1000`) and mobile (`390x844`) with zero horizontal overflow; `Tab` focus reached inspected interactive controls with visible `solid` outlines. | `R6-ui/` (**9 PNGs**: `R6-S01`..`R6-S04` desktop & mobile) |

---

### 3. Historical Baseline & Explicit Scope Notes
- **Historical Baseline:** Unchanged Sprint 1 baseline cases from `#75` and `#76` (`da02edd0258aed2aaf6847f87577a717e8f533e9` / `gather-00012-7lx`, covering `02`, `07`, `08`, `10`, and search validation) are cited strictly as **`HISTORICAL_SUPPORT + CURRENT_REGRESSION`** (backed by CI run `47361135581`), preserving original `#75`/`#76` defect records, severities, retest versions, and the prior minor wording note (`1 places left`), without relabeling prior PASS results as new manual PASS outcomes.
- **Explicit Limitations:**
  - `R5.2` delayed stale-response race was `NOT_MANUALLY_TESTED` in browser (supported by automated guard tests).
  - `R6` covers only the inspected changed controls, layout overflow, and basic keyboard focus (not exhaustive WCAG or screen-reader verification).
  - PostgreSQL `17.12` ran in isolated local Docker container `gather-uat-pg17` (`127.0.0.1:55476`) rather than native Windows PG17 binaries.
  - This sign-off applies strictly to the isolated local candidate (`f9f824f8af4247cb4dd2fe4d38c9b199b905779e`) and does not substitute for final deployed cloud verification or authorize automatic issue closure / merge / deployment.

---

### 4. New Defects Discovered
- **New defects found on `f9f824f8af4247cb4dd2fe4d38c9b199b905779e`:** **0**

---

### 5. Final Independent UAT Decision
- [ ] Pending
- [ ] Accepted
- [x] **Accepted with documented limitations** *(impact-scoped local candidate `f9f824f8af4247cb4dd2fe4d38c9b199b905779e`, `6/6` sets PASS within documented scope notes above)*
- [ ] Not accepted

**Confirming Testers:** Team **TH-035** — `@meebotsompurin-stack` & `@poom2548` (`10 Dec 2026 00:07 UTC+7`)  
*Note: All 30 redacted PNG screenshots (`R1-quota` through `R6-ui`) are archived locally and available via team chat or direct upload upon request.*


## Original comment 7616579181 by guluJa

## Reviewer acceptance — CQA-05

ตรวจ [รายงานและ sign-off ของทีม TH-035 / CrustCraft](https://github.com/PhraewaS/event-system/issues/116#issuecomment-7559373977), [impact mapping R1–R6](https://github.com/PhraewaS/event-system/issues/116#issuecomment-7416011122) และ [ชุดภาพ/ข้อจำกัด](https://github.com/PhraewaS/event-system/issues/116#issuecomment-7556234283) แล้ว รับ **CQA-05: Accepted with documented limitations** สำหรับ product commit `f9f824f8af4247cb4dd2fe4d38c9b199b905779e` ตามขอบเขต independent UAT ที่รายงาน วันที่ 9–10 ธันวาคม 2026

หลักฐานระบุผู้ทดสอบ Purin Mebotsom และ Saksorn Buranatananun ทีม TH-035, รุ่น สภาพแวดล้อม วันเวลา ขั้นตอน/expected–actual และคำตัดสินชัดเจน ตรวจ ZIP ได้ครบ 30 PNG เปิดอ่านได้ ค่า SHA256 ตรง `f842c92091fa48de71df58ee35dd42cbffebc56f97ac2a31a17db3c8a22d7b0e`; ตรวจภาพรวม R1–R6 สอดคล้องกับสถานะ UI ที่รายงาน มี 28 เนื้อหาภาพแตกต่างกันและภาพซ้ำทุกไบต์ 2 คู่ใน R2

รับข้อจำกัดต่อไปนี้โดยคงไว้ในสรุป acceptance/DoD:
- **R2:** ภาพซ้ำสนับสนุนสถานะ UI แต่ไม่พิสูจน์ว่าถ่ายหลังคนละขั้นตอน การ re-login/reactivation และ id/createdAt invariance พิจารณาร่วมกับรายงานผู้ทดสอบ ไม่อ้างว่าผู้รีวิวรันยืนยันเอง
- **R5.2:** delayed-response race คง `NOT_MANUALLY_TESTED` และใช้ automated support ไม่เปลี่ยนเป็น manual PASS
- **R6:** รับเฉพาะ changed layouts/basic keyboard focus ที่ตรวจ ไม่ใช่ exhaustive accessibility หรือ screen-reader acceptance
- ZIP ไม่มี raw API/DB trace หรือ source receipt; HTTP codes, concurrency, access denials, repeat check-in และรายละเอียดที่ภาพไม่แสดงยังเป็น assertions ในรายงานของผู้ทดสอบอิสระ ไม่ใช่ผล execution ใหม่จากผู้รีวิว
- สภาพแวดล้อมเป็น local Node + Docker PostgreSQL ไม่รับรอง product Compose ทั้งระบบ, final deployed persistence หรือ final cloud/release acceptance

รายงานเปิดเผยการใช้ multi-context Playwright/API/DB readback และ human visual review/sign-off ของทีมอิสระ จึงรับตามวิธีและขอบเขตที่เปิดเผย ไม่เรียกทุก subcheck ว่า manual execution ผลเดิม #75/#76 ยังคงเป็น historical support ไม่เปลี่ยนเป็นผล candidate ปัจจุบัน

**ไม่พบ blocker ที่ต้องให้ทีมทดสอบ R1–R6 ใหม่ทั้งชุดเพื่อรับ CQA-05 นี้** การรับรองนี้ไม่ใช่คำรับรองว่าไม่มี defect ทั้งระบบ หรือทุกขอบเขต Final เสร็จแล้ว

ให้นำคำตัดสินนี้ไปอ้างในสรุป CQA-05/DoD และตรวจเงื่อนไขปิดงานส่วนที่เหลือตามขอบเขตจริง โดยรักษารายงานผู้ทดสอบและผล historical audit เดิมไว้

**คง Issue #116 และ #9 OPEN ตามคำสั่งผู้ใช้ รอบนี้บันทึกผล review เท่านั้น ไม่ปิด Issue ไม่ merge ไม่ deploy และไม่เปิด activation ซ้ำ**