# Part B - Engineering process and team evidence [15 points]

## B1. Three-sprint history and assessed identities

|Stage|Accepted engineering chain and identity|Meaning / limitation|
|---|---|---|
|Sprint1|#27→fix/browser-auth-synchronization-27→PR28→sprint1-staging6db75f1→releasePR29→main7532716/v0.1.0|Real browser account-switch defect and reviewed fix; original process gaps for earlier #14/#15 remain disclosed.|
|Sprint2|CR-L7-01 #81-84 daily quota; #86 contracts then #87/#88 lifecycle/capacity; #8 accepted4December|Changed rules and lock/quota/capacity evidence retained. Manual recovery outcome is not automatic coordinator success.|
|Sprint3|#9→codex/sprint3-attendance→PR102→sprint2-staging3ce5bac→releasePR103→main ef8f71b|F06 rule/access tests, substantive reviewer findings and accepted integration. Staging was historically named sprint2-staging during S3; do not rename history.|
|Final preparation|PR111/113/115/117/120 plus scoped UAT acceptance #116|Baseline, matrix, setup, QA and assessed preparation; original versions/limits preserved.|
|Assessed main|PR122→main d3911aa; protected annotated v1.0.0; mainCI48786127128|Immutable assessed application. Source equivalent old image is not a tag-built deployment.|
|Evidence integration|PR124→staging d5d153b; pushCI48804189195|Documentation/dated lineage accepted; not a new product release/deployment.|

## B2. Two selected Issue/PR chains from different sprints

### Chain B-S1 - real browser synchronization defect

Issue27 records a real account-switch timing failure. PR28 branch `fix/browser-auth-synchronization-27` was authored by PhraewaS and independently reviewed by guluJa. It integrated into sprint1-staging at6db75f1544dd648b1818bbcf876f2b9b3daf9490; guluJa then merged releasePR29 into main7532716bbe96b8d7d9cea33b3b063ba16bf746d2. The original main RED run42819320782 had build43 passing tests and browser11/12, with Docker steps skipped; the final accepted main run42829070132 had43/43 and12/12. Reviewer/local timeouts remain separate observations.

### Chain B-S3 - organizer attendance

Issue9's F06 implementation PR102 branch `codex/sprint3-attendance` was authored by guluJa, reviewed by PhraewaS with CHANGES_REQUESTED on1da5ac0 and APPROVED on13466c845f8f40109c85a8432ce2e9f64cca7a13. The accepted staging integration is3ce5bac2f3691f3ecf39d2d793c9a10e61f45329; releasePR103 authored by guluJa was merged by PhraewaS into main ef8f71becd5e211b978a09cec7a188a46e1433b3. Selected substantive review bodies, authors, timestamps, actual reviewed commits and merge IDs are embedded in Appendix HISTORY-RECEIPTS; newer final source is separately identified.

## B3. Evidence-based contribution and AI-use declaration

|Account / user-confirmed roster|Observed contribution|Evidence boundary|
|---|---|---|
|PhraewaS / student67070507213|Authored S1 synchronization fix/release preparation; reviewed F06 implementation including request-changes and approval; merged F06 release; authored final documentation/evidence PRs|Derived from selected GitHub PR/review receipts, not an estimate of equal effort or all individual commits.|
|guluJa / student67070507201|Reviewed/merged S1 fix/release; authored F06 implementation/release; independently reviewed final evidence and merged PR124|Same public receipt basis. Both students must confirm final contribution wording.|

AI assistance was used to organize and reconcile the report, build the PDF and prepare checks/workflow text. Human teammates remain responsible for source correctness, substantive independent review and course submission. This does not claim AI performed independent UAT or that missing historical pre-merge reviews/TDD events occurred.
