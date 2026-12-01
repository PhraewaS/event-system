# F-05A — RG-3: ขอบเขต release gate สำหรับส่งมอบฟีเจอร์

1 ธันวาคม 2026 · Issue [#8](https://github.com/PhraewaS/event-system/issues/8) · ผู้เสนอ `guluJa` · ผู้ตรวจที่ขอ `PhraewaS`

**PROPOSED CONTRACT BEFORE CODE — ยังไม่ accepted/implemented และไม่อนุญาตให้ทำ cloud operation**
ฐานเอกสาร `sprint2-staging` `0b800d4` หลัง PR #100; main ที่ตรวจ `ec879fb` หลัง PR #101 มี tree เดียวกัน การอนุมัติเอกสารนี้ไม่ปิด F-05A และยังไม่เปลี่ยน RG-v2 ที่ใช้อยู่

## 1. เป้าหมายและสิ่งที่คงเดิม

Deliverable 2 §§3.2/3.5/4.2 ต้องมี workflow, persistence, access protection, reviewed release และ deployed evidence จริง การตรวจ IAM ทั้งองค์กรซ้ำหรือผลิต proof packages หลายรุ่นไม่ทดแทนผล cancel/reactivate

RG-3 ลด orchestration ที่ทีมเพิ่มเอง คง FR-06 / F-05A; BR-01–06/10/11; NFR-01–05 และ S2-A-01–12 เดิมทั้งหมด ไม่มี UI/business API/schema/migration change ใน proposal นี้ คง metadata guards RB-01–14, credential-retirement method และหลักฐานเดิม ไม่ยกระดับ `gather LOGIN=true` ให้เป็น NOLOGIN

| RG-v2 ที่ทำให้ขยายงาน | RG-3 ที่เสนอ | สิ่งที่ยังต้องพิสูจน์ |
| --- | --- | --- |
| independent currentProof review + hashes ที่ต้องสร้างใหม่ใน 900/300 วินาที | independent review ของ release plan ก่อน window; live facts เป็นผลอ่านของ coordinator ไม่ต้องให้คน approve ทุก snapshot | plan/source/target/config/controls ตรงกับที่อนุมัติ และ live checks ยังสด |
| check-only ต้อง maintenance อยู่แล้ว | read-only preflight ก่อน maintenance ได้ | ผลไม่ใช่ activation permission และไม่รับรองว่า maintenance/barrier พร้อม |
| historical target ต้องเท่ากับ current target ทั้ง revision/image | historical fence ผูก infrastructure/DB/roles ที่รับรอง; candidate ใหม่ต้องมี compatibility evidence ของตน | ห้ามย้ายประวัติไปอ้างว่าเคยทดสอบ candidate ใหม่; ไม่ทำ fence ซ้ำเพราะ image หรือเวลาเปลี่ยนอย่างเดียว |
| complete inventory/continuity เป็นคำรับรองทุก human/impersonation path | bounded writer-control record ของช่องทางที่เกี่ยวข้องกับ Gather และผู้ควบคุมจริง | known uncontrolled writer/credential-restoration path หรือข้อขัดแย้งที่กระทบ activation ต้อง block |
| normalized historical envelopes และหลาย trusted pins ซ้ำกัน | resolve ต้นทาง immutable ตาม ref + file SHA256 ใน plan; parse facts ที่ใช้ตัดสินอย่างชัดเจน | ref/hash อย่างเดียวไม่ทำให้ข้อกล่าวอ้างเป็นจริง; missing/inconsistent facts ต้อง block |

## 2. Release plan เดียวที่รีวิวก่อน window

future implementation ต้องใช้ explicit `schemaVersion="CP_RELEASE_PLAN_V3"`; ห้ามตีความ V1/V2 ใหม่หรือ fallback มา RG-3 เมื่อ V2 fail รองรับเฉพาะ fields ที่ประกาศด้านล่างและตรวจ types/unknown fields ตาม STS ก่อนเรียก authenticated client

| กลุ่มข้อมูลของ plan | ต้องมี |
| --- | --- |
| `identity` | accountable author/operator, accepted clean gate implementation SHA, requirement/contract refs |
| `target` | exact current CP target fields: project/service/job/revision/image SHA+digest, instance/database, role names/OIDs, distinct workload identities และ numeric runtime/migrator DB secret versions |
| `configuration` | full configReviewHash ตาม reader ที่ accepted, expected stable service UID/routes, approved schema/ledger/owner/ACL profile และ latest-session-secret policy ใน §4 |
| `history` | fence/workflow refs + SHA256 ของไฟล์ต้นฉบับ, explicit fact mapping/actual scope/source/time; original bodies ไม่ถูกแก้เพื่อผ่าน validator |
| `verification` | candidate-specific automated/integration evidence refs + immutable versions/checksums, tracked registration IDs และ targeted compatibility results หาก candidate ต่างจาก workflow เดิม |
| `controls` | ช่องทาง/ผู้ควบคุม/สถานะ/ข้อยกเว้นที่เกี่ยวข้องตาม §3; ไม่มี generic `all_paths_safe=true` ใช้แทนข้อมูล |
| `recovery` | applicable successful backup ref/time, recovery/settlement scope, downtime/data-after-backup limits, named evidence/reconciliation owners และ actual risk acknowledgments ที่เกี่ยวข้อง |

### Field schema สำหรับ implementation ที่เสนอ

Top-level exact keys คือ `schemaVersion,identity,target,configuration,history,verification,controls,recovery` ตารางต่อไปเป็น normative schema ไม่ใช่ passing operational values:

| Object | Exact fields / constraints |
| --- | --- |
| `EvidenceRef` (ใช้ซ้ำ) | `{ref,fileSha256}`: nonempty local selected-file/immutable Git-blob locator และ lowercase 64-hex raw-file checksum; resolve/read bounded evidence เท่านั้น ไม่ส่ง credential ไป arbitrary URL, ไม่รับ hash/ref แทน actual content |
| `identity` | `{author,operator,implementationSha,contractRef}`: nonempty accountable human identities/ref, SHA lowercase40-hex |
| `target` | CP target keys/validation เดิมจาก `validate_target` รวม distinct role names/OIDs, same project/region และ full numeric DB-secret versions; ห้ามเพิ่ม latest DB-secret exception |
| `configuration` | `{configReviewHash,serviceUid,coveredRoutes,schemaProfileRef,sessionSecretPolicy}`: canonical hash, nonempty UID, unique HTTPS route array, EvidenceRef ของ approved candidate schema/profile; policy เป็น `{secretResource,reference,resolvedVersion,state,controllerRefs}` โดย secretResource เป็น full same-project resource ที่ตรง SESSION_SECRET reference จริง, reference=`latest` หรือ numeric, resolvedVersion เป็น positive numeric string, state=`ENABLED`, controllerRefs เป็น nonempty EvidenceRef array หากใช้ latest |
| `history` | `{method,fenceCore,completedAt,historicalCandidate,fenceSources,workflowSources}`: method=`CLOUDSQL_CREDENTIAL_RETIREMENT_V1`; fenceCore มี exact `{project,instance_connection_name,database,roles}` เทียบ current target; completedAt timezone-qualified จริง; historicalCandidate มี `{sourceSha,revision,imageDigest}` ตามรุ่นเก่าที่ทดสอบ ไม่ใช้แทน current target |
| `history.fenceSources` | `{facts,baselineBefore,baselineAfter,management}`: first three เป็น EvidenceRef และ management เป็น nonempty EvidenceRef array; facts ใช้ original FENCE-FACTS-REVIEW shape (critical bindings/flags/positive-control/28P01/zero-session/in-flight facts) ส่วน baseline เทียบ canonical parsed contents และ operation outcomes ต้องสำเร็จจริง ไม่ require unknown fields ของ raw source ให้หายไป |
| `history.workflowSources` | `{organizer,participant,ownerFinal,requests}`: first three เป็น EvidenceRef ของ original post-fence result records และ requests เป็น nonempty EvidenceRef array; verify chronology/source/case status/tracked IDs ที่ parse ได้; reviewer ตรวจ screenshots/case scope ประกอบ ไม่อ้างว่า gate execute หรือเข้าใจทุก screenshot/log เอง |
| `verification` | `{candidateSourceSha,evidence,trackedRegistrationIds,compatibility}`: candidateSourceSha=`target.image_sha`, nonempty EvidenceRef array, unique UUID array, compatibility=`SAME_APP` หรือ `REVIEWED_COMPATIBLE_CANDIDATE`; ทั้งสองต้องมี actual version-bound results ไม่ยอมรับ enum เป็นหลักฐานอย่างเดียว |
| `controls` | `{channels,scheduler}`; channels เป็น nonempty array ของ `{name,controller,status,evidence,permittedActivity,exceptions}` โดย strings ไม่ว่าง, evidence nonempty EvidenceRef array, exceptions เป็น string array, status=`CONTROLLED` สำหรับ accepted plan; `PENDING/UNKNOWN` เป็น draft/block ไม่ใช่ equivalent. scheduler เป็น `{state,controller,evidence,manualExternalPaths}` มี state=`DISABLED`, evidence nonempty EvidenceRef array และ reviewed actual path/control statements ใน manualExternalPaths nonempty string array |
| `recovery` | `{backupRef,backupTime,scope,riskDecisionRef,responsibilities,limitations}`: strings/time/reference จริง, riskDecisionRef เป็น EvidenceRef ของ actual acknowledged decision; responsibilities nonempty array `{role,actor}`; limitations เป็น explicit nonempty string array รวม untested restore/PITR และ post-backup exposure ที่ applicable ไม่มี implicit consent จากการเขียนชื่อ |

ทุก object ต้องตรวจ types, required/unknown keys, evidence availability/integrity และ non-placeholder values ก่อน ready แยกจากการยืนยัน live facts Source artifact ที่เป็น human statement/ภาพ/log ต้องได้ independent content review; verifier ไม่สร้างความน่าเชื่อถือจากชื่อไฟล์หรือ `status=CONTROLLED` ที่ผู้เขียนใส่เอง ข้อเท็จจริงสำคัญที่ตรวจ machine ได้ต้องตรวจ ไม่ข้ามเพราะมี human review

`schemaProfileRef` อ้าง candidate-reviewed contract/profile ที่มี existing SQL checks รองรับ ไม่ออกแบบ generic schema-manifest engine ใน RG-3 ปัจจุบันยังใช้ migration ledger/หกตาราง/owner-runtime-migrator profile เดิม ถ้า feature ภายหลังเปลี่ยน schema ให้แก้ expected SQL/barrier checks และ tests ที่ได้รับผลกระทบใน feature นั้นก่อนใช้ ไม่อนุญาต table/ACL/ledger ใหม่เพียงเพราะแก้ข้อความใน plan

plan ไม่มีรหัส/token/payload ใช้ canonical JSON UTF-8, recursive sorted object keys, array order เดิม, compact separators, no duplicate keys/nonfinite numbers และ `sha256:` ตาม accepted Python hash helper ไม่มี runnable production approval example ในเอกสารนี้

reviewer ที่ได้รับอนุญาตและไม่ใช่ author/operator รีวิว exact plan + resolved evidence ก่อน window ได้ บันทึก identity, actual reviewedAt, decision และ plan hash ผ่าน trusted channel เช่น review/comment ที่ตรวจสอบได้ ผู้ปฏิบัติป้อน trusted reviewer/approved plan hash แยกจาก submitted plan ห้ามให้ plan อนุมัติตนเอง การ approve source PR ไม่เท่ากับ approve operational plan

Trusted plan-review record มี exact `{reviewer,state,planHash,reviewedAt,approvalRef}` โดย state=`APPROVED_PLAN`, เวลา timezone-qualified ไม่อยู่อนาคต, hash ตรง actual resolved plan และ reviewer อยู่ใน authorized identity set ที่มาจาก trusted context นอก plan ตัว adapter ต้องตรวจ reference/state/revocation จริง ไม่เพียงอ่านไฟล์ที่ผู้เขียนเติมเอง ไม่มี operational record ที่อนุมัติแล้วแนบใน PR นี้

ไม่กำหนดอายุ 900/300 วินาทีให้ plan review อีกต่อไป review สิ้นผลเมื่อถูกเพิกถอนหรือ plan/หลักฐาน/target/config/controls เปลี่ยน เงื่อนไข live facts ยังตรวจใหม่ตาม §5 ไม่ใช้ review เก่ารับรองข้อมูลปัจจุบัน

Historical fence ต้องคง method, instance/database/role OIDs, original time/window, positive control, actual 28P01, memberships/flags, zero retired sessions/in-flight and preservation evidence ตามขอบเขตเดิม การขาดผล historical normal journey ใน summary ณ เวลา fence ใช้ workflow ที่ทำภายหลังและเวลาจริงของมันประกอบ ห้ามบังคับเติม PASS ย้อนหลังใน summary เดิม

candidate ที่ต่างจาก historical workflow ต้องมี reviewed compatibility mapping และ actual candidate tests ด้าน state-aware ACTIVE/CANCELLED counting, migration/ledger compatibility, persistence, quota/capacity และ access ใน scope ที่เปลี่ยน ไม่แก้ history image/revision ให้ตรง candidate ใหม่ หาก infrastructure/DB/role identity หรือ fence method เปลี่ยนจนประวัติไม่ครอบคลุม ต้อง block และออกแผนเฉพาะ; ไม่สร้าง fence ใหม่อัตโนมัติ

## 3. Writer-control record ที่มีขอบเขต

ใช้ตารางเดียวก่อน execution: channel/resource, accountable controller, current evidence/time, permitted activity และข้อยกเว้น คง controls ระหว่าง execution/recovery ที่อนุมัติ

- Cloud Run service/serving routes/legacy revisions: exclusive candidate traffic, no legacy tag route; ภาพที่ traffic=0 อย่างเดียวไม่พิสูจน์ว่า credential เก่าถูก retire
- Gather migrate/seed/password-reset jobs และ workflow ที่เรียกได้: ไม่มี active relevant execution; controlled deploy/job channels งดทำงานใน window ไม่เปิด historical rerun path ใหม่
- human/admin/Cloud Shell/SQL Studio/local terminals ที่ทราบ: แต่ละคนตอบเฉพาะของตน คุมไม่ให้ส่ง write/deploy/secret/IAM change นอก scope; unknown pending work ที่อาจเขียน DB ต้อง resolve หรือ isolate ด้วยวิธีที่อนุมัติก่อน execution ไม่เปลี่ยน unknown เป็น zero
- legacy/replacement credentials, IAM/impersonation และ migrator owner SET path: ใช้ retained evidence + relevant current grants/profiles/changes ประเมิน principal/resource/permission ที่มีผลจริง รวม inherited Allow/Deny/PAB เท่าที่เกี่ยวข้อง ไม่บังคับ audit ทุก principal ทั่วองค์กรเพื่อการปล่อยทุกครั้ง ข้อจำกัด logs ที่ไม่เก็บ SQL history ไม่ทำให้ historical events เป็นเท็จ และไม่ใช่หลักฐานว่าไม่เคยมี write; ต้อง review ร่วมกับ controls/current evidence
- Scheduler: เมื่อ Service Usage ยืนยัน DISABLED ให้จัดเป็น controlled-inactive path, ไม่กล่าวว่า stored jobs=0, ไม่เปิด API เพื่อ list ใน gate และงด re-enable ใน window เก็บสถานะใหม่ก่อน execution และตรวจ known manual/external/in-flight paths ที่อาจเรียกเป้าหมาย ถ้า state/controls/coverage ไม่รองรับข้อสรุปต้อง block; missed jobs อาจทำงานเมื่อ re-enable

การมี trusted admin ไม่ได้แปลว่าต้องลบสิทธิ์ผู้นั้นเพื่อให้ gate ผ่าน ต้องมีผู้ควบคุมและขอบเขตการใช้งานชัดเจน การอ่าน metadata ได้ไม่เท่ากับพิสูจน์ effective IAM ทุกเส้นทาง การอ้าง “ไม่มี grant ใน 9 tuples” ไม่ขยายเป็น “ทุก impersonation path ปิดแล้ว”

## 4. Configuration, secret และ recovery ที่จำเป็น

คง full target/config/digest/identity/DB numeric-secret checks และ GET-only/redaction ของ reader ทั้งหมด ไม่ force cloudFieldsMatch และไม่ซ่อม expected values ให้ตาม drift

`SESSION_SECRET` ของ candidate เดิมอ้าง `gather-session-secret:latest` จริง อนุญาต alias นี้เฉพาะ session secret ที่ระบุใน reviewed plan โดยต้องผูก expected resolved numeric version + enabled state จาก metadata และ version inventory ที่ตรวจได้ ไม่อนุญาต latest สำหรับ runtime/migrator DATABASE_URL

ก่อน execution และก่อนส่ง PATCH ต้องยืนยัน resolved session version/state และ metadata ไม่เปลี่ยน พร้อม secret-version/alias/IAM/reference freeze ของผู้ควบคุม ถ้าเปลี่ยน/อ่านไม่ได้ให้หยุด ไม่มี payload access เพื่อพิสูจน์เงื่อนไขนี้ config hash ที่ผูกข้อความ latest ไม่ใช่ payload/version pin; การ pin numeric ใน env จริงเป็นแผนเปลี่ยน config แยก ไม่ทำใน gate นี้

backup ที่มีอยู่ใช้ได้เมื่อยัง SUCCESSFUL/applicable/retained และขอบเขตข้อมูลหลัง backup/downtime/reconciliation มี actual acknowledged decision ไม่มีข้อบังคับสร้าง backup ใหม่หรือทดสอบ restore ทุกรอบ ไม่อ้าง restore/PITR tested หากยังไม่มีผลจริง การ restore/delete/reset DB ไม่เป็น recovery อัตโนมัติของ gate และต้องมีอนุมัติแยก

## 5. สองขั้นตอน: preflight กับ execution

**Read-only preflight:** ผู้ใช้ขอรันบน accepted source กับ exact authorized target ได้ก่อน maintenance อ่าน cloud/SQL/profile/persistence/controls ที่จำเป็น ไม่มี explicit write-freeze/SHARE barrier, PATCH/job/credential/SQL mutation ordinary SELECT transaction locks ไม่ใช่ write-freeze barrier ผลเป็น `READY_FOR_MAINTENANCE` เฉพาะเมื่อ plan/independent review และ checks พร้อม หรือ `BLOCKED` พร้อม missing items/time ไม่สร้าง execution receipt และไม่อนุญาต activation ข้อมูลนี้เป็น diagnostic ไม่ใช่หลักฐานให้ข้าม live checks ภายหลัง ไม่ต้องมี independent current-proof hash review หรือ decision-only approval artifact อีกชั้นหนึ่ง

หากผู้ใช้ขอ target-bound read-only collection ก่อน plan/review พร้อม อนุญาตเก็บส่วนที่ authorized/fixed-target adapter ตรวจได้เพื่อปิด missing facts แต่ผลยัง `BLOCKED/PLAN_REVIEW_REQUIRED` ไม่ใช่ READY ไม่ให้ draft plan ขยาย target/credential scope และไม่ใช้เส้นทางนี้เป็น fallback จาก failed V1/V2 execution วิธีนี้ไม่บังคับกรอกว่าไม่มี connections ก่อนจึงจะอ่านตรวจ connections ได้; unknown critical writer ยังคง block execution จน resolve/control ได้จริง

**Execution:** ต้องมี explicit user authorization ผ่าน trusted channel ระบุ operator, approved plan hash/accepted execution SHA, target scope, window start/end, maintenance/recovery scope และ actual authorization reference/state/time ใช้ record เดียวเพื่อผูกการกระทำกับ plan; plan hash ครอบคลุม target/config/history/evidence/controls ไม่ส่ง hashes ซ้ำหลายชั้น ไม่ยอมรับ approval ที่อยู่ใน submitted plan เอง check-only/PR merge ไม่ใช่ execution approval

Trusted execution record มี exact `{approver,state,approvalRef,approvedAt,operator,planHash,implementationSha,windowStart,windowEnd}`; state=`APPROVED_EXECUTION`, plan/source/operator ต้องตรง accepted context, timezone-qualified start<end, approvedAt<=now และ start<=now<=end ก่อน send Scope คือ lifecycle-only action และ maintenance/recovery ที่ plan กับ actual user authorization ระบุตรงกัน ห้ามอนุมานการอนุมัติ destructive recovery จาก hash ตัว adapter revalidates actual authorization ที่ entry/under barrier/pre-send; revocation/unknown/mismatch blocks

คง step sequence ต่อไปนี้:

1. Validate accepted clean source, trusted plan review/execution authorization, actual operator, active window และ expected false lifecycle ก่อน any mutation
2. Operator ตั้ง approved external maintenance แยกจาก gate แล้ว coordinator ตรวจ live service UID/ingress/routes authoritative metadata; SQL locks แทน maintenance ไม่ได้
3. เปิด transaction-held SHARE barrier บน reviewed dependency tables; สำหรับ F-05A ปัจจุบันคือหกตารางเดิม คง schema/owner/ledger/profile, zero old-role sessions ทุก DB และ tracked-ID persistence checks ไม่มี grant/reset/migrate/terminate เพื่อให้ผ่าน
4. อ่าน current cloud/SQL/config/secret/Scheduler/maintenance, source และ authorization ใหม่ภายใต้ barrier; stale/future/unavailable/mismatch หรือ known uncontrolled writer ให้ zero PATCH
5. หลังดึง exact PATCH token ตรวจ verified actual operator ด้วย accepted identity check แล้วทำ fresh maintenance + secret-alias/final drift/authorization checks ก่อน send คง same cloud-snapshot age ≤60s และ maintenance age ≤60s ที่ boundaries เดิม ไม่ต่ออายุ snapshot ด้วย timestamp ของอีก read
6. ส่งได้ไม่เกินหนึ่ง conditional etag-bound lifecycle-only update คง image/identities/secrets/volumes/unrelated config ไม่ build/deploy candidate ใหม่ ไม่รัน job/migration
7. คง PR #96/#98 exact-operation settlement, same-backend granted-lock checks หลัง final read และ recovery rules เมื่อ outcome อาจเปลี่ยนแล้ว ห้าม retry PATCH/auto-unlock/คืน public เพราะ timeout หรือ window หมด หาก process/SQL หลุดต้องรายงาน critical unknown ไม่แสร้งว่าล็อกยังอยู่ Public restore เป็น scope ที่อนุมัติแยกชัดเจนและทำเมื่อ known safe state เท่านั้น

ไม่มี 900s current-proof/300s post-review snapshot หรือการบังคับเรียก reviewer มารับรอง hash ใหม่ระหว่างขั้นตอน ข้อมูลที่ใช้ส่งจริงยังอ่านใน-process สด ≤60s ไม่ใช้ READY_FOR_MAINTENANCE เก่าแทน final checks และ window expiry ก่อน send ยังคง block

เมื่อ future reviewed schema เพิ่ม domain dependency ต้องกำหนด expected ledger/schema/owner/ACL และ barrier set ใน candidate contract/plan พร้อม regression ก่อนใช้ ไม่บังคับให้เท่าประวัติทั้ง schema หรือยอมรับ table แปลกโดยอัตโนมัติ; implementation ปัจจุบันที่ hard-code หกตารางยังไม่รองรับกรณีใหม่จนมีการแก้/ทดสอบที่ accepted

## 6. AC, impact และ DoD

| AC | ผลที่ต้องสังเกตได้ | STS |
| --- | --- | --- |
| RG3-AC-01 | resolve original history/facts และ core scope ถูกต้อง; compatible candidate ใหม่มีผลของตน ไม่ถูกปฏิเสธเพราะประวัติเก่าอย่างเดียว | RG3-T01–03 |
| RG3-AC-02 | exact plan ได้ independent review ก่อน window; tamper/self-review/revocation/changed target ต้อง reject | RG3-T04–05 |
| RG3-AC-03 | preflight ก่อน maintenance ได้แบบไม่มี mutation/locks/activation receipt | RG3-T06–07 |
| RG3-AC-04 | bounded writer controls รองรับ scope, disabled Scheduler และ controlled latest-session alias; known unsafe/unknown critical facts block | RG3-T08–11 |
| RG3-AC-05 | actual user approval + fresh live target/source/operator/window/SQL/barrier/maintenance/etag checks ก่อน one PATCH | RG3-T12–15 |
| RG3-AC-06 | backup/recovery และ exact-operation behavior ไม่ถูกลดเพื่อทำให้ผ่าน | RG3-T16–17 |
| RG3-AC-07 | version dispatch ไม่เปลี่ยน V1/V2 โดยเงียบ; ปิด F-05A เมื่อ business acceptance จริงครบ | RG3-T18–19 |

[STS](../tests/release-gate-v3-sts.md) · [operator sequence](../../deploy/release-gate-v3.md) · [F-05A closeout](../sprints/F-05A-closeout.md)

Affected later code: opt-in plan verifier/coordinator dispatch, reuse fixed-endpoint cloud/SQL/maintenance/operator readers, scoped history adapter และ tests ไม่มี workflow input/variables/IAM/WIF/app schema change ในเอกสารนี้

- [ ] PhraewaS approve exact contract/STS revision ก่อน implementation
- [ ] Meaningful behavioral RED → implementation → GREEN/regression ใน implementation PR; ไม่ลบ V1/V2 negative tests หรือ claims เดิม
- [ ] Peer review + staging CI/integration → reviewed main release โดยยังไม่ auto deploy/activate
- [ ] Actual plan review/controls/risk decisions พร้อม และ preflight ตาม new implementation ที่ accepted
- [ ] Separate user window/execution approval ก่อน maintenance/activation; acceptance ตาม closeout หลังทำจริง

สถานะทุก RG3 case ยัง planned ไม่มี live preflight/activation approval จาก PR นี้ ไม่ปิด #8 หรือประกาศ Sprint2/Deliverable2 complete และ F-06/Sprint3 ยังคงต้องทำแยกตามโจทย์
