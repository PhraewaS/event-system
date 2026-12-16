# FD-02 authenticated readback - 13 December 2026

Parent #118. **[Reported scoped authenticated availability accepted by guluJa](https://github.com/PhraewaS/event-system/pull/128#pullrequestreview-6319004004); final cloud acceptance remains INCOMPLETE.** The structured receipt retains its original pre-review status as a dated capture. This is a new evidence supplement to the [reviewed preparation head0bba0db](https://github.com/PhraewaS/event-system/pull/128#pullrequestreview-6318882036), not a request to repeat that review. [Structured receipt](fd02-authenticated-readback.json) records observations and limits. No password, cookie, token or Secret payload is included.

## Where the deployed test accounts are

The local `.env` belongs to localhost and has a local DEMO_PASSWORD; it does not establish the deployed account password. The accepted [deployment record](../labs/lab-05/deployment.md) identifies reset execution `gather-demo-password-reset-sbk4n`, using **gather-demo-password version3**. The [Secret Manager version page](https://console.cloud.google.com/security/secret-manager/secret/gather-demo-password/versions?project=cpe334-omega-3) was read in the existing signed-in Console session: version3 Enabled; versions1/2 Disabled.

For authorized team access, open that page, select version3's **View secret value**, and use the matching JSON key privately on [Gather sign in](https://gather-75thi3dqbq-as.a.run.app/login):

| Account key | Existing synthetic login | This follow-up |
| --- | --- | --- |
| organizer | organizer@example.test | Sign-in, owned events, two rosters/reports observed |
| organizer2 | organizer2@example.test | Entry present; login not attempted |
| participant | participant@example.test | Sign-in and own existing registrations observed |
| participant2 | participant2@example.test | Entry present; login not attempted; existing row seen by owner |

The secret value was used in temporary browser memory for the documented destination, then cleared. Both temporary application sessions were signed out; the Secret viewer was closed. This locates existing credentials and uses them for reads; it does not reset passwords, run the reset/seed job, add a version or change permissions.

## Actual readback

Health/readiness at15:56:30+07 returned200/ok and200/ready/db connected. Organizer and Participant readback completed at16:03:15+07. Exact individual screen timestamps were not captured. Existing data was read through the visible UI; no business button was used.

| Existing event | Public/owner facts observed | Recording implication |
| --- | --- | --- |
| [S2-F06-89d0d06-20261202-OWNER](https://gather-75thi3dqbq-as.a.run.app/events/844754ff-a174-4917-b70a-cb480013edee) |18Dec18:00 start;17Dec18:00 deadline;capacity4/registered1/left3;attendance0 checked/1 not checked/0.00%;owner check-in disabled before start | Suitable for existing public/owner/participant reads. This event is not yet eligible for check-in; no new attendance action is claimed |
| [S2-FENCE-3e48a9e-20261129-OWNER](https://gather-75thi3dqbq-as.a.run.app/events/76457adb-f0f3-4245-bef9-3e566f9d136b) |11Dec14:00 start;10Dec12:00 deadline;capacity2/registered1/left1;attendance0/1/0.00%;capacity edit closed;check-in button available | Existing elapsed synthetic event can be shown read-only. No check-in was performed and no existing checked-in row was observed in these two reports |

Participant's My registrations linked the first event to existing registration `12007d79-e2b6-43aa-9ab4-7bd1fb738434`, UI status Confirmed. Owner roster showed its existing registered time as2December20:51+07. These are UI observations; raw timestamp precision, checkedInBy actor and same-database identity were not read.

At16:05:40+07, Cloud Run Console showed healthy gather/revision `gather-00017-6hd`/100% traffic, accepted image digest37dd0a…24dee62 and lifecycle flag=true. SQL connection referenced gather-pg and the runtime DB Secret reference was pinned atversion2. This reuses accepted image/source equivalence; configured connections do not prove the same database/OID or record persistence. UID/registry/build were not freshly checked.

## What remains in #118

- FD-02: scoped authenticated availability/owner roster-report and Participant readback now have actual evidence. Review6319004004 accepts this reported evidence within its scope; no new login or repeated readback is needed merely to record acceptance. Same-DB/config/record/attendance-actor baseline and one authorized persistence operation/comparison are still missing. No operation is performed under the current no-restart/no-deploy instruction.
- FD-03/04: project-filtered Docker reads failed because the engine pipe was unavailable. Full Compose remains NOT_VERIFIED and resource/retained-volume state NOT_CONFIRMED. No engine/container start-stop/restart/delete occurred.
- FD-06/07: use the existing reviewed230-second [script](demo-script.md) and the two observed fixture candidates to prepare the session. Domain rejection, new business transactions, eligible check-in and persistence claims still need their actual authorized evidence. No actual joint footage/YouTube/access/duration/timestamps is available from this readback. Final PDF/sign-off remain pending.
- FD-08/09/10: keep existing reviewed history and scoped decisions; later final docs promotion remains pending. No new defect or full-UAT/fence replay is inferred from this readback.

The approved report and reviewed preview patch/receipt remain unchanged. Keep PR128 **Draft**, #118/#127 **OPEN**; no restart, merge or deploy.
