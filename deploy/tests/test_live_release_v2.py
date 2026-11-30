"""RG-v2 synthetic proof/coordinator cases. No credentials, network or Cloud SQL."""
import copy
import json
import sys
import unittest
from datetime import timedelta
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verify_credential_fence import verify_bundle, canonical_hash
from test_credential_proof import fixture, NOW
from test_live_release_gate import Client, CONFIG, GATE_SHA
from live_release_gate import evaluate_live_release

CURRENT_CHECKS = ('contractAndImplementationAccepted', 'currentWindowApproved', 'freezeAndRecoveryReady',
    'backupAvailable', 'inventoryComplete', 'legacyPathsStillFenced', 'replacementSecretIsolationVerified',
    'replacementAndMigrationProfilesVerified', 'oldSessionsZero', 'historicalJourneyAndAccessAccepted',
    'targetAndConfigurationMatch')


def stamp(seconds=0):
    return (NOW + timedelta(seconds=seconds)).isoformat()


def repin(b, t):
    hashes = {k: canonical_hash(v['body']) for k, v in b['historicalEvidence'].items()}
    for k, digest in hashes.items(): b['historicalEvidence'][k]['hash'] = digest
    b['currentProof']['historicalHashes'] = copy.deepcopy(hashes)
    for k in ('inventoryEvidence', 'continuityEvidence'):
        b['currentProof'][k]['hash'] = canonical_hash(b['currentProof'][k]['body'])
    digest = canonical_hash(b['currentProof'])
    b['review'].update(currentProofHash=digest, historicalHashes=copy.deepcopy(hashes), configReviewHash=CONFIG)
    t.update(approved_hash=digest, approved_historical_hashes=copy.deepcopy(hashes))
    return b, t


def inputs_v2():
    historical, _ = fixture(NOW - timedelta(days=1))
    target = copy.deepcopy(historical['request'])
    fence = {'schemaVersion': 'CP_FENCE_HISTORY_V2', 'proof': historical['proof'],
        'completedAt': stamp(-86460), 'eventEvidence': {
            'management': 'synthetic:management', 'inFlight': 'synthetic:in-flight',
            'baselineBeforeHash': 'sha256:'+'a'*64, 'baselineAfterHash': 'sha256:'+'a'*64}}
    workflow = {'schemaVersion': 'CP_WORKFLOW_HISTORY_V2', 'target': copy.deepcopy(target),
        'sourceSha': target['image_sha'], 'actor': 'synthetic-participant', 'observedAt': stamp(-86000),
        'checks': dict.fromkeys(('normalJourney', 'persistence', 'accessRestrictions'), True),
        'evidenceRefs': ['synthetic:workflow'], 'registrationIdsBefore': ['synthetic-registration-1'],
        'registrationIdsAfter': ['synthetic-registration-1'], 'scope': ['normal-journey', 'ownership']}
    scoped = {'schemaVersion': 'CP_CURRENT_ATTESTATION_V2', 'collectedAt': stamp(-120),
        'intervalStart': fence['completedAt'], 'intervalEnd': stamp(-120),
        'resources': [target['service'], target['job'], target['instance_connection_name']],
        'operator': 'synthetic-operator', 'sources': ['synthetic:operator-audit'],
        'statements': ['Synthetic reviewed inventory/continuity and recovery scope'], 'gaps': []}
    body = {'author': 'synthetic-author', 'operator': 'synthetic-operator', 'implementationSha': GATE_SHA,
        'verifiedAt': stamp(-120), 'windowStart': stamp(-600), 'windowEnd': stamp(600),
        'historicalHashes': {}, 'target': target, 'configReviewHash': CONFIG,
        'checks': dict.fromkeys(CURRENT_CHECKS, True),
        'inventoryEvidence': {'body': copy.deepcopy(scoped), 'hash': '', 'evidenceRef': 'synthetic:inventory'},
        'continuityEvidence': {'body': copy.deepcopy(scoped), 'hash': '', 'evidenceRef': 'synthetic:continuity'},
        'maintenancePolicy': {'method': 'CLOUD_RUN_INGRESS_INTERNAL_V1', 'service': target['service'],
            'serviceUid': 'service-uid', 'requiredIngress': 'INGRESS_TRAFFIC_INTERNAL_ONLY',
            'coveredRoutes': ['https://synthetic-gather.a.run.app']}}
    b = {'schemaVersion': 'CP_RELEASE_V2', 'historicalEvidence': {
        'fence': {'body': fence, 'hash': '', 'evidenceRef': 'synthetic:fence'},
        'workflow': {'body': workflow, 'hash': '', 'evidenceRef': 'synthetic:workflow'}},
        'currentProof': body, 'review': {'reviewer': 'synthetic-reviewer', 'state': 'APPROVED',
            'currentProofHash': '', 'historicalHashes': {}, 'configReviewHash': CONFIG, 'reviewedAt': stamp(-60)},
        'readback': {'observedAt': stamp(), 'writesEnabled': False, 'target': copy.deepcopy(target)},
        'request': copy.deepcopy(target)}
    t = {'approved_hash': '', 'approved_historical_hashes': {}, 'accepted_implementation': GATE_SHA,
        'accepted_gate_sha': GATE_SHA, 'approved_config_hash': CONFIG,
        'reviewers': ['synthetic-reviewer'], 'activation_approved': True}
    repin(b, t)
    return b, t, Client(target)


class ReleaseV2(unittest.TestCase):
    def test_RG05_aged_history_fresh_current_allows_live_decision_not_activation(self):
        b, t, c = inputs_v2()
        r = evaluate_live_release(b, t, c, clock=lambda: NOW)
        self.assertTrue(r['liveConfigurationVerified'])
        self.assertFalse(r['activationExecuted'])
        self.assertNotIn('freeze-enter', c.calls)
        self.assertNotIn('activate', c.calls)


if __name__ == '__main__': unittest.main(verbosity=2)
