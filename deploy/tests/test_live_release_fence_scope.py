"""Historical DB fence reuse; matched by existing CI test_live_release*.py discovery."""
import copy
import unittest
from test_live_release_v2 import inputs_v2,repin,V2Client,NOW
from live_release_gate import evaluate_live_release
from verify_credential_fence import canonical_hash


def next_release():
    b,t,_=inputs_v2()
    # Preserve the actual old event, its image/revision, timestamp and trusted hash.
    original=copy.deepcopy(b['historicalEvidence']['fence'])
    new=copy.deepcopy(b['request'])
    new.update(image_sha='b'*40,image_digest='sha256:'+'c'*64,
               pre_activation_revision='next-reviewed-revision')
    b['request']=copy.deepcopy(new);b['currentProof']['target']=copy.deepcopy(new)
    b['readback']['target']=copy.deepcopy(new)
    workflow=b['historicalEvidence']['workflow']['body']
    workflow['target']=copy.deepcopy(new);workflow['sourceSha']=new['image_sha']
    # This represents separately executed/reviewed new-candidate workflow evidence,
    # not a re-labelled old workflow. All values remain synthetic test fixtures.
    workflow['evidenceRefs']=['synthetic:new-release-workflow']
    repin(b,t)
    assert b['historicalEvidence']['fence']==original
    client=V2Client(b,t)
    t['approved_execution_hash']=canonical_hash(client.authorization)
    return b,t,client


class FenceReleaseScope(unittest.TestCase):
    def proof(self,b,t):
        keys=('approved_hash','accepted_implementation','reviewers','activation_approved',
              'approved_historical_hashes','approved_config_hash','accepted_gate_sha')
        from verify_credential_fence import verify_bundle
        return verify_bundle(b,**{k:t[k] for k in keys},now=NOW)

    def test_same_database_new_reviewed_image_reuses_unchanged_fence(self):
        b,t,c=next_release();old=copy.deepcopy(b['historicalEvidence']['fence'])
        result=evaluate_live_release(b,t,c,execute=False,clock=lambda:NOW)
        self.assertTrue(result['liveConfigurationVerified'])
        self.assertFalse(result['activationExecuted'])
        self.assertNotIn('activate',c.calls);self.assertNotIn('freeze-enter',c.calls)
        self.assertEqual(b['historicalEvidence']['fence'],old)

    def test_non_image_fence_scope_changes_still_reject(self):
        for key in ('database','instance_connection_name','service','job','runtime_service_account',
                    'migrator_service_account','runtime_secret_version','migrator_secret_version','roles'):
            with self.subTest(key=key):
                b,t,c=next_release()
                target=b['historicalEvidence']['fence']['body']['proof']['target']
                if key=='roles':target['roles']['runtime']['oid']+=100
                elif key=='instance_connection_name':target[key]=target[key]+'-other'
                elif key.endswith('secret_version'):target[key]=target[key].rsplit('/',1)[0]+'/99'
                elif key.endswith('service_account'):target[key]='other-'+target[key]
                else:target[key]+='_other' if key=='database' else '-other'
                repin(b,t)
                with self.assertRaises(ValueError):self.proof(b,t)
                self.assertNotIn('activate',c.calls)

    def test_old_workflow_does_not_verify_new_candidate(self):
        b,t,c=next_release()
        b['historicalEvidence']['workflow']['body']['target']=copy.deepcopy(b['historicalEvidence']['fence']['body']['proof']['target'])
        b['historicalEvidence']['workflow']['body']['sourceSha']=b['historicalEvidence']['workflow']['body']['target']['image_sha']
        repin(b,t)
        with self.assertRaises(ValueError):self.proof(b,t)

    def test_unapproved_history_change_and_live_image_drift_reject(self):
        b,t,c=next_release()
        b['historicalEvidence']['fence']['body']['proof']['target']['image_sha']='d'*40
        with self.assertRaises(ValueError):self.proof(b,t)
        b,t,c=next_release();c.digest='sha256:'+'f'*64
        with self.assertRaises(ValueError):evaluate_live_release(b,t,c,execute=False,clock=lambda:NOW)
        self.assertNotIn('activate',c.calls)

    def test_execution_approval_remains_bound_to_new_candidate(self):
        b,t,c=next_release()
        result=evaluate_live_release(b,t,c,execute=True,clock=lambda:NOW)
        self.assertTrue(result['activationExecuted']);self.assertEqual(c.calls.count('activate'),1)
        b,t,c=next_release()
        c.authorization['targetHash']=canonical_hash(b['historicalEvidence']['fence']['body']['proof']['target'])
        t['approved_execution_hash']=canonical_hash(c.authorization)
        with self.assertRaises(ValueError):evaluate_live_release(b,t,c,execute=True,clock=lambda:NOW)
        self.assertNotIn('activate',c.calls)

if __name__=='__main__':unittest.main()
