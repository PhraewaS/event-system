"""Fresh READ ONLY checks for explicitly approved manual recovery; no cleanup."""
import copy,datetime,hashlib,json,pathlib,sys
B=pathlib.Path(__file__).resolve().parent;sys.path.insert(0,str(B/'activation-tools'))
import operations as p
O=p.OUT;PLAN='sha256:bb4a4912b55bb955c64548ac758df707409bd50b82a1ced57e4b87dac6d7d0bc'
def approval():
    a=json.loads((B/'operator-context/activation-live/manual-recovery-approval.json').read_text(encoding='utf-8'))
    assert a['state']=='APPROVED_CONDITIONAL_MANUAL_RECOVERY' and a['planHash']==PLAN
    assert p.NOW()<datetime.datetime.fromisoformat(a['recoveryWindowEnd'])
    r=p.load('manual-recovery-independent-review.json');assert r['reviewer']=='PhraewaS' and 'APPROVED' in r['body'] and PLAN in r['body']
    return a,r
def collect(require_barrier):
    a,review=approval();before=p.load('full-config.json');assert p.canonical_hash(before)=='sha256:b7f5691efc42d91ff1ae8b3653918af565b0fd9cf67184077a2807b72400ba5d'
    with p.m.ReadOnlyClient() as c:
        c.bind_target(p.TARGET)
        with c.connection(p.TARGET,'migrator') as cur:
            cur.execute('BEGIN READ ONLY')
            cur.execute("SELECT a.pid,a.usename,count(DISTINCT c.relname),array_agg(DISTINCT c.relname ORDER BY c.relname) FROM pg_stat_activity a JOIN pg_locks l ON l.pid=a.pid JOIN pg_class c ON c.oid=l.relation JOIN pg_namespace n ON n.oid=c.relnamespace WHERE a.datname=%s AND l.mode='ShareLock' AND l.granted AND n.nspname='public' AND c.relname IN ('events','login_rate_limits','registrations','schema_migrations','session','users') GROUP BY a.pid,a.usename",(p.TARGET['database'],))
            barriers=[{'pid':r[0],'sessionUser':r[1],'tableCount':r[2],'tables':r[3]} for r in cur.fetchall()]
            cur.execute('SELECT pid,usename,backend_start,xact_start,query_start,state,query FROM pg_stat_activity WHERE pid=%s',(841776,));r=cur.fetchone()
            backend=None if r is None else {'pid':r[0],'sessionUser':r[1],'backendStart':str(r[2]),'transactionStart':str(r[3]),'queryStart':r[4].isoformat() if r[4] else None,'state':r[5],'queryHash':'sha256:'+hashlib.sha256(r[6].encode()).hexdigest()}
            cur.execute('ROLLBACK')
    barrier_at=p.NOW().isoformat();service=p.get_service();revision=p.m.get('https://run.googleapis.com/v2/'+service['latestReadyRevision'])
    op=p.m.get('https://run.googleapis.com/v2/'+p.load('activation-operation.json')['name'])
    expected=copy.deepcopy(before['service']);expected.pop('revision',None)
    next(e for e in expected['containers'][0]['env'] if e['name']==p.FLAG)['value']='true'
    actual=copy.deepcopy(service['template']);actual.pop('revision',None)
    expected_serving=copy.deepcopy(before['serving']);next(e for e in expected_serving['containers'][0]['env'] if e['name']==p.FLAG)['value']='true'
    actual_serving={k:revision.get(k) for k in expected_serving}
    checks={'serviceIdentity':service['name']==p.SERVICE and service['uid']==p.UID,'sameResourceServiceTemplate':expected==actual,'sameResourceRevisionContainersIdentityVolumes':expected_serving==actual_serving,'revisionExact':service['latestCreatedRevision']==service['latestReadyRevision']==p.SERVICE+'/revisions/gather-00017-6hd','ready':service['generation']==service['observedGeneration'] and not service.get('reconciling',False) and service['terminalCondition']['state']=='CONDITION_SUCCEEDED','trafficExact':service['traffic']==[{'type':'TRAFFIC_TARGET_ALLOCATION_TYPE_LATEST','percent':100}] and len(service['trafficStatuses'])==1 and service['trafficStatuses'][0]['percent']==100 and service['trafficStatuses'][0]['revision']=='gather-00017-6hd' and not service['trafficStatuses'][0].get('tag'),'originalOperationTerminalSuccess':op.get('done') is True and not op.get('error') and op.get('response',{}).get('name')==p.SERVICE,'ingressInternal':service['ingress']=='INGRESS_TRAFFIC_INTERNAL_ONLY','lifecycleTrue':p.flag(service)=='true'}
    if require_barrier:
        checks['sixTableBarrierExact']=len(barriers)==1 and barriers[0]['pid']==841776 and barriers[0]['sessionUser']=='gather_migrator_v2' and barriers[0]['tableCount']==6
        checks['backendAttributionExact']=backend is not None and backend['sessionUser']=='gather_migrator_v2' and backend['backendStart']=='2026-12-03 16:18:42.021925+00:00' and backend['transactionStart']=='2026-12-03 16:18:42.513432+00:00' and backend['queryHash']=='sha256:b48d4099bd48d5b3eb116183b2d131cb8e67f84d28fde5c678a0e44c93b9f8f0'
        checks['backendHeartbeatRecent']=backend is not None and backend['queryStart'] is not None and 0<=(p.NOW()-datetime.datetime.fromisoformat(backend['queryStart'])).total_seconds()<60
    else:checks.update(backendGone=backend is None,noRelevantShareLocks=barriers==[])
    result={'observedAt':p.NOW().isoformat(),'barrierObservedAt':barrier_at,'planHash':PLAN,'state':'READY_FOR_APPROVED_OWN_PROCESS_STOP' if require_barrier else 'OWN_PROCESS_STOPPED_BARRIER_RELEASED_INTERNAL_STATE_VERIFIED','checks':checks,'conditionsPassed':all(checks.values()),'barriers':barriers,'backend':backend,'service':service,'revisionResource':revision,'originalOperationName':op['name'],'approvalRef':a['approvalRef'],'independentReviewRef':review['html_url'],'newLifecyclePatch':False,'coordinatorSuccessClaimed':False}
    name='manual-recovery-fresh-before-stop.json' if require_barrier else 'manual-recovery-fresh-after-stop.json';p.save(name,result)
    assert result['conditionsPassed'],'Fresh manual recovery conditions not met; stop'
    return result
if __name__=='__main__':
    r=collect(sys.argv[1]=='before');print(json.dumps({k:r[k] for k in ('observedAt','barrierObservedAt','state','checks','conditionsPassed','planHash')}))
