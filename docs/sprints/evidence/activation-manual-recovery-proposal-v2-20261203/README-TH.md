# Manual recovery proposal v2 — still no recovery authorization

Addresses reviewer#7385223090 only: full process/stage/time/query/lock/network attribution, and explicit failure/deadline stop matrix. Direct proxy-port mapping is unavailable (PostgreSQLclient_addrNULL/client_port-1); this limit is stated, never invented. Cleanup targets only the precisely identified own local process, not a SQLbackend PID. Independent acceptance of this bounded attribution remains required; any uncertainty stops.

The original b783plan and userconditionalapproval are retained as history, not silently rebound. Version2 requests separate user approval and, because of actual recovery delay, a recovery-only window ending4December00:15. The original currentProof/execution22:40–23:55 window and actualevent times are NOT changed. Without a new recovery-window approval,23:55 remains the stop point for additional cleanup/writes.

See backendAttribution/failureStops in MANUAL-RECOVERY-PROPOSAL.json and actualread-only evidence. No process/session/lock has been stopped/released; no new lifecycle PATCH/publicrestoration/rollback occurred. Do not call this coordinator success. No historicalfence/UAT rerun or corehotpatch.
