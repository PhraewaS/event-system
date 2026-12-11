# CrustCraft independent UAT: received evidence, 9–10 December 2026

[Original tester report](https://github.com/PhraewaS/event-system/issues/116#issuecomment-7559373977). Received/reconciled 11 December 2026.

Product assessed in report: `f9f824f8af4247cb4dd2fe4d38c9b199b905779e`. This support branch distributes evidence; its commit is not the tested product SHA.

[Original ZIP](evidence-10-12-26.zip?raw=1) · [File hashes/dimensions](inventory.json) · [Review/limitations](review.json)

ZIP SHA256: `f842c92091fa48de71df58ee35dd42cbffebc56f97ac2a31a17db3c8a22d7b0e`

30 original PNG files / 28 distinct SHA256 contents. Counts **5 / 5 / 5 / 3 / 3 / 9**. Original filenames/bytes preserved; no evidence images created or edited.

## Reconciliation and scope

Testers reported **Accepted with documented limitations**, 6/6 sets within stated scope and zero new defects. This index records receipt/integrity and visible consistency; no independent rerun of the tester environment or backend traces is claimed.

R5.2 remains **NOT_MANUALLY_TESTED**. R6 covers inspected layouts and basic focus only. Tested Git SHA/time and HTTP/DB assertions remain attributed to the report; ZIP contains no raw trace/source receipt. Local Node + Docker PostgreSQL does not establish full product Compose, cloud persistence, final release or deployment acceptance.

## Byte-identical pairs

- `R2-S01-E01-P1-reserved.png` = `R2-S02-E02-P1-reactivated.png`
- `R2-S01-E02-P1-cancelled-reloaded.png` = `R2-S02-E01-P1-relogin-cancelled.png`

Identical images can show identical visible end states but cannot prove separate re-login/reactivation steps. Action sequence and createdAt/DB results remain attributed to the tester report.

## Gallery / case index

### R1-quota

P1 R1-A/B confirmed; R1-C blocked at daily quota 2/2; next-day confirmed; P2 R1-C confirmed. Prefix f59a4f and visible registration IDs agree with report.

<details>
<summary>Open 5 original images</summary>

[R1-S01-E01-P1-R1A-reserved.png](evidence-10-12-26/R1-quota/R1-S01-E01-P1-R1A-reserved.png)

![R1-S01-E01-P1-R1A-reserved.png](evidence-10-12-26/R1-quota/R1-S01-E01-P1-R1A-reserved.png)

[R1-S01-E02-P1-R1B-reserved.png](evidence-10-12-26/R1-quota/R1-S01-E02-P1-R1B-reserved.png)

![R1-S01-E02-P1-R1B-reserved.png](evidence-10-12-26/R1-quota/R1-S01-E02-P1-R1B-reserved.png)

[R1-S02-E01-P1-R1C-quota-blocked.png](evidence-10-12-26/R1-quota/R1-S02-E01-P1-R1C-quota-blocked.png)

![R1-S02-E01-P1-R1C-quota-blocked.png](evidence-10-12-26/R1-quota/R1-S02-E01-P1-R1C-quota-blocked.png)

[R1-S03-E01-P1-nextday-reserved.png](evidence-10-12-26/R1-quota/R1-S03-E01-P1-nextday-reserved.png)

![R1-S03-E01-P1-nextday-reserved.png](evidence-10-12-26/R1-quota/R1-S03-E01-P1-nextday-reserved.png)

[R1-S03-E02-P2-R1C-reserved.png](evidence-10-12-26/R1-quota/R1-S03-E02-P2-R1C-reserved.png)

![R1-S03-E02-P2-R1C-reserved.png](evidence-10-12-26/R1-quota/R1-S03-E02-P2-R1C-reserved.png)

</details>

### R2-lifecycle

Lifecycle registration 4e4e5bf9 shown Confirmed and Cancelled. Post-cutoff registration 1416c705 remains Confirmed without its cancel button. Two byte-identical pairs cannot independently establish separate re-login/reactivation steps or createdAt invariance.

<details>
<summary>Open 5 original images</summary>

[R2-S01-E01-P1-reserved.png](evidence-10-12-26/R2-lifecycle/R2-S01-E01-P1-reserved.png)

![R2-S01-E01-P1-reserved.png](evidence-10-12-26/R2-lifecycle/R2-S01-E01-P1-reserved.png)

[R2-S01-E02-P1-cancelled-reloaded.png](evidence-10-12-26/R2-lifecycle/R2-S01-E02-P1-cancelled-reloaded.png)

![R2-S01-E02-P1-cancelled-reloaded.png](evidence-10-12-26/R2-lifecycle/R2-S01-E02-P1-cancelled-reloaded.png)

[R2-S02-E01-P1-relogin-cancelled.png](evidence-10-12-26/R2-lifecycle/R2-S02-E01-P1-relogin-cancelled.png)

![R2-S02-E01-P1-relogin-cancelled.png](evidence-10-12-26/R2-lifecycle/R2-S02-E01-P1-relogin-cancelled.png)

[R2-S02-E02-P1-reactivated.png](evidence-10-12-26/R2-lifecycle/R2-S02-E02-P1-reactivated.png)

![R2-S02-E02-P1-reactivated.png](evidence-10-12-26/R2-lifecycle/R2-S02-E02-P1-reactivated.png)

[R2-S04-E01-P1-cancel-cutoff-closed.png](evidence-10-12-26/R2-lifecycle/R2-S04-E01-P1-cancel-cutoff-closed.png)

![R2-S04-E01-P1-cancel-cutoff-closed.png](evidence-10-12-26/R2-lifecycle/R2-S04-E01-P1-cancel-cutoff-closed.png)

</details>

### R3-capacity

Owner registered 2/capacity 4 then registered 2/capacity 3. Last seat has Riley Chen as sole registration, 0/1 remaining; loser sees Fully booked. Cutoff retains capacity 4 and displays closed state.

<details>
<summary>Open 5 original images</summary>

[R3-S01-E01-O1-initial-cap4.png](evidence-10-12-26/R3-capacity/R3-S01-E01-O1-initial-cap4.png)

![R3-S01-E01-O1-initial-cap4.png](evidence-10-12-26/R3-capacity/R3-S01-E01-O1-initial-cap4.png)

[R3-S01-E02-O1-cap-updated-to-3.png](evidence-10-12-26/R3-capacity/R3-S01-E02-O1-cap-updated-to-3.png)

![R3-S01-E02-O1-cap-updated-to-3.png](evidence-10-12-26/R3-capacity/R3-S01-E02-O1-cap-updated-to-3.png)

[R3-S03-E01-O1-last-seat-result.png](evidence-10-12-26/R3-capacity/R3-S03-E01-O1-last-seat-result.png)

![R3-S03-E01-O1-last-seat-result.png](evidence-10-12-26/R3-capacity/R3-S03-E01-O1-last-seat-result.png)

[R3-S03-E02-loser-event-full.png](evidence-10-12-26/R3-capacity/R3-S03-E02-loser-event-full.png)

![R3-S03-E02-loser-event-full.png](evidence-10-12-26/R3-capacity/R3-S03-E02-loser-event-full.png)

[R3-S04-E01-O1-capacity-cutoff-closed.png](evidence-10-12-26/R3-capacity/R3-S04-E01-O1-capacity-cutoff-closed.png)

![R3-S04-E01-O1-capacity-cutoff-closed.png](evidence-10-12-26/R3-capacity/R3-S04-E01-O1-capacity-cutoff-closed.png)

</details>

### R4-attendance

Fixture 098513: before start check-in disabled; after start enabled; after check-in/reload checked-in 1, not-checked-in 0, attendance 100%.

<details>
<summary>Open 3 original images</summary>

[R4-S01-E01-prestart-owner-view.png](evidence-10-12-26/R4-attendance/R4-S01-E01-prestart-owner-view.png)

![R4-S01-E01-prestart-owner-view.png](evidence-10-12-26/R4-attendance/R4-S01-E01-prestart-owner-view.png)

[R4-S02-E01-started-before-checkin.png](evidence-10-12-26/R4-attendance/R4-S02-E01-started-before-checkin.png)

![R4-S02-E01-started-before-checkin.png](evidence-10-12-26/R4-attendance/R4-S02-E01-started-before-checkin.png)

[R4-S02-E02-after-first-checkin-reloaded.png](evidence-10-12-26/R4-attendance/R4-S02-E02-after-first-checkin-reloaded.png)

![R4-S02-E02-after-first-checkin-reloaded.png](evidence-10-12-26/R4-attendance/R4-S02-E02-after-first-checkin-reloaded.png)

</details>

### R5-session

P1 Sam Taylor, then P2 Riley Chen with different private history, then O1 Alex Morgan with Organizer navigation. Visible identities supported; cookie invalidation and delayed response timing not established by images.

<details>
<summary>Open 3 original images</summary>

[R5-S01-E01-P1-logged-in.png](evidence-10-12-26/R5-session/R5-S01-E01-P1-logged-in.png)

![R5-S01-E01-P1-logged-in.png](evidence-10-12-26/R5-session/R5-S01-E01-P1-logged-in.png)

[R5-S01-E02-P2-after-switch.png](evidence-10-12-26/R5-session/R5-S01-E02-P2-after-switch.png)

![R5-S01-E02-P2-after-switch.png](evidence-10-12-26/R5-session/R5-S01-E02-P2-after-switch.png)

[R5-S02-E01-O1-role-switch.png](evidence-10-12-26/R5-session/R5-S02-E01-O1-role-switch.png)

![R5-S02-E01-O1-role-switch.png](evidence-10-12-26/R5-session/R5-S02-E01-O1-role-switch.png)

</details>

### R6-ui

Desktop and 390px-wide mobile quota/history/capacity/attendance captures; visible focus outlines on inspected controls. Post-check-in mobile shows 100%. Full-page heights exceed viewport height by design; images do not measure DOM scrollWidth or establish exhaustive accessibility.

<details>
<summary>Open 9 original images</summary>

[R6-S01-quota-desktop-1440x1000.png](evidence-10-12-26/R6-ui/R6-S01-quota-desktop-1440x1000.png)

![R6-S01-quota-desktop-1440x1000.png](evidence-10-12-26/R6-ui/R6-S01-quota-desktop-1440x1000.png)

[R6-S01-quota-mobile-390x844.png](evidence-10-12-26/R6-ui/R6-S01-quota-mobile-390x844.png)

![R6-S01-quota-mobile-390x844.png](evidence-10-12-26/R6-ui/R6-S01-quota-mobile-390x844.png)

[R6-S02-history-desktop-1440x1000.png](evidence-10-12-26/R6-ui/R6-S02-history-desktop-1440x1000.png)

![R6-S02-history-desktop-1440x1000.png](evidence-10-12-26/R6-ui/R6-S02-history-desktop-1440x1000.png)

[R6-S02-history-mobile-390x844.png](evidence-10-12-26/R6-ui/R6-S02-history-mobile-390x844.png)

![R6-S02-history-mobile-390x844.png](evidence-10-12-26/R6-ui/R6-S02-history-mobile-390x844.png)

[R6-S03-capacity-desktop-1440x1000.png](evidence-10-12-26/R6-ui/R6-S03-capacity-desktop-1440x1000.png)

![R6-S03-capacity-desktop-1440x1000.png](evidence-10-12-26/R6-ui/R6-S03-capacity-desktop-1440x1000.png)

[R6-S03-capacity-mobile-390x844.png](evidence-10-12-26/R6-ui/R6-S03-capacity-mobile-390x844.png)

![R6-S03-capacity-mobile-390x844.png](evidence-10-12-26/R6-ui/R6-S03-capacity-mobile-390x844.png)

[R6-S04-attendance-checked-in-mobile-390x844.png](evidence-10-12-26/R6-ui/R6-S04-attendance-checked-in-mobile-390x844.png)

![R6-S04-attendance-checked-in-mobile-390x844.png](evidence-10-12-26/R6-ui/R6-S04-attendance-checked-in-mobile-390x844.png)

[R6-S04-attendance-desktop-1440x1000.png](evidence-10-12-26/R6-ui/R6-S04-attendance-desktop-1440x1000.png)

![R6-S04-attendance-desktop-1440x1000.png](evidence-10-12-26/R6-ui/R6-S04-attendance-desktop-1440x1000.png)

[R6-S04-attendance-mobile-390x844.png](evidence-10-12-26/R6-ui/R6-S04-attendance-mobile-390x844.png)

![R6-S04-attendance-mobile-390x844.png](evidence-10-12-26/R6-ui/R6-S04-attendance-mobile-390x844.png)

</details>

## Workflow

Issue #9/#116 remain open. Original issue description/tester reports preserved. No merge/release/deploy/activation or product retest performed for receipt. Earlier evidence.zip (10 historical Lab 6 images) is excluded from current candidate evidence.
