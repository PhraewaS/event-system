# Manual recovery proposal — not execution approval

Original operation succeeded. Revision17 is ready/traffic100/flagtrue but public ingress remains INTERNAL_ONLY and the executor holds six SHARE locks. The coordinator did NOT return activation_verified.

Root cause: baseline/current Service.template container name is absent; baseline/current Revision container name is gather-1. Core compares Service.template.containers directly to Revision.containers, so the generated name makes exact cross-resource equality false. Same-resource comparisons retain ALL fields, including name, and only permit the originally approved flag/revision/traffic transition. See recovery-same-resource-verification.json and raw before/after objects. Google documents optional/generated container names at https://docs.cloud.google.com/run/docs/reference/yaml/v1 and the v2 field at https://docs.cloud.google.com/run/docs/reference/rest/v2/Container . This corroborates the shape; it does not authorize recovery or certify every behavior.

Preferred proposal is manual adoption of the independently verified enabled revision, NOT an automatic coordinator success. It is an explicit exception to automatic recovery's disabled-state wait, so independent review and a NEW actual user recovery approval are required. Exact process45968/creationtime/stageclaim and barrierbackend841776 are identified; no process/session has been stopped.

Review MANUAL-RECOVERY-PROPOSAL.json for the complete action boundary and fallback. Future cleanup is limited to that one own operator process and its barrier, after fresh exact outcome verification. No other sessions, no SQL data/schema writes, no lifecycle retry, no core hotpatch. Public ingress stays internal until the user explicitly approves and fresh recovery conditions pass. If scope not accepted, propose separately approved rollbackfalse, never perform it automatically.

CurrentProof/readback/pre-execution timestamps are retained as event evidence, not refreshed to claim a new activation. Recovery observations have their own real collection times. This packet does not create an approval, send PATCH, close sessions or release locks.
