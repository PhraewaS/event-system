"""One-update safeguards with mocked provider; never sends network requests."""
import copy,datetime,io,json,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import fd02_rollout_once as rollout

SOURCE=Path(__file__).resolve().parent.parent/'execution-20261213'
class Response(io.BytesIO):
    def getcode(self):return 200
class Guard(unittest.TestCase):
    def execute(self,outcome='ready',pre_ok=True):
        parent=Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory(dir=parent,prefix='fd02-rollout-fake-') as t:
            self.assertTrue(Path(t).resolve().is_relative_to(parent))
            home=Path(t);root=home/'round';root.mkdir();(root/'pre').mkdir();(root/'auth').mkdir();(home/'fd02-pr128-review').mkdir()
            now=datetime.datetime.now(datetime.timezone.utc).isoformat()
            request=(SOURCE/'cloud-request.json').read_bytes().replace(b'\r\n',b'\n')
            (home/'fd02-pr128-review/cloud-request.json').write_bytes(request)
            data={'execution-approval-public.json':{'status':'GRANTED','maximumRollouts':1,'stopNoRetryRollback':True},'pre/configuration-public.json':{'status':'CONFIG_PASS_DB_AUTH_PENDING','checks':{'synthetic':True},'comparisonConfigHash':rollout.CONFIG,'observedAt':now},'db-pre-public.json':{'status':'DB_PRE_PASS' if pre_ok else 'BLOCKED','all16EqualAcceptedSetupBaseline':True,'observedAt':now,'records':[{'registration_id':'44a284b6-32ea-4e7c-8e69-af2bc5f4c4e2','status':'ACTIVE','checked_in_by_synthetic_id':'10000000-0000-4000-8000-000000000001','checked_in_at':'2026-12-02T13:34:10.310712+00:00'},{'registration_id':'ede84ec1-7378-451b-93f2-7a244f25c9e6','status':'CANCELLED','cancelled_at':'2026-12-13T13:26:34.077606+00:00'}]},'auth/pre-public.json':{'status':'PASS','checks':[{'passed':True}]*23,'domainPostRequests':0,'completedAt':now}}
            for name,value in data.items():(root/name).write_text(json.dumps(value))
            original=json.loads((SOURCE/'cloud-config-and-dryrun.json').read_text())
            old={'metadata':{'uid':'cfc807f4-7b0e-4bc4-9f35-c1d5a3d3f39d','resourceVersion':'AAZhvbcdQfY','generation':35,'annotations':{'run.googleapis.com/operation-id':'OLD'}},'spec':original['fullSpec'],'status':{'latestReadyRevisionName':'gather-00017-6hd'}}
            new=copy.deepcopy(old);new['metadata'].update({'generation':36,'resourceVersion':'SYNTHETIC_NEW_RV'});new['metadata']['annotations']['run.googleapis.com/operation-id']='SYNTHETIC_NEW_OPERATION';new['status']={'conditions':[{'type':'Ready','status':'False' if outcome=='not-ready' else 'True'}],'latestCreatedRevisionName':rollout.NEW,'latestReadyRevisionName':rollout.NEW,'traffic':[{'revisionName':rollout.NEW,'percent':100}]}
            read_calls=[]
            class Reader:
                def __init__(self,*args):pass
                def get(self,stage,url):read_calls.append(stage);return old if stage=='last-service-pre' else new
            with patch.object(rollout.Path,'home',return_value=home),patch.object(rollout,'ReadClient',Reader),patch.object(rollout.subprocess,'check_output',return_value='SYNTHETIC_TOKEN'),patch.object(rollout.urllib.request,'urlopen') as network:
                if outcome=='timeout':network.side_effect=TimeoutError('synthetic timeout')
                else:network.return_value=Response(json.dumps(new).encode())
                code=rollout.run(root)
                self.assertEqual(network.call_count,1 if pre_ok else 0)
                if pre_ok:
                    request_sent=network.call_args.args[0]
                    self.assertEqual(request_sent.get_method(),'PUT');self.assertEqual(request_sent.data,request)
                    self.assertNotIn('dryRun',request_sent.full_url)
                result=json.loads((root/'operation-public.json').read_text())
                self.assertNotIn('SYNTHETIC_TOKEN',(root/'operation-public.json').read_text())
                self.assertEqual(result['retry'],False);self.assertEqual(result['rollback'],False)
                with self.assertRaises(AssertionError):rollout.run(root)
                self.assertEqual(network.call_count,1 if pre_ok else 0)
                return code,result,read_calls
    def test_success_sends_exactly_one_put(self):
        code,result,_=self.execute();self.assertEqual(code,0);self.assertEqual(result['status'],'ROLLOUT_READY_100_POST_PENDING')
    def test_timeout_does_not_retry(self):
        code,result,calls=self.execute('timeout');self.assertEqual(code,1);self.assertEqual(result['updateRequestAttempts'],1);self.assertEqual(calls,['last-service-pre'])
    def test_pre_failure_sends_no_put(self):
        code,result,calls=self.execute(pre_ok=False);self.assertEqual(code,1);self.assertEqual(result['updateRequestAttempts'],0);self.assertEqual(calls,[])
    def test_non_ready_stops_without_second_put(self):
        code,result,calls=self.execute('not-ready');self.assertEqual(code,1);self.assertEqual(len(calls),2)
if __name__=='__main__':unittest.main(verbosity=2)
