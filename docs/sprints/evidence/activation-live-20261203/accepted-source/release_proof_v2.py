"""RG-v2 pure validation. Trusted pins/approvals are supplied separately.

History adapters have explicit normalized schemas; this module does not convert
an operational summary into reviewed proof or claim it collected Cloud facts.
"""
import re
from datetime import datetime, timezone
from urllib.parse import urlsplit
from verify_credential_fence import CHECKS, METHOD, canonical_hash, instant, require, validate_target

SCHEMA = 'CP_RELEASE_V2'
CURRENT_CHECKS = {
    'contractAndImplementationAccepted', 'currentWindowApproved', 'freezeAndRecoveryReady',
    'backupAvailable', 'inventoryComplete', 'legacyPathsStillFenced', 'replacementSecretIsolationVerified',
    'replacementAndMigrationProfilesVerified', 'oldSessionsZero', 'historicalJourneyAndAccessAccepted',
    'targetAndConfigurationMatch',
}


def exact(value, keys, message):
    require(isinstance(value, dict) and set(value) == set(keys.split()), message)


def text(value):
    require(isinstance(value, str) and bool(value.strip()) and value == value.strip(), 'Nonempty scoped text required.')


def digest(value):
    require(isinstance(value, str) and re.fullmatch(r'sha256:[0-9a-f]{64}', value), 'Canonical SHA256 required.')


def sha(value):
    require(isinstance(value, str) and re.fullmatch(r'[0-9a-f]{40}', value), 'Accepted source SHA required.')


def strings(value):
    require(isinstance(value, list) and bool(value) and all(isinstance(v, str) and v.strip() == v and bool(v) for v in value)
            and len(set(value)) == len(value), 'Nonempty unique scoped list required.')


def history_hashes(value):
    exact(value, 'fence workflow', 'Exact historical hash pins required.')
    for v in value.values(): digest(v)


def attachment(value):
    exact(value, 'body hash evidenceRef', 'Invalid evidence attachment.')
    require(isinstance(value['body'], dict), 'Evidence body required.')
    digest(value['hash']); text(value['evidenceRef'])
    require(canonical_hash(value['body']) == value['hash'], 'Evidence content/hash mismatch.')
    return value['body']


def validate_maintenance_policy(policy, target):
    exact(policy, 'method service serviceUid requiredIngress coveredRoutes', 'Invalid maintenance policy.')
    require(policy['method'] == 'CLOUD_RUN_INGRESS_INTERNAL_V1' and policy['service'] == target['service']
            and policy['requiredIngress'] == 'INGRESS_TRAFFIC_INTERNAL_ONLY', 'Unsupported/unbound maintenance policy.')
    text(policy['serviceUid']); strings(policy['coveredRoutes'])
    for route in policy['coveredRoutes']:
        parsed = urlsplit(route)
        require(parsed.scheme == 'https' and parsed.hostname and not parsed.username and not parsed.password
                and not parsed.query and not parsed.fragment and parsed.port in (None, 443), 'Invalid public route inventory.')


def validate_fence(body, target, now):
    exact(body, 'schemaVersion proof completedAt eventEvidence', 'Unsupported historical fence artifact shape.')
    require(body['schemaVersion'] == 'CP_FENCE_HISTORY_V2', 'Unsupported historical fence schema.')
    p = body['proof']
    exact(p, 'method author operator implementationSha verifiedAt windowStart windowEnd target checks '
          'oldCredentialPositiveControl oldCredentialSqlstate retiredSessionCount oldRoleAttributes oldMemberships migrationProfile',
          'Invalid historical fence fields.')
    validate_target(p['target'])
    # Fence facts concern the same DB/credential identities, not the application
    # version later deployed over them. Keep the full old event/hash immutable;
    # validate_workflow and current/live approvals still bind the new image.
    release_fields = {'image_sha', 'image_digest', 'pre_activation_revision'}
    require({k: v for k, v in p['target'].items() if k not in release_fields}
            == {k: v for k, v in target.items() if k not in release_fields},
            'Historical fence database/identity scope mismatch.')
    require(p['method'] == METHOD, 'Unsupported historical method.')
    for key in ('author', 'operator'): text(p[key])
    require(p['operator'] not in {r['name'] for r in target['roles'].values()}, 'Accountable human operator required.')
    sha(p['implementationSha'])
    start, verified, completed, end = map(instant, (p['windowStart'], p['verifiedAt'], body['completedAt'], p['windowEnd']))
    require(start <= verified <= completed <= end and end > start and completed <= now, 'Invalid historical event chronology.')
    require(isinstance(p['checks'], dict) and set(p['checks']) == CHECKS and all(v is True for v in p['checks'].values()),
            'Incomplete historical fence facts.')
    require(p['oldCredentialPositiveControl'] is True and p['oldCredentialSqlstate'] == '28P01'
            and type(p['retiredSessionCount']) is int and p['retiredSessionCount'] == 0, 'Historical rejection/session control invalid.')
    exact(p['oldRoleAttributes'], 'login createrole createdb', 'Actual historical flags required.')
    require(all(type(v) is bool for v in p['oldRoleAttributes'].values()), 'Invalid historical role flags.')
    require(isinstance(p['oldMemberships'], list) and all(isinstance(v, str) and v for v in p['oldMemberships'])
            and 'cloudsqlsuperuser' not in p['oldMemberships'], 'Historical privileged membership remains.')
    profile = p['migrationProfile']
    exact(profile, 'ownerRole set admin inherit privilegedPathReviewed', 'Historical migration profile required.')
    require(profile['ownerRole'] == target['roles']['old']['name'] and profile['set'] is True and profile['admin'] is False
            and type(profile['inherit']) is bool and profile['privilegedPathReviewed'] is True, 'Historical owner path unreviewed.')
    evidence = body['eventEvidence']
    exact(evidence, 'management inFlight baselineBeforeHash baselineAfterHash', 'Historical event evidence required.')
    text(evidence['management']); text(evidence['inFlight'])
    digest(evidence['baselineBeforeHash']); digest(evidence['baselineAfterHash'])
    require(evidence['baselineBeforeHash'] == evidence['baselineAfterHash'], 'Historical frozen baseline changed.')
    return p, completed


def validate_workflow(body, target, completed, now):
    exact(body, 'schemaVersion target sourceSha actor observedAt checks evidenceRefs registrationIdsBefore registrationIdsAfter scope',
          'Unsupported historical workflow artifact shape.')
    require(body['schemaVersion'] == 'CP_WORKFLOW_HISTORY_V2', 'Unsupported workflow schema.')
    validate_target(body['target'])
    require(body['target'] == target and body['sourceSha'] == target['image_sha'], 'Workflow candidate/target mismatch.')
    text(body['actor']); strings(body['evidenceRefs']); strings(body['scope'])
    exact(body['checks'], 'normalJourney persistence accessRestrictions', 'Workflow coverage required.')
    require(all(v is True for v in body['checks'].values()) and completed <= instant(body['observedAt']) <= now,
            'Workflow result/chronology invalid.')
    strings(body['registrationIdsBefore']); strings(body['registrationIdsAfter'])
    require(set(body['registrationIdsBefore']) <= set(body['registrationIdsAfter']), 'Workflow persistence evidence inconsistent.')


def validate_attestation(value, current, completed, *, continuity=False):
    body = attachment(value)
    exact(body, 'schemaVersion collectedAt intervalStart intervalEnd resources operator sources statements gaps',
          'Unsupported current attestation shape.')
    require(body['schemaVersion'] == 'CP_CURRENT_ATTESTATION_V2' and body['operator'] == current['operator'],
            'Attestation identity/schema mismatch.')
    for key in ('resources', 'sources', 'statements'): strings(body[key])
    require(body['gaps'] == [], 'Unresolved inventory/continuity gaps.')
    required = {current['target'][k] for k in ('service', 'job', 'instance_connection_name')}
    require(required <= set(body['resources']), 'Current attestation resource coverage missing.')
    start, end, collected, verified = map(instant, (body['intervalStart'], body['intervalEnd'], body['collectedAt'], current['verifiedAt']))
    require(start <= end <= collected <= verified, 'Invalid current attestation time coverage.')
    if continuity: require(start <= completed and end >= verified, 'Continuity interval has a gap.')


def verify_v2(bundle, *, approved_hash, accepted_implementation, reviewers, activation_approved,
              approved_historical_hashes, approved_config_hash, accepted_gate_sha, now=None):
    clock = now or datetime.now(timezone.utc)
    require(activation_approved is True, 'Explicit decision-only authorization required.')
    exact(bundle, 'schemaVersion historicalEvidence currentProof review readback request', 'Invalid V2 envelope.')
    require(bundle['schemaVersion'] == SCHEMA, 'Unsupported release schema.')
    target = bundle['request']; validate_target(target)
    p, review, rb = bundle['currentProof'], bundle['review'], bundle['readback']
    exact(p, 'author operator implementationSha verifiedAt windowStart windowEnd historicalHashes target configReviewHash checks '
          'inventoryEvidence continuityEvidence maintenancePolicy', 'Invalid current proof fields.')
    digest(approved_hash); digest(approved_config_hash); sha(accepted_implementation); sha(accepted_gate_sha)
    history_hashes(approved_historical_hashes)
    require(canonical_hash(p) == approved_hash and p['configReviewHash'] == approved_config_hash
            and p['historicalHashes'] == approved_historical_hashes, 'Current content differs from trusted pins.')
    require(p['implementationSha'] == accepted_implementation == accepted_gate_sha, 'Unaccepted current gate source.')
    text(p['author']); text(p['operator'])
    require(p['operator'] not in {r['name'] for r in target['roles'].values()}, 'Human operator identity required.')
    exact(review, 'reviewer state currentProofHash historicalHashes configReviewHash reviewedAt', 'Invalid current review.')
    require(isinstance(reviewers, (list, tuple)) and review['reviewer'] in reviewers and review['state'] == 'APPROVED'
            and review['reviewer'] not in (p['author'], p['operator']), 'Independent current content review required.')
    require(review['currentProofHash'] == approved_hash and review['historicalHashes'] == approved_historical_hashes
            and review['configReviewHash'] == approved_config_hash, 'Review hashes do not bind trusted contents.')
    exact(rb, 'observedAt writesEnabled target', 'Invalid current readback.')
    for item in (p['target'], rb['target']): validate_target(item)
    require(p['target'] == rb['target'] == target, 'Current/readback/request target mismatch.')
    start, verified, reviewed, observed, end = map(instant, (p['windowStart'], p['verifiedAt'], review['reviewedAt'], rb['observedAt'], p['windowEnd']))
    require(start <= verified <= reviewed <= observed <= clock <= end and end > start, 'Invalid/expired current window.')
    require((clock-verified).total_seconds() <= 900 and (clock-observed).total_seconds() <= 300 and rb['writesEnabled'] is False,
            'Current proof/readback stale or lifecycle enabled.')
    require(isinstance(p['checks'], dict) and set(p['checks']) == CURRENT_CHECKS and all(v is True for v in p['checks'].values()),
            'Incomplete/failed/unknown current prerequisites.')
    exact(bundle['historicalEvidence'], 'fence workflow', 'Historical evidence required.')
    history = bundle['historicalEvidence']
    for key in ('fence', 'workflow'):
        attachment(history[key]); require(history[key]['hash'] == approved_historical_hashes[key], 'Untrusted historical content.')
    old, completed = validate_fence(history['fence']['body'], target, verified)
    validate_workflow(history['workflow']['body'], target, completed, verified)
    validate_attestation(p['inventoryEvidence'], p, completed)
    validate_attestation(p['continuityEvidence'], p, completed, continuity=True)
    validate_maintenance_policy(p['maintenancePolicy'], target)
    return {'decision': 'allow_activation', 'method': METHOD, 'schemaVersion': SCHEMA, 'proofHash': approved_hash,
            'cloudOperations': 0, 'retiredLoginDisabled': not old['oldRoleAttributes']['login'],
            'scope': 'OFFLINE_ATTESTATION_COMPARISON_ONLY', 'liveConfigurationVerified': False, 'releaseActivationAllowed': False}


def verify_execution_approval(bundle, trust, authorization, *, source, operator, now):
    """Caller must obtain authorization from its trusted approval channel, not evidence JSON."""
    exact(authorization, 'approver state approvalRef approvedAt operator targetHash currentProofHash historicalHashes '
          'configReviewHash acceptedExecutionSha windowStart windowEnd', 'Bound execution authorization required.')
    digest(trust.get('approved_execution_hash'))
    require(canonical_hash(authorization)==trust['approved_execution_hash'], 'Execution authorization content changed/revoked.')
    p = bundle['currentProof']
    require(authorization['approver'] in trust.get('execution_approvers', ()) and authorization['state'] == 'APPROVED_EXECUTION',
            'Execution authorization missing/revoked/untrusted.')
    text(authorization['approvalRef']); text(operator)
    require(authorization['operator'] == operator == p['operator'], 'Execution operator mismatch.')
    expected = {'targetHash': canonical_hash(bundle['request']), 'currentProofHash': trust['approved_hash'],
        'historicalHashes': trust['approved_historical_hashes'], 'configReviewHash': trust['approved_config_hash'],
        'acceptedExecutionSha': trust['accepted_gate_sha'], 'windowStart': p['windowStart'], 'windowEnd': p['windowEnd']}
    require(all(authorization[k] == v for k, v in expected.items()), 'Execution authorization target/hash/source/window mismatch.')
    require(source == {'sha': trust['accepted_gate_sha'], 'clean': True}, 'Execution source mismatch.')
    require(instant(authorization['approvedAt']) <= now and instant(authorization['windowStart']) <= now <= instant(authorization['windowEnd']),
            'Execution authorization outside approved time.')
