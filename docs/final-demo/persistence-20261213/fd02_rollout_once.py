"""One approved exact-body same-image replacement; never retry or rollback."""
import copy,datetime,hashlib,json,os,subprocess,sys,time,urllib.error,urllib.request
from pathlib import Path
from fd02_readonly_client import ReadClient,SERVICE

HASH='ff7ad0cd5996fbdf46fa261682e603e6a24dfc6cd595ff594a5d9394304f7ba2'
CONFIG='fa4b2380b2e6f2f2a22bc52b1df1ee0a979d9082102b8d4a73ea1fd1938e7d64'
NEW='gather-fd02-20261213-132114'
now=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
def fresh(stamp):
    value=datetime.datetime.fromisoformat(stamp.replace('Z','+00:00'))
    assert 0<=(datetime.datetime.now(datetime.timezone.utc)-value).total_seconds()<900

def run(root):
    result={'schemaVersion':1,'startedAt':now(),'status':'CHECKING_PRE','updateRequestAttempts':0,'retry':False,'rollback':False,'requestSha256':HASH,'target':{'project':'cpe334-omega-3','region':'asia-southeast1','service':'gather'},'polls':[]}
    public=root/'operation-public.json';assert not public.exists()
    def save():public.write_text(json.dumps(result,indent=2))
    token=None
    try:
        approval=json.loads((root/'execution-approval-public.json').read_text())
        assert approval['status']=='GRANTED' and approval['maximumRollouts']==1 and approval['stopNoRetryRollback'] is True
        config=json.loads((root/'pre/configuration-public.json').read_text())
        db=json.loads((root/'db-pre-public.json').read_text())
        auth=json.loads((root/'auth/pre-public.json').read_text())
        assert config['status']=='CONFIG_PASS_DB_AUTH_PENDING' and all(config['checks'].values()) and config['comparisonConfigHash']==CONFIG
        assert db['status']=='DB_PRE_PASS' and db['all16EqualAcceptedSetupBaseline'] is True
        assert auth['status']=='PASS' and len(auth['checks'])==23 and all(x['passed'] for x in auth['checks']) and auth['domainPostRequests']==0
        fresh(config['observedAt']);fresh(db['observedAt']);fresh(auth['completedAt'])
        records={r['registration_id']:r for r in db['records']};a=records['44a284b6-32ea-4e7c-8e69-af2bc5f4c4e2'];c=records['ede84ec1-7378-451b-93f2-7a244f25c9e6']
        assert a['status']=='ACTIVE' and a['checked_in_by_synthetic_id']=='10000000-0000-4000-8000-000000000001' and a['checked_in_at']=='2026-12-02T13:34:10.310712+00:00'
        assert c['status']=='CANCELLED' and c['cancelled_at']=='2026-12-13T13:26:34.077606+00:00'
        request=(Path.home()/'fd02-pr128-review/cloud-request.json').read_bytes();assert hashlib.sha256(request).hexdigest()==HASH
        body=json.loads(request);assert body['spec']['template']['metadata']['name']==NEW
        token=subprocess.check_output(['gcloud','auth','print-access-token'],text=True,stderr=subprocess.PIPE).strip()
        reader=ReadClient(root/'operation-reads',token)
        latest=reader.get('last-service-pre',SERVICE)
        expected=copy.deepcopy(body['spec']);expected['template']['metadata'].pop('name')
        assert latest['metadata']['uid']=='cfc807f4-7b0e-4bc4-9f35-c1d5a3d3f39d' and latest['metadata']['resourceVersion']==body['metadata']['resourceVersion']=='AAZhvbcdQfY'
        assert latest['metadata']['generation']==35 and latest['spec']==expected and latest['status']['latestReadyRevisionName']=='gather-00017-6hd'
        marker=root/'one-update-attempt.marker'
        with marker.open('xb') as file:file.write(json.dumps({'requestSha256':HASH,'at':now(),'maximumAttempts':1}).encode())
        result['preVerifiedAt']=now();result['updateRequestAttempts']=1;result['method']='PUT';result['url']=SERVICE;result['dryRun']=False;result['requestStartedAt']=now();save()
        q=urllib.request.Request(SERVICE,data=request,method='PUT',headers={'Authorization':'Bearer '+token,'Content-Type':'application/json'})
        try:
            with urllib.request.urlopen(q,timeout=90) as response:
                raw=response.read();result['httpStatus']=response.getcode()
            (root/'update-response.private.json').write_bytes(raw);value=json.loads(raw)
        except urllib.error.HTTPError as error:
            (root/'update-error.private.txt').write_bytes(error.read());result['httpStatus']=error.code
            raise
        result['requestCompletedAt']=now()
        operation_id=value.get('metadata',{}).get('annotations',{}).get('run.googleapis.com/operation-id')
        prior_id=latest['metadata'].get('annotations',{}).get('run.googleapis.com/operation-id')
        result['providerOperationId']=operation_id if operation_id!=prior_id else None
        result['providerOperationIdSource']='Service response annotation if newly supplied; null when absent/unchanged'
        result['proposedRevision']=NEW;save()
        for i in range(36):
            current=reader.get('service-ready-'+str(i),SERVICE)
            status=current['status'];ready=next((x for x in status['conditions'] if x['type']=='Ready'),{})
            summary={'observedAt':now(),'readyStatus':ready.get('status'),'readyReason':ready.get('reason'),'latestCreatedRevision':status.get('latestCreatedRevisionName'),'latestReadyRevision':status.get('latestReadyRevisionName'),'generation':current['metadata']['generation'],'resourceVersion':current['metadata']['resourceVersion'],'traffic':status.get('traffic')}
            result['polls'].append(summary);save()
            assert current['metadata']['uid']==latest['metadata']['uid']
            if ready.get('status')=='False':raise RuntimeError('Provider reports terminal non-Ready')
            if ready.get('status')=='True' and status.get('latestReadyRevisionName')==NEW and len(status.get('traffic',[]))==1 and status['traffic'][0].get('revisionName')==NEW and status['traffic'][0].get('percent')==100:
                result['status']='ROLLOUT_READY_100_POST_PENDING';result['readyObservedAt']=now();save();break
            time.sleep(5)
        else:raise TimeoutError('Ready monitoring window ended')
    except Exception as error:
        result['status']='STOP_OPERATION_OR_PRE';result['errorType']=type(error).__name__;result['stoppedAt']=now();save()
        print(json.dumps({k:result.get(k) for k in ['status','errorType','updateRequestAttempts','httpStatus','stoppedAt','retry','rollback']}));return 1
    finally:
        token=None
    print(json.dumps({k:result.get(k) for k in ['status','updateRequestAttempts','httpStatus','providerOperationId','requestStartedAt','requestCompletedAt','readyObservedAt','proposedRevision','retry','rollback']}));return 0

if __name__=='__main__':sys.exit(run(Path(sys.argv[1])))
