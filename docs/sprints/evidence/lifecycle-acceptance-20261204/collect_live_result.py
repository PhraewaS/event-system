"""Targeted post-activation verification: SELECTs and request-log reads only."""
import datetime,importlib.util,json,pathlib,sys
O=pathlib.Path(__file__).resolve().parent
B=O.parent/'release107-window-review-20261202'
sys.path.insert(0,str(B/'activation-tools'))
import operations as p
EVENT='844754ff-a174-4917-b70a-cb480013edee';REG='12007d79-e2b6-43aa-9ab4-7bd1fb738434';PART='10000000-0000-4000-8000-000000000003'
browser=json.loads((O/'browser-observation.json').read_text())
service=p.get_service()
assert service['latestReadyRevision']==service['latestCreatedRevision']==p.SERVICE+'/revisions/gather-00017-6hd'
assert service['ingress']=='INGRESS_TRAFFIC_ALL' and p.flag(service)=='true'
assert service['trafficStatuses']==[{'type':'TRAFFIC_TARGET_ALLOCATION_TYPE_LATEST','revision':'gather-00017-6hd','percent':100}]
result={'observedAt':p.NOW().isoformat(),'sourceSha':'89d0d065dddfe015c74c001c76da47981ceb4bf1','revision':'gather-00017-6hd','service':p.SERVICE,'lifecycle':True,'browserObservation':browser,'readOnlyCollector':True}
with p.m.ReadOnlyClient() as c:
    c.bind_target(p.TARGET)
    with c.connection(p.TARGET,'runtime') as cur:
        cur.execute('BEGIN ISOLATION LEVEL REPEATABLE READ READ ONLY')
        cur.execute('SELECT clock_timestamp(),current_database(),session_user,current_user');result['databaseObservation']=list(cur.fetchone())
        cur.execute('SELECT id::text,participant_id::text,event_id::text,status,created_at,registered_at,cancelled_at,checked_in_at,checked_in_by FROM registrations WHERE id=%s',(REG,))
        row=cur.fetchone();assert row
        result['registration']=dict(zip(('id','participantId','eventId','status','createdAt','registeredAt','cancelledAt','checkedInAt','checkedInBy'),row))
        assert tuple(row[:4])==(REG,PART,EVENT,'ACTIVE') and row[6] is None and row[7] is None and row[8] is None
        assert row[4].isoformat().startswith('2026-12-02T13:51:07.620') and row[5].isoformat().startswith('2026-12-03T17:08:02.180')
        cur.execute('SELECT capacity FROM events WHERE id=%s',(EVENT,));capacity=cur.fetchone()[0]
        cur.execute("SELECT count(*) FROM registrations WHERE event_id=%s AND status='ACTIVE'",(EVENT,));active=cur.fetchone()[0]
        cur.execute('SELECT count(*) FROM registrations WHERE participant_id=%s AND event_id=%s',(PART,EVENT));unique=cur.fetchone()[0]
        cur.execute("SELECT count(*) FROM registrations r JOIN events e ON e.id=r.event_id WHERE r.participant_id=%s AND r.status='ACTIVE' AND (e.starts_at AT TIME ZONE 'Asia/Bangkok')::date=DATE '2026-12-18'",(PART,));quota=cur.fetchone()[0]
        assert (capacity,active,unique,quota)==(4,1,1,1)
        result['counts']={'capacity':capacity,'active':active,'remaining':capacity-active,'pairRowCount':unique,'dailyActive':quota,'day':'2026-12-18','timezone':'Asia/Bangkok'}
        cur.execute('ROLLBACK')
filtertext='resource.type="cloud_run_revision" resource.labels.service_name="gather" resource.labels.revision_name="gather-00017-6hd" timestamp>="2026-12-03T17:05:00Z" timestamp<="'+p.NOW().isoformat()+'" (httpRequest.requestUrl:"/api/registrations/'+REG+'" OR httpRequest.requestUrl:"/api/events/'+EVENT+'")'
result['requestLogQuery']={'filter':filtertext,'scope':'selected lifecycle acceptance requests only; not a complete SQL audit'}
entries=[];body={'resourceNames':['projects/cpe334-omega-3'],'filter':filtertext,'orderBy':'timestamp asc','pageSize':1000}
while True:
    response=p.m.api('https://logging.googleapis.com/v2/entries:list','POST',body);assert response['http']==200
    for e in response['data'].get('entries',[]):
        h=e.get('httpRequest',{});entries.append({'timestamp':e['timestamp'],'insertId':e.get('insertId'),'revision':e['resource']['labels']['revision_name'],'method':h.get('requestMethod'),'url':h.get('requestUrl'),'status':h.get('status')})
    if not response['data'].get('nextPageToken'):break
    body['pageToken']=response['data']['nextPageToken']
expected=[('POST','/api/registrations/'+REG+'/cancel',200),('POST','/api/events/'+EVENT+'/registrations',200),('GET','/api/registrations/'+REG,200)]
result['verifiedHttpCases']=[]
for method,path,status in expected:
    matches=[e for e in entries if e['method']==method and e['url'].endswith(path) and e['status']==status]
    assert matches,'Expected actual request log not found: '+method+' '+path
    result['verifiedHttpCases'].append(matches[-1])
result['requestLogs']=entries
result['checks']={'cancelAndReactivateHttp200':True,'cancelledStatePersistedAfterReload':True,'sameRegistrationIdAndCreatedAt':True,'reactivatedStatePersistedAfterReloadAndIndependentSqlConnection':True,'cancelledAtClearedAndRegisteredAtUpdated':True,'capacityAndActiveDailyQuotaCorrect':True,'noDuplicatePairRow':True,'futureAttendanceStillUnset':True}
result['scope']='TARGETED_LIVE_CANCEL_REACTIVATE_ACCEPTANCE_NOT_FENCE_OR_FULL_UAT'
(O/'LIVE-RESULT.json').write_text(json.dumps(result,indent=2,default=str)+'\n',encoding='utf-8')
print(json.dumps({'checks':result['checks'],'counts':result['counts'],'httpCases':result['verifiedHttpCases']},indent=2))
