# Part A - Final working product [35 points]

## A1. Complete feature status across three sprints

|Feature / sprint|Implemented integrated behavior|Evidence and final disposition|
|---|---|---|
|F-01 / S1|Seeded role login, logout, current identity, durable server session and CSRF|Accepted source and current automated regression. Final deployed-session checks not newly executed.|
|F-02 / S1|Owner publication with future timezone-qualified start/deadline and validated capacity|Current regression; historical independent fixes/retests for blank location and long description retained.|
|F-03 / S1+S2 change|Discovery, private registration, capacity/duplicate/deadline rules, at most2 ACTIVE registrations per Bangkok event day|CR-L7-01 and ACTIVE-only lifecycle extension; FIG-A1/A4, domain excerpt, full bridge/catalog.|
|F-04 / S1+S3|Owner-scoped lists, ACTIVE roster/counts and private attendance report|Backend auth/role/ownership negatives; current API/browser results.|
|F-05A / S2|Idempotent cancellation, seat/quota release and same-row eligible reactivation|#8 accepted; FIG-A2 plus report-attributed state/ID and automated evidence.|
|F-05B / S2|Owner capacity edit before deadline, never below ACTIVE count, serialized with allocation|FIG-A3/A4, S2-B contracts, concurrent regression.|
|F-06 / S3|Owner check-in at/after start, repeat preserves first actor/time, consistent private totals|Reviewed #102/released #103; FIG-A5/A6 and access excerpt. #9 remains open for final feature delivery evidence.|

All features are present in the accepted assessed source; this is not a claim every final deployed acceptance condition has passed. Full FR/BR/NFR status and unresolved outcomes are in PartC/D. No failed/skipped required test has been hidden by this report.

## A2. Selected running-program evidence

Figures FIG-A1-A6 are selected original PNGs from CrustCraft/TH-035's9-10December local UAT, tested source **f9f824f8af4247cb4dd2fe4d38c9b199b905779e**. All113 runtime/test inputs match the assessed source and actual staging. This supports bounded reuse of unchanged behavior; it does not transform local evidence into cloud execution or every image into proof of API/DB assertions. The complete signed report and acceptance are embedded in Appendix QA-SIGNOFF.

The archive has30 PNGs/28 unique contents; two duplicate pairs inR2 cannot independently prove distinct re-login/reactivation steps. Automated API/DB assertions, original report statements and visible UI observations are identified separately in captions. No raw API/DB trace or source receipt accompanies the ZIP.

Backend/API/SQL access and persistence proof, with its source/version limits, is embedded in PartD; screenshots alone do not establish backend protection or controlled final restart persistence.
