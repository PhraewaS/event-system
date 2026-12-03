"""R1/R2 regressions: synthetic metadata, temp files and fake transport only."""
import concurrent.futures,copy,datetime,json,pathlib,tempfile,unittest
from unittest.mock import patch
import operations as op
import watchdog
from coordination import StageClaims,IngressJournals
from test_restore_policy import sample
class FakeTransportRegressions(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=pathlib.Path(self.tmp.name)
        self.outpatch=patch.object(op,'OUT',self.root);self.outpatch.start()
        self.auth={'windowStart':'synthetic-start','windowEnd':'synthetic-end'}
        synthetic=sample();synthetic['etag']='synthetic-etag'
        op.save('user-authorization.json',self.auth);op.save('service-baseline.json',synthetic)
        self.winpatch=patch.object(op,'window',return_value=(self.auth,None,None));self.winpatch.start()
        self.api=patch.object(op.m,'api').start();self.read=patch.object(op,'get_service',return_value=synthetic).start()
        self.rawread=patch.object(op.m,'get').start()
    def tearDown(self):patch.stopall();self.tmp.cleanup()
    def seed_entry(self):
        _,j=op.coordination();a=j.begin('entry');j.receipt('entry',a,j.operation_prefix+'entry');j.settle('entry',a,succeeded=True);return j
    def test_active_execution_before_send_blocks_direct_restoration(self):
        with op.stage_claim('execute'):
            with self.assertRaises(ValueError):op.restore()
        self.api.assert_not_called();self.read.assert_not_called()
    def test_watchdog_cannot_race_active_execution(self):
        deadline=op.NOW()+datetime.timedelta(minutes=1)
        with op.stage_claim('execute'),patch.object(watchdog,'OUT',self.root),patch.object(watchdog,'window',return_value=(self.auth,None,deadline)):
            watchdog.main()
        self.api.assert_not_called();self.read.assert_not_called()
    def test_unknown_restore_after_settled_entry_cannot_send_again(self):
        j=self.seed_entry();j.begin('restoration')
        op.save('restoration-pending-operation.json',{'name':j.operation_prefix+'entry','settled':True})
        for _ in range(2):
            with self.assertRaises(ValueError):op.restore()
        self.api.assert_not_called();self.rawread.assert_not_called()
    def test_lost_restore_response_sends_only_once(self):
        j=self.seed_entry();self.api.side_effect=OSError('synthetic lost response')
        with self.assertRaises(OSError):op.restore()
        with self.assertRaises(ValueError):op.restore()
        self.assertEqual(self.api.call_count,1);self.assertEqual(j.load('restoration')['state'],'MAY_SEND')
    def test_stopped_pre_send_execution_is_distinct_and_can_restore(self):
        self.seed_entry();op.save('activation-attempt.json',{'stageClaimId':'synthetic-finished'})
        op.save('execution-stage.json',{'stageClaimId':'synthetic-finished','state':'STOPPED_BEFORE_SEND'})
        current=sample();current['etag']='synthetic-etag';public=copy.deepcopy(current);public['ingress']='INGRESS_TRAFFIC_ALL'
        self.read.side_effect=[current,public]
        self.api.return_value={'http':200,'data':{'name':op.SERVICE.split('/services/')[0]+'/operations/restore'}}
        self.rawread.return_value={'done':True,'response':{'name':op.SERVICE}}
        class Reply:
            status=200
            def __enter__(self):return self
            def __exit__(self,*args):pass
        class Opener:
            def open(self,*args,**kwargs):return Reply()
        with patch.object(op.urllib.request,'build_opener',return_value=Opener()):result=op.restore()
        self.assertTrue(result['publicIngressRestored']);self.assertEqual(self.api.call_count,1)
if __name__=='__main__':unittest.main()
