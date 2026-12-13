"""Synthetic full PRE/POST control-flow checks. No network or credentials."""
import copy,io,json,tempfile,unittest
from pathlib import Path
from fd02_collect_config import collect,canonical,sha,NEW_REVISION
from fd02_readonly_client import ReadClient,SERVICE,SERVICE_IAM,PROJECT_IAM,PROJECT_IAM_OPTIONS,SESSION,DB_VERSION,REVISIONS

ROOT=Path(__file__).resolve().parent.parent/'execution-20261213'
class Response(io.BytesIO):
    def getcode(self):return 200

class CompleteCollector(unittest.TestCase):
    def test_complete_pre_and_post_synthetic_control_flow(self):
        for mode in ['pre','post']:
            with self.subTest(mode=mode):
                accepted=json.loads((ROOT/'cloud-config-and-dryrun.json').read_text())
                request=(ROOT/'cloud-request.json').read_bytes().replace(b'\r\n',b'\n')
                iam={'bindings':[{'role':'roles/run.invoker','members':['allUsers']}],'etag':'SYNTHETIC_SERVICE'}
                project={'bindings':[],'etag':'SYNTHETIC_PROJECT'}
                accepted['canonicalSemanticConfiguration']['serviceIamSha256']=sha(canonical(iam))
                accepted['canonicalSemanticConfiguration']['projectIamSha256']=sha(canonical(project))
                accepted['semanticConfigHash']=sha(canonical(accepted['canonicalSemanticConfiguration']))
                rev='gather-00017-6hd' if mode=='pre' else NEW_REVISION
                spec=copy.deepcopy(accepted['fullSpec'])
                if mode=='post':spec['template']['metadata']['name']=NEW_REVISION
                service={'metadata':{'uid':'cfc807f4-7b0e-4bc4-9f35-c1d5a3d3f39d','resourceVersion':'AAZhvbcdQfY' if mode=='pre' else 'SYNTHETIC_NEW_RV','generation':35 if mode=='pre' else 36,'annotations':accepted['canonicalSemanticConfiguration']['serviceAnnotations']},'spec':spec,'status':{'latestReadyRevisionName':rev,'traffic':[{'revisionName':rev,'percent':100}],'conditions':[{'type':'Ready','status':'True'}]}}
                uid='e1aef3a5-2c82-4481-80e7-27ee8721a6bc' if mode=='pre' else 'SYNTHETIC_NEW_UID'
                responses={SERVICE:service,SERVICE_IAM:iam,PROJECT_IAM:project,SESSION:{'name':accepted['sessionSecretMetadata']['resource'],'createTime':accepted['sessionSecretMetadata']['createdAt']},SESSION+'/versions':{'versions':accepted['sessionSecretMetadata']['versions']},DB_VERSION:{'state':'ENABLED'},REVISIONS:{'items':[{'metadata':{'name':rev,'uid':uid}}]}}
                seen=[]
                def fake(request,timeout):
                    seen.append(request.full_url)
                    if request.full_url==PROJECT_IAM:
                        self.assertEqual(json.loads(request.data),PROJECT_IAM_OPTIONS)
                    return Response(json.dumps(responses[request.full_url.split('?')[0]]).encode())
                with tempfile.TemporaryDirectory(dir=Path(__file__).parent,prefix='fd02-flow-') as t:
                    self.assertTrue(Path(t).resolve().is_relative_to(Path(__file__).parent.resolve()))
                    client=ReadClient(Path(t)/'round','SYNTHETIC_ONLY',fake)
                    result=collect(client,accepted,request,mode)
                    self.assertEqual(result['status'],'CONFIG_PASS_DB_AUTH_PENDING',result)
                    self.assertTrue(all(result['checks'].values()))
                    self.assertEqual(len(seen),7)
                    self.assertEqual(result['cloudUpdateRequestsByCollector'],0)

if __name__=='__main__':unittest.main(verbosity=2)
