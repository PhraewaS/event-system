"""Offline guard tests with synthetic metadata, never Cloud proof/approvals."""
import copy,unittest
from restore_policy import *
def sample():
    return {'name':SERVICE,'uid':UID,'generation':'1','observedGeneration':'1','terminalCondition':{'state':'CONDITION_SUCCEEDED'},'ingress':'INGRESS_TRAFFIC_INTERNAL_ONLY','template':{'revision':'old','containers':[{'image':'same-digest','env':[{'name':FLAG,'value':'false'},{'name':'DATABASE_URL','valueSource':{'secretKeyRef':{'secret':'runtime-v2','version':'2'}}}]}],'serviceAccount':'runtime-v2','volumes':[]},'traffic':[{'type':'TRAFFIC_TARGET_ALLOCATION_TYPE_REVISION','revision':'old','percent':100}],'trafficStatuses':[{'revision':'old','percent':100}],'latestCreatedRevision':SERVICE+'/revisions/old','latestReadyRevision':SERVICE+'/revisions/old','uri':'https://gather.example.test','urls':['https://gather.example.test']}
class RestorationGuards(unittest.TestCase):
    def setUp(self):
        self.before=sample();self.after=copy.deepcopy(self.before)
        self.after['template']['containers'][0]['env'][0]['value']='true'
        self.after['template']['revision']='new'
        self.after['latestCreatedRevision']=self.after['latestReadyRevision']=SERVICE+'/revisions/new'
        self.after['traffic']=[{'type':'TRAFFIC_TARGET_ALLOCATION_TYPE_LATEST','percent':100}]
        self.after['trafficStatuses']=[{'revision':'new','percent':100}]
        self.result={'decision':'activation_verified','activationExecuted':True,'revision':SERVICE+'/revisions/new'}
        self.op={'name':'projects/cpe334-omega-3/locations/asia-southeast1/operations/synthetic','settled':True,'errorCode':None}
    def check(self,current=None,**changes):
        return restoration_baseline(self.before,current or self.after,intent=True,result=self.result,operation=self.op,post_activation=changes.get('snapshot',self.after))
    def test_pre_send_disabled_state_can_restore(self):self.assertEqual(restoration_baseline(self.before,self.before),signature(self.before))
    def test_unknown_send_does_not_restore_even_old_false(self):
        with self.assertRaises(ValueError):restoration_baseline(self.before,self.before,intent=True)
    def test_unknown_send_does_not_restore_true(self):
        with self.assertRaises(ValueError):restoration_baseline(self.before,self.after,intent=True)
    def test_verified_enabled_state_can_restore(self):self.assertEqual(self.check(),signature(self.after))
    def test_ingress_change_does_not_change_configuration_signature(self):
        s=copy.deepcopy(self.after);s['ingress']='INGRESS_TRAFFIC_ALL';self.assertEqual(self.check(s),signature(self.after))
    def test_pending_operation_blocks(self):
        self.op['settled']=False
        with self.assertRaises(ValueError):self.check()
    def test_failed_operation_blocks(self):
        self.op['errorCode']=7
        with self.assertRaises(ValueError):self.check()
    def test_missing_success_record_blocks(self):
        self.result['activationExecuted']=False
        with self.assertRaises(ValueError):self.check()
    def test_foreign_operation_scope_blocks(self):
        self.op['name']='projects/other/locations/asia-southeast1/operations/foreign'
        with self.assertRaises(ValueError):self.check()
    def test_image_change_blocks(self):
        self.after['template']['containers'][0]['image']='different'
        with self.assertRaises(ValueError):self.check()
    def test_secret_change_blocks(self):
        self.after['template']['containers'][0]['env'][1]['valueSource']['secretKeyRef']['version']='latest'
        with self.assertRaises(ValueError):self.check()
    def test_runtime_identity_change_blocks(self):
        self.after['template']['serviceAccount']='other'
        with self.assertRaises(ValueError):self.check()
    def test_wrong_service_uid_blocks(self):
        self.after['uid']='other'
        with self.assertRaises(ValueError):self.check()
    def test_tag_route_blocks(self):
        self.after['trafficStatuses'][0]['tag']='candidate'
        with self.assertRaises(ValueError):self.check()
    def test_unsettled_revision_blocks(self):
        self.after['latestCreatedRevision']=SERVICE+'/revisions/unknown'
        with self.assertRaises(ValueError):self.check()
    def test_later_drift_after_success_blocks(self):
        s=copy.deepcopy(self.after);s['template']['volumes']=[{'name':'new'}]
        with self.assertRaises(ValueError):self.check(s)
    def test_new_route_after_success_blocks(self):
        self.after['urls'].append('https://other.example.test')
        with self.assertRaises(ValueError):self.check()
if __name__=='__main__':unittest.main()
