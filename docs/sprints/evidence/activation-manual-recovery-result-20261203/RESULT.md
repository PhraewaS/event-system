# Lifecycle activation: manual recovery result

Completed 4 December 2026 at 00:01:55 (UTC+7), within the separately approved recovery-only deadline of 00:15. Original execution/proof timestamps remain unchanged.

- Exact local coordinator 45968 was stopped after fresh process, creation time, claim, network and database barrier verification. Backend 841776 and all six relevant SHARE locks were then confirmed absent. No SQL session-termination command was used.
- The original activation operation succeeded. Revision gather-00017-6hd is Ready, lifecycle=true and receives 100% traffic using the same image and configuration approved for activation.
- One etag-conditional ingress-only restoration succeeded. Ingress is ALL. GET /events and /ready returned HTTP 200 on both service hosts (four checks).
- The coordinator did not return activation_verified: its postcheck compares Service and Revision container representations, including an automatically generated container name. Same-resource full comparisons passed without removing container fields. This result is MANUAL_RECOVERY_VERIFIED_ENABLED, not an automatic coordinator success.
- No repeated lifecycle PATCH, build, migration, password/role/IAM/WIF/variable change or business-data acceptance test was performed during recovery.

Independent scope review: https://github.com/PhraewaS/event-system/issues/8#issuecomment-7385548789
Approved plan: sha256:bb4a4912b55bb955c64548ac758df707409bd50b82a1ced57e4b87dac6d7d0bc

Issue #8 remains open. Remaining work is targeted cancel/reactivate acceptance under appropriate authorization, and a reviewed correction with regression tests for the coordinator postcheck. Historical fence/UAT need not be repeated.
