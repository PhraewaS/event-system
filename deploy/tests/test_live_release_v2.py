"""RG-v2 synthetic proof/coordinator cases. No credentials, network or Cloud SQL."""
import copy
import json
import sys
import tempfile
import unittest
from datetime import timedelta
from pathlib import Path
from unittest.mock import Mock, patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verify_credential_fence import verify_bundle, canonical_hash
from test_credential_proof import fixture, NOW
from test_live_release_gate import Client, CONFIG, GATE_SHA
from live_release_gate import evaluate_live_release, configuration_from_environment
from live_release_client import GoogleLiveReleaseClient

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


def approve(b, t):
    p=b['currentProof']
    return {'approver':'synthetic-user','state':'APPROVED_EXECUTION','approvalRef':'synthetic:user-authorization',
        'approvedAt':stamp(-600),'operator':p['operator'],'targetHash':canonical_hash(b['request']),
        'currentProofHash':t['approved_hash'],'historicalHashes':copy.deepcopy(t['approved_historical_hashes']),
        'configReviewHash':CONFIG,'acceptedExecutionSha':GATE_SHA,'windowStart':p['windowStart'],'windowEnd':p['windowEnd']}


class V2Client(Client):
    def __init__(self,b,t):
        super().__init__(b['request']);self.policy=b['currentProof']['maintenancePolicy']
        self.authorization=approve(b,t);self.maintenance_changes={};self.maintenance_hook=None
        self.auth_hook=None
    def external_maintenance(self,target,policy):
        self.calls.append('maintenance')
        if self.maintenance_hook:self.maintenance_hook(self)
        return {'observedAt':stamp(),'service':target['service'],'serviceUid':'service-uid',
            'requiredIngress':policy['requiredIngress'],'observedIngress':'INGRESS_TRAFFIC_INTERNAL_ONLY',
            'coveredRoutes':policy['coveredRoutes'],**self.maintenance_changes}
    def execution_authorization(self):
        self.calls.append('authorization')
        if self.auth_hook:self.auth_hook(self)
        return self.authorization,'synthetic-operator'
    def registration_persistence(self,target,expected_ids):
        self.calls.append('persistence')
        return {'instance':target['instance_connection_name'],'database':target['database'],
            'expectedIds':sorted(expected_ids),'presentIds':sorted(expected_ids),'totalCount':len(expected_ids)}
    def activate(self,target,observation,*,authorize_now,token_operator=None):
        if token_operator!='synthetic-operator':raise AssertionError('PATCH operator not bound to approval')
        return super().activate(target,observation,authorize_now=authorize_now)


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
        'reviewers': ['synthetic-reviewer'], 'activation_approved': True,'execution_approvers':['synthetic-user']}
    repin(b, t)
    t['approved_execution_hash']=canonical_hash(approve(b,t))
    return b, t, V2Client(b,t)


class ReleaseV2(unittest.TestCase):
    def proof(self,b,t,now=NOW):
        keys=('approved_hash','accepted_implementation','reviewers','activation_approved',
              'approved_historical_hashes','approved_config_hash','accepted_gate_sha')
        return verify_bundle(b,**{k:t[k] for k in keys},now=now)

    def rejects(self,edit,*,repinned=False,execute=False):
        b,t,c=inputs_v2();edit(b,t,c)
        if repinned:
            repin(b,t);c.authorization=approve(b,t);t['approved_execution_hash']=canonical_hash(c.authorization)
        with self.assertRaises((ValueError,TypeError,KeyError)):
            evaluate_live_release(b,t,c,execute=execute,clock=lambda:NOW)
        self.assertNotIn('activate',c.calls)

    def test_RG05_aged_history_fresh_current_allows_live_decision_not_activation(self):
        b, t, c = inputs_v2()
        r = evaluate_live_release(b, t, c, clock=lambda: NOW)
        self.assertTrue(r['liveConfigurationVerified'])
        self.assertEqual(r['schemaVersion'],'CP_RELEASE_V2')
        self.assertFalse(r['activationExecuted'])
        self.assertNotIn('freeze-enter', c.calls)
        self.assertNotIn('activate', c.calls)

    def test_RG06_explicit_schema_dispatch_no_fallback_or_arbitrary_history(self):
        for v in ('CP_RELEASE_V1','UNKNOWN',None):
            self.rejects(lambda b,t,c:b.__setitem__('schemaVersion',v))
        for key in ('schemaVersion','historicalEvidence','currentProof'):
            self.rejects(lambda b,t,c:b.pop(key))
        self.rejects(lambda b,t,c:b['historicalEvidence']['fence']['body'].__setitem__('schemaVersion','arbitrary'),repinned=True)
        self.rejects(lambda b,t,c:b['historicalEvidence']['workflow']['body'].__setitem__('unknown',True),repinned=True)
        b,t=fixture();self.assertFalse(verify_bundle(b,**t)['releaseActivationAllowed'])

    def test_RG07_hash_tamper_untrusted_pins_attachment_and_locator(self):
        self.rejects(lambda b,t,c:b['historicalEvidence']['workflow']['body'].__setitem__('actor','tampered'))
        self.rejects(lambda b,t,c:t.__setitem__('approved_historical_hashes',None))
        self.rejects(lambda b,t,c:b['currentProof']['inventoryEvidence']['body']['statements'].append('changed'))
        self.rejects(lambda b,t,c:b.__setitem__('trustedPins',t))
        # Alternate locator is not a renewed body or authorization.
        b,t,c=inputs_v2();b['historicalEvidence']['workflow']['evidenceRef']='synthetic:alternate-same-content'
        self.proof(b,t)

    def test_RG08_review_author_operator_hash_and_history_chronology(self):
        for key,value in [('reviewer','synthetic-author'),('reviewer','synthetic-operator'),('state','COMMENTED'),
                          ('configReviewHash','sha256:'+'0'*64),('historicalHashes',{})]:
            self.rejects(lambda b,t,c:b['review'].__setitem__(key,value))
        self.rejects(lambda b,t,c:b['historicalEvidence']['workflow']['body'].__setitem__('observedAt',stamp(-90000)),repinned=True)
        self.rejects(lambda b,t,c:b['historicalEvidence']['fence']['body'].__setitem__('completedAt',stamp(1)),repinned=True)

    def test_RG09_current_proof_900_second_boundary(self):
        for seconds,valid in ((-900,True),(-900.001,False)):
            b,t,c=inputs_v2();p=b['currentProof'];p['verifiedAt']=stamp(seconds);p['windowStart']=stamp(-1200)
            for key in ('inventoryEvidence','continuityEvidence'):
                p[key]['body'].update(collectedAt=stamp(seconds),intervalEnd=stamp(seconds))
            repin(b,t)
            if valid:self.proof(b,t)
            else:
                with self.assertRaisesRegex(ValueError,'stale'):self.proof(b,t)

    def test_RG10_readback_300_second_boundary_and_order(self):
        for age in (300,300.001):
            b,t,c=inputs_v2();b['currentProof']['verifiedAt']=stamp(-500)
            for key in ('inventoryEvidence','continuityEvidence'):
                b['currentProof'][key]['body'].update(collectedAt=stamp(-500),intervalEnd=stamp(-500))
            b['review']['reviewedAt']=stamp(-400);b['readback']['observedAt']=stamp(-age);repin(b,t)
            if age==300:self.proof(b,t)
            else:
                with self.assertRaisesRegex(ValueError,'stale'):self.proof(b,t)
        for value in (True,None):self.rejects(lambda b,t,c:b['readback'].__setitem__('writesEnabled',value))
        for value in (stamp(1),stamp(-61)):
            self.rejects(lambda b,t,c:b['readback'].__setitem__('observedAt',value))

    def test_RG11_live_cloud_age_and_future_no_saved_report(self):
        for age in (60,60.001,-1):
            b,t,c=inputs_v2();c.cloud_changes={'observedAt':stamp(-age)}
            if age==60:evaluate_live_release(b,t,c,clock=lambda:NOW)
            else:
                with self.assertRaises(ValueError):evaluate_live_release(b,t,c,clock=lambda:NOW)
        b,t,c=inputs_v2()
        with self.assertRaises(AttributeError):evaluate_live_release(b,t,{'cloudFieldsMatch':True},clock=lambda:NOW)

    def test_RG12_window_end_equality_expiry_and_timezone(self):
        b,t,c=inputs_v2();b['currentProof']['windowEnd']=stamp();repin(b,t);self.proof(b,t)
        with self.assertRaises(ValueError):self.proof(b,t,NOW+timedelta(milliseconds=1))
        for value in ('2026-11-27T12:00:00',stamp(-601)):
            self.rejects(lambda b,t,c:b['currentProof'].__setitem__('windowEnd',value),repinned=True)

    def test_RG13_all_current_prerequisites_and_continuity_gaps_block(self):
        for check in CURRENT_CHECKS:
            for value in (False,None,1,'true'):
                self.rejects(lambda b,t,c:b['currentProof']['checks'].__setitem__(check,value),repinned=True)
        for evidence in ('inventoryEvidence','continuityEvidence'):
            self.rejects(lambda b,t,c:b['currentProof'][evidence]['body']['gaps'].append('unknown writer'),repinned=True)
        self.rejects(lambda b,t,c:b['currentProof']['continuityEvidence']['body'].__setitem__('intervalEnd',stamp(-121)),repinned=True)

    def test_RG14_live_sql_role_oid_all_database_sessions_and_profiles(self):
        for changes in ({'oldSessionCount':1},{'oldSessionCount':False},{'roles':{}},{'instance':'other'},
                        {'replacementProfilesVerified':False},{'migrationProfile':{}},{'oldMemberships':['cloudsqlsuperuser']}):
            self.rejects(lambda b,t,c:c.sql_changes.update(changes))

    def test_RG15_target_config_source_and_numeric_secret_binding(self):
        for key in inputs_v2()[0]['request']:
            self.rejects(lambda b,t,c:b['request'].__setitem__(key,{} if key=='roles' else b['request'][key]+'-other'))
        self.rejects(lambda b,t,c:c.cloud_changes.update(configReviewHash='sha256:'+'f'*64))
        self.rejects(lambda b,t,c:c.source.update(clean=False))
        self.rejects(lambda b,t,c:setattr(c,'digest','sha256:'+'f'*64))

    def test_RG16_later_legitimate_rows_not_compared_to_frozen_history(self):
        b,t,c=inputs_v2();before=canonical_hash(b['historicalEvidence'])
        b['currentProof']['continuityEvidence']['body']['statements'].append('Later legitimate registration synthetic-2, invariants verified')
        repin(b,t);self.proof(b,t);self.assertEqual(before,canonical_hash(b['historicalEvidence']))
        self.rejects(lambda b,t,c:b['currentProof']['continuityEvidence']['body']['gaps'].append('unexplained missing IDs'),repinned=True)
        self.rejects(lambda b,t,c:b['historicalEvidence']['workflow']['body'].__setitem__('registrationIdsAfter',['missing']),repinned=True)

    def test_RG17_backup_and_recovery_scope_must_remain_accepted(self):
        for key in ('backupAvailable','freezeAndRecoveryReady'):
            self.rejects(lambda b,t,c:b['currentProof']['checks'].__setitem__(key,False),repinned=True)
        self.rejects(lambda b,t,c:b['currentProof']['inventoryEvidence']['body'].__setitem__('sources',[]),repinned=True)

    def test_RG18_check_only_has_no_execution_record_locks_or_mutation(self):
        b,t,c=inputs_v2();c.authorization=None
        r=evaluate_live_release(b,t,c,clock=lambda:NOW)
        self.assertFalse(r['activationExecuted']);self.assertNotIn('authorization',c.calls)
        self.assertNotIn('freeze-enter',c.calls);self.assertNotIn('activate',c.calls);self.assertIn('maintenance',c.calls)
        self.rejects(lambda b,t,c:t.__setitem__('activation_approved',False))

    def test_RG19_final_cloud_drift_or_clock_expiry_stops(self):
        self.rejects(lambda b,t,c:c.second_cloud_changes.update(observed={'serviceEtag':'changed'}),execute=True)
        b,t,c=inputs_v2();timer=[NOW]
        def read(c):
            if 'freeze-enter' in c.calls:timer[0]=NOW+timedelta(hours=1)
        c.maintenance_hook=read
        with self.assertRaises(ValueError):evaluate_live_release(b,t,c,execute=True,clock=lambda:timer[0])
        self.assertNotIn('activate',c.calls)

    def test_RG20_success_once_and_uncertain_outcome_recovers_under_barrier(self):
        b,t,c=inputs_v2();r=evaluate_live_release(b,t,c,execute=True,clock=lambda:NOW)
        self.assertTrue(r['activationExecuted']);self.assertEqual(c.calls.count('activate'),1)
        self.assertEqual(c.calls[-1],'freeze-exit');self.assertGreaterEqual(c.calls.count('maintenance'),5)
        for flag in ('patch_error','post_ok','interrupt'):
            b,t,c=inputs_v2()
            if flag=='interrupt':c.patch_error='interrupt'
            else:setattr(c,flag,flag=='patch_error')
            with self.assertRaises((ValueError,KeyboardInterrupt)):evaluate_live_release(b,t,c,execute=True,clock=lambda:NOW)
            self.assertEqual(c.calls.count('activate'),1)
            self.assertLess(c.calls.index('wait-disabled-confirmed'),c.calls.index('freeze-exit'))

    def test_RG21_approval_each_binding_and_boundary_is_independent(self):
        for key in ('targetHash','currentProofHash','historicalHashes','configReviewHash','acceptedExecutionSha',
                    'operator','windowStart','windowEnd','state','approver','approvalRef','approvedAt'):
            for boundary in ('entry','barrier','pre-send'):
                b,t,c=inputs_v2()
                def mutate(c,key=key,boundary=boundary):
                    reached=boundary=='entry' or (boundary=='barrier' and 'freeze-enter' in c.calls) or (boundary=='pre-send' and 'barrier-checked' in c.calls)
                    if reached:c.authorization[key]=stamp(1) if key=='approvedAt' else ({} if key=='historicalHashes' else 'wrong')
                c.auth_hook=mutate
                with self.subTest(key=key,boundary=boundary):
                    with self.assertRaises((ValueError,TypeError)):evaluate_live_release(b,t,c,execute=True,clock=lambda:NOW)
                    self.assertNotIn('activate',c.calls)
        self.rejects(lambda b,t,c:setattr(c,'authorization',None),execute=True)

    def test_RG22_lost_or_unknown_maintenance_with_locks_never_sends(self):
        for boundary in ('entry','barrier','pre-send'):
            for change in ({'observedIngress':'INGRESS_TRAFFIC_ALL'},{'serviceUid':'wrong'},{'coveredRoutes':[]},
                           {'observedAt':stamp(-60.001)},{'observedAt':stamp(1)},{'active':True}):
                b,t,c=inputs_v2()
                def mutate(c):
                    if boundary=='entry' or (boundary=='barrier' and 'freeze-enter' in c.calls) or (boundary=='pre-send' and 'barrier-checked' in c.calls):
                        c.maintenance_changes.update(change)
                c.maintenance_hook=mutate
                with self.assertRaises(ValueError):evaluate_live_release(b,t,c,execute=True,clock=lambda:NOW)
                self.assertNotIn('activate',c.calls)
        b,t,c=inputs_v2();c.maintenance_changes={'observedAt':stamp(-60)}
        evaluate_live_release(b,t,c,clock=lambda:NOW)

    def test_RG22_loss_after_send_cannot_claim_success_and_recovers_before_release(self):
        b,t,c=inputs_v2()
        def mutate(c):
            if 'activate' in c.calls and 'wait-disabled-confirmed' not in c.calls:
                c.maintenance_changes={'observedIngress':'INGRESS_TRAFFIC_ALL'}
            else:c.maintenance_changes={}
        c.maintenance_hook=mutate
        with self.assertRaises(ValueError):evaluate_live_release(b,t,c,execute=True,clock=lambda:NOW)
        self.assertEqual(c.calls.count('activate'),1)
        self.assertLess(c.calls.index('wait-disabled-confirmed'),c.calls.index('freeze-exit'))

    def test_RG22_real_reader_fixed_get_stable_identity_ingress_routes_and_redaction(self):
        b,t,c=inputs_v2();real=GoogleLiveReleaseClient();policy=b['currentProof']['maintenancePolicy']
        service={'name':b['request']['service'],'uid':'service-uid','etag':'etag','generation':'2','observedGeneration':'2',
            'reconciling':False,'terminalCondition':{'state':'CONDITION_SUCCEEDED'},'ingress':'INGRESS_TRAFFIC_INTERNAL_ONLY',
            'uri':policy['coveredRoutes'][0],'traffic':[{'percent':100}],'trafficStatuses':[{'percent':100}],
            'template':{'env':'PRIVATE_SENTINEL'}}
        real.request=Mock(return_value=service)
        report=real.external_maintenance(b['request'],policy)
        self.assertNotIn('PRIVATE_SENTINEL',json.dumps(report));real.request.assert_called_once_with('https://run.googleapis.com/v2/'+b['request']['service'])
        for changes in ({'ingress':'INGRESS_TRAFFIC_ALL'},{'uid':'other'},{'reconciling':True},{'observedGeneration':'1'},
                        {'uri':'https://uncovered.a.run.app'},{'trafficStatuses':[{'percent':100,'tag':'old'}]}):
            real.request=Mock(return_value={**service,**changes})
            with self.assertRaises(ValueError):real.external_maintenance(b['request'],policy)

    def test_RG21_22_real_transport_rechecks_after_token_latency_before_patch(self):
        for mode in ('authorization','maintenance','clock'):
            b,t,c=inputs_v2();real=GoogleLiveReleaseClient();real.bind_target(b['request']);timer=[NOW]
            real.opener.open=Mock()
            real.verify_patch_token_operator=Mock()
            def token():
                if mode=='authorization':c.authorization['windowEnd']=stamp(1)
                if mode=='maintenance':c.maintenance_changes={'observedIngress':'INGRESS_TRAFFIC_ALL'}
                if mode=='clock':timer[0]=NOW+timedelta(hours=1)
                return 'synthetic-token'
            real.token=token
            def activate(target,observation,*,authorize_now,token_operator=None):
                body={'name':target['service'],'etag':'etag','template':{'revision':'','containers':[]},
                    'traffic':[{'type':'TRAFFIC_TARGET_ALLOCATION_TYPE_LATEST','percent':100}]}
                return real.request('https://run.googleapis.com/v2/'+target['service']+'?updateMask=template.containers%2Ctemplate.revision%2Ctraffic',
                                    method='PATCH',body=body,pre_send=authorize_now,token_operator=token_operator)
            c.activate=activate
            with self.assertRaises(ValueError):evaluate_live_release(b,t,c,execute=True,clock=lambda:timer[0])
            real.opener.open.assert_not_called();self.assertFalse(real.mutation_may_have_started)

    def test_RG21_operator_adapter_reloads_pinned_record_and_checks_actual_account(self):
        b,t,c=inputs_v2()
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'authorization.json';path.write_text(json.dumps(c.authorization),encoding='utf-8')
            real=GoogleLiveReleaseClient(approval_path=path,approval_hash=t['approved_execution_hash'],operator='synthetic-operator')
            real.command=Mock(return_value='synthetic-operator')
            self.assertEqual(real.execution_authorization()[0],c.authorization)
            real.command.return_value='other-operator'
            with self.assertRaises(ValueError):real.execution_authorization()
            real.command.return_value='synthetic-operator'
            path.write_text(json.dumps({**c.authorization,'state':'REVOKED'}),encoding='utf-8')
            with self.assertRaises(ValueError):real.execution_authorization()

    def test_RG22_recovery_waits_for_maintenance_not_only_disabled_state(self):
        b,t,c=inputs_v2();c.post_ok=False
        def maintenance_hook(c):
            if c.calls.count('wait-disabled-confirmed')==1:c.maintenance_changes={'observedIngress':'INGRESS_TRAFFIC_ALL'}
            else:c.maintenance_changes={}
        c.maintenance_hook=maintenance_hook
        with patch('live_release_gate.time.sleep') as sleep:
            with self.assertRaises(ValueError):evaluate_live_release(b,t,c,execute=True,clock=lambda:NOW)
        sleep.assert_called_once_with(2)
        self.assertEqual(c.calls.count('wait-disabled-confirmed'),2)
        self.assertEqual(c.calls[-1],'freeze-exit')

    def test_RG06_18_private_environment_dispatch_and_no_hosted_changes(self):
        # A trusted operator context supplies pins, not the untrusted envelope.
        from datetime import datetime,timezone
        actual=datetime.now(timezone.utc);delta=actual-NOW
        b,t,c=inputs_v2()
        def shift(v):
            if isinstance(v,dict):
                for key,value in v.items():
                    if isinstance(value,str) and key in ('verifiedAt','windowStart','windowEnd','reviewedAt','observedAt','completedAt','collectedAt','intervalStart','intervalEnd'):
                        v[key]=(datetime.fromisoformat(value)+delta).isoformat()
                    else:shift(value)
            elif isinstance(v,list):
                for item in v:shift(item)
        shift(b);repin(b,t);target=b['request']
        with tempfile.TemporaryDirectory() as folder:
            bundle=Path(folder)/'proof.json';bundle.write_text(json.dumps(b),encoding='utf-8')
            pins=Path(folder)/'trusted.json';pins.write_text(json.dumps({'historicalHashes':t['approved_historical_hashes'],
                'executionApprovers':t['execution_approvers']}),encoding='utf-8')
            env={'LIFECYCLE_DB_FENCE_METHOD':'CLOUDSQL_CREDENTIAL_RETIREMENT_V1','ROLLBACK':'true','ACTIVATE_LIFECYCLE':'true',
                'CP_FENCE_BUNDLE_PATH':str(bundle),'CP_APPROVED_PROOF_SHA256':t['approved_hash'],
                'CP_ACCEPTED_IMPLEMENTATION_SHA':GATE_SHA,'CP_APPROVED_REVIEWER':'synthetic-reviewer','CP_ACTIVATION_APPROVED':'true',
                'CP_ACCEPTED_RELEASE_GATE_SHA':GATE_SHA,'CP_APPROVED_CONFIG_SHA256':CONFIG,'CP_V2_TRUST_PATH':str(pins),
                'PROJECT_ID':target['project'],'REGION':target['instance_connection_name'].split(':')[1],
                'SERVICE_NAME':target['service'].split('/')[-1],'MIGRATE_JOB_NAME':target['job'].split('/')[-1],
                'IMAGE_TAG':target['image_sha'],'EXPECTED_IMAGE_DIGEST':target['image_digest']}
            self.assertFalse(configuration_from_environment(env)[2])
            for edit in ({'CP_CHECK_ONLY':'false'},{'CP_EXECUTE_APPROVED_ACTIVATION':'true'},
                         {'PROJECT_ID':'wrong'},{'CP_V2_TRUST_PATH':str(Path(__file__).resolve())}):
                with self.assertRaises(ValueError):configuration_from_environment({**env,**edit})
            self.assertTrue(configuration_from_environment({**env,'CP_CHECK_ONLY':'false',
                'CP_EXECUTE_APPROVED_ACTIVATION':'true','CP_EXECUTION_APPROVAL_SHA256':t['approved_execution_hash']})[2])


if __name__ == '__main__': unittest.main(verbosity=2)
