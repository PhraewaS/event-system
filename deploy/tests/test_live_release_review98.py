"""Review #98 regression: local doubles only, never Google credentials or APIs."""
import io
import json
import sys
import unittest
from datetime import timedelta
from pathlib import Path
from unittest.mock import Mock
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from live_release_client import GoogleLiveReleaseClient
from live_release_gate import evaluate_live_release
from test_live_release_v2 import inputs_v2, NOW


def response(value):
    return io.BytesIO(json.dumps(value).encode())


def patch_body(t):
    return {'name':t['service'],'etag':'etag','template':{'revision':'','containers':[]},
        'traffic':[{'type':'TRAFFIC_TARGET_ALLOCATION_TYPE_LATEST','percent':100}]}


def setup():
    b,t,c=inputs_v2()
    expected=b['historicalEvidence']['workflow']['body']['registrationIdsAfter']
    c.registration_persistence=Mock(return_value={'instance':b['request']['instance_connection_name'],
        'database':b['request']['database'],'expectedIds':expected,'presentIds':expected,'totalCount':len(expected)})
    return b,t,c


class Review98(unittest.TestCase):
    def test_R9801_actual_activate_forwards_approval_operator_to_patch_transport(self):
        b,_,_=setup();t=b['request'];real=GoogleLiveReleaseClient()
        old={'etag':'etag','uid':'uid','template':{'containers':[{'env':[{'name':'REGISTRATION_LIFECYCLE_WRITES_ENABLED','value':'false'}]}]}}
        old['latestReadyRevision']=t['service']+'/revisions/old'
        old_revision={'name':old['latestReadyRevision'],**old['template'],'conditions':[{'type':'Ready','state':'CONDITION_SUCCEEDED'}]}
        op={'name':t['service'].split('/services/')[0]+'/operations/synthetic-98','done':True,'response':{'name':t['service']}}
        real.request=Mock(side_effect=[old,old_revision,op,{}])
        real.activate(t,{'observed':{'serviceEtag':'etag','serviceUid':'uid','servingRevision':old['latestReadyRevision']}},authorize_now=lambda:None,token_operator='synthetic-operator')
        patch_call=real.request.call_args_list[2]
        self.assertEqual(patch_call.kwargs['method'],'PATCH')
        self.assertEqual(patch_call.kwargs['token_operator'],'synthetic-operator')

    def test_R9801_same_verified_bearer_is_sent_once_after_identity_check(self):
        b,_,_=setup();real=GoogleLiveReleaseClient(operator='synthetic-operator');real.bind_target(b['request'])
        real.token=Mock(return_value='SYNTHETIC_EXACT_BEARER');calls=[]
        def open_request(req,**kwargs):
            calls.append(req)
            if req.method=='GET':return response({'sub':'subject-1','email':'synthetic-operator','email_verified':True})
            return response({'name':'synthetic-operation'})
        real.opener.open=Mock(side_effect=open_request)
        pre_send=Mock()
        real.request('https://run.googleapis.com/v2/'+b['request']['service']+'?updateMask=template.containers%2Ctemplate.revision%2Ctraffic',
            method='PATCH',body=patch_body(b['request']),pre_send=pre_send)
        real.token.assert_called_once();pre_send.assert_called_once()
        self.assertEqual([r.method for r in calls],['GET','PATCH'])
        self.assertEqual(calls[0].full_url,'https://openidconnect.googleapis.com/v1/userinfo')
        self.assertEqual(calls[0].get_header('Authorization'),calls[1].get_header('Authorization'))
        self.assertFalse(any('SYNTHETIC_EXACT_BEARER' in r.full_url for r in calls))

    def test_R9801_missing_unverified_unavailable_identity_never_sends_patch_or_leaks(self):
        for identity in ({'sub':'id','email':'synthetic-operator','email_verified':False},
                         {'email':'synthetic-operator','email_verified':True},[],{'error':'PRIVATE_SENTINEL'}):
            b,_,_=setup();real=GoogleLiveReleaseClient(operator='synthetic-operator');real.bind_target(b['request'])
            real.token=Mock(return_value='PRIVATE_SENTINEL');real.opener.open=Mock(side_effect=lambda *a,**k:response(identity))
            with self.assertRaises(ValueError) as error:
                real.request('https://run.googleapis.com/v2/'+b['request']['service']+'?updateMask=template.containers%2Ctemplate.revision%2Ctraffic',
                    method='PATCH',body=patch_body(b['request']),pre_send=lambda:None)
            self.assertNotIn('PRIVATE_SENTINEL',str(error.exception));self.assertFalse(real.mutation_may_have_started)
            self.assertTrue(all(call.args[0].method=='GET' for call in real.opener.open.call_args_list))

    def test_R9801_patch_token_identity_must_match_approval_not_gcloud_label(self):
        b,_,_=setup();real=GoogleLiveReleaseClient(operator='synthetic-operator');real.bind_target(b['request'])
        real.token=Mock(return_value='SYNTHETIC_PATCH_TOKEN');calls=[]
        def open_request(req,**kwargs):
            calls.append(req)
            if req.full_url=='https://openidconnect.googleapis.com/v1/userinfo':
                return response({'sub':'synthetic-sub','email':'different-identity','email_verified':True})
            return response({'name':'synthetic-operation'})
        real.opener.open=Mock(side_effect=open_request)
        with self.assertRaisesRegex(ValueError,'[Tt]oken.*identity'):
            real.request('https://run.googleapis.com/v2/'+b['request']['service']+'?updateMask=template.containers%2Ctemplate.revision%2Ctraffic',
                method='PATCH',body=patch_body(b['request']),pre_send=lambda:None)
        self.assertFalse(any(req.method=='PATCH' for req in calls))
        self.assertFalse(real.mutation_may_have_started)

    def test_R9802_cloud_snapshot_cannot_age_during_final_sql_reads(self):
        b,t,c=setup();timer=[NOW];sql=c.sql_configuration;maintenance=c.external_maintenance
        def slow_sql(target):
            result=sql(target)
            if c.calls.count('cloud')==2:timer[0]=NOW+timedelta(seconds=60,milliseconds=1)
            return result
        c.sql_configuration=slow_sql
        c.external_maintenance=lambda target,policy:{**maintenance(target,policy),'observedAt':timer[0].isoformat()}
        with self.assertRaisesRegex(ValueError,'[Ss]napshot|[Cc]loud observation stale'):
            evaluate_live_release(b,t,c,execute=True,clock=lambda:timer[0])
        self.assertNotIn('activate',c.calls)

    def test_R9802_age_rechecked_after_token_identity_and_final_maintenance(self):
        for phase in ('identity','maintenance'):
            for delay,allowed in ((60,True),(60.001,False)):
                b,t,c=setup();timer=[NOW];real=GoogleLiveReleaseClient();real.bind_target(b['request']);calls=[]
                real.token=Mock(return_value='synthetic-bearer')
                def open_request(req,**kwargs):
                    calls.append(req)
                    if req.method=='GET':
                        if phase=='identity':timer[0]=NOW+timedelta(seconds=delay)
                        return response({'sub':'id','email':'synthetic-operator','email_verified':True})
                    return response({'verified':True,'revision':b['request']['service']+'/revisions/new'})
                real.opener.open=Mock(side_effect=open_request)
                maintenance=c.external_maintenance
                def read(target,policy):
                    if phase=='maintenance' and calls:timer[0]=NOW+timedelta(seconds=delay)
                    return {**maintenance(target,policy),'observedAt':timer[0].isoformat()}
                c.external_maintenance=read
                def activate(target,observation,*,authorize_now,token_operator=None):
                    return real.request('https://run.googleapis.com/v2/'+target['service']+'?updateMask=template.containers%2Ctemplate.revision%2Ctraffic',
                        method='PATCH',body=patch_body(target),pre_send=authorize_now,token_operator=token_operator)
                c.activate=activate
                if allowed:self.assertTrue(evaluate_live_release(b,t,c,execute=True,clock=lambda:timer[0])['activationExecuted'])
                else:
                    with self.assertRaisesRegex(ValueError,'[Cc]loud observation stale'):
                        evaluate_live_release(b,t,c,execute=True,clock=lambda:timer[0])
                self.assertEqual(sum(r.method=='PATCH' for r in calls),int(allowed))
                self.assertEqual(real.mutation_may_have_started,allowed)

    def test_R9802_window_expiry_during_last_lock_inspection_stops_before_patch(self):
        from test_live_release_v2 import repin,approve,stamp,canonical_hash
        b,t,c=setup();b['currentProof']['windowEnd']=stamp(30);repin(b,t)
        c.authorization=approve(b,t);t['approved_execution_hash']=canonical_hash(c.authorization)
        timer=[NOW]
        def barrier():
            c.calls.append('barrier-checked')
            if c.calls.count('barrier-checked')==2:timer[0]=NOW+timedelta(seconds=31)
        c.assert_write_barrier=barrier
        with self.assertRaisesRegex(ValueError,'[Ee]xpired|window'):
            evaluate_live_release(b,t,c,execute=True,clock=lambda:timer[0])
        self.assertNotIn('activate',c.calls)

    def test_R9803_success_rechecks_lock_after_last_maintenance_read(self):
        b,t,c=setup();held=[True];maintenance=c.external_maintenance
        def read(target,policy):
            result=maintenance(target,policy)
            if 'activate' in c.calls and 'wait-disabled-confirmed' not in c.calls:held[0]=False
            return result
        def barrier():
            c.calls.append('barrier-checked')
            if not held[0]:raise ValueError('Database barrier lost')
        c.external_maintenance=read;c.assert_write_barrier=barrier
        with self.assertRaisesRegex(ValueError,'barrier lost'):
            evaluate_live_release(b,t,c,execute=True,clock=lambda:NOW)
        self.assertEqual(c.calls.count('activate'),1)

    def test_R9803_recovery_rechecks_lock_after_maintenance_before_release(self):
        b,t,c=setup();c.patch_error=True
        with self.assertRaises(ValueError):evaluate_live_release(b,t,c,execute=True,clock=lambda:NOW)
        last=len(c.calls)-1-c.calls[::-1].index('maintenance')
        self.assertEqual(c.calls[last+1],'barrier-checked')
        self.assertEqual(c.calls[-1],'freeze-exit')

    def test_R9803_lost_lock_during_unknown_maintenance_is_critical_in_recovery(self):
        b,t,c=setup();c.patch_error=True;held=[True];maintenance=c.external_maintenance
        def read(target,policy):
            if 'wait-disabled-confirmed' in c.calls:
                held[0]=False
                raise ValueError('Maintenance unavailable')
            return maintenance(target,policy)
        def barrier():
            c.calls.append('barrier-checked')
            if not held[0]:raise ValueError('Database barrier lost')
        c.external_maintenance=read;c.assert_write_barrier=barrier
        with self.assertRaisesRegex(ValueError,'barrier lost'):
            evaluate_live_release(b,t,c,execute=True,clock=lambda:NOW)

    def test_R9804_RG16_new_rows_allowed_but_lost_historical_id_blocks_live_gate(self):
        b,t,c=setup();c.registration_persistence.return_value['totalCount']+=3
        self.assertFalse(evaluate_live_release(b,t,c,clock=lambda:NOW)['activationExecuted'])
        b,t,c=setup();c.registration_persistence.return_value={**c.registration_persistence.return_value,
            'presentIds':[],'totalCount':4}  # new rows cannot conceal one lost original ID
        with self.assertRaisesRegex(ValueError,'[Pp]ersist|historical.*[Ii][Dd]'):
            evaluate_live_release(b,t,c,clock=lambda:NOW)
        self.assertNotIn('activate',c.calls)


if __name__=='__main__':unittest.main(verbosity=2)
