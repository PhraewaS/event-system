"""Targeted auth/session and domain GET readback; auth POSTs only, no business writes."""
import datetime, hashlib, http.cookiejar, json, subprocess, sys, urllib.error, urllib.request
from pathlib import Path

ORIGIN='https://gather-75thi3dqbq-as.a.run.app'
A='44a284b6-32ea-4e7c-8e69-af2bc5f4c4e2';C='ede84ec1-7378-451b-93f2-7a244f25c9e6'
E='588d9082-430a-43f6-affb-b05f22fe173b';EC='d0801d7d-5d23-4039-8776-a9c4c0f2ed6d'
ACCOUNTS={'O1':('organizer@example.test','ORGANIZER'),'O2':('organizer2@example.test','ORGANIZER'),'P1':('participant@example.test','PARTICIPANT'),'P2':('participant2@example.test','PARTICIPANT')}
CREDENTIAL_KEYS={'O1':'organizer','O2':'organizer2','P1':'participant','P2':'participant2'}
now=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()

class Session:
    def __init__(self,jar):
        self.jar=jar;self.opener=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar));self.token=None
    def request(self,path,method='GET',data=None):
        assert path.startswith('/api/') and '://' not in path
        assert method=='GET' or (method=='POST' and path in ('/api/auth/login','/api/auth/logout'))
        headers={'Content-Type':'application/json'}
        if self.token:headers['x-csrf-token']=self.token
        request=urllib.request.Request(ORIGIN+path,data=None if data is None else json.dumps(data).encode(),method=method,headers=headers)
        try:
            with self.opener.open(request,timeout=25) as response:status=response.getcode();raw=response.read()
        except urllib.error.HTTPError as error:status=error.code;raw=error.read()
        return status,json.loads(raw) if raw and status!=204 else None

def readback(mode,root):
    auth=root/'auth'
    if mode=='pre':auth.mkdir(mode=0o700,exist_ok=False)
    assert mode in ('pre','post') and auth.is_dir()
    destination=auth/(mode+'-public.json');assert not destination.exists()
    result={'mode':mode,'startedAt':now(),'status':'RUNNING','origin':ORIGIN,'checks':[],'identities':{},'records':{},'domainPostRequests':0,'retry':False}
    def save():destination.write_text(json.dumps(result,indent=2))
    sessions={}
    try:
        if mode=='pre':
            credentials=json.loads(subprocess.check_output(['gcloud','secrets','versions','access','3','--secret=gather-demo-password','--project=cpe334-omega-3'],text=True,stderr=subprocess.PIPE))
            assert isinstance(credentials,dict) and all(isinstance(credentials.get(k),str) and credentials[k] for k in CREDENTIAL_KEYS.values())
        for alias,(email,role) in ACCOUNTS.items():
            jar=http.cookiejar.MozillaCookieJar(str(auth/(alias+'.cookies.private')))
            session=Session(jar)
            if mode=='pre':
                status,body=session.request('/api/auth/csrf')
                result.setdefault('authenticationSteps',[]).append({'alias':alias,'step':'csrf','expected':200,'actual':status});save()
                assert status==200
                session.token=body['data']['csrfToken']
                status,body=session.request('/api/auth/login','POST',{'email':email,'password':credentials[CREDENTIAL_KEYS[alias]]})
                result['authenticationSteps'].append({'alias':alias,'step':'login','expected':200,'actual':status,'errorCode':body.get('error',{}).get('code') if isinstance(body,dict) else None});save()
                assert status==200,(alias,'login',status)
                session.token=body['data']['csrfToken']
                assert body['data']['user']['email']==email and body['data']['user']['role']==role
                jar.save(ignore_discard=True,ignore_expires=True);Path(jar.filename).chmod(0o600)
                jar=http.cookiejar.MozillaCookieJar(jar.filename);jar.load(ignore_discard=True,ignore_expires=True)
                session=Session(jar) # Verify persisted private session transport before rollout.
            else:
                jar.load(ignore_discard=True,ignore_expires=True)
            sessions[alias]=session
            status,body=session.request('/api/auth/me');assert status==200,(alias,'me',status)
            assert body['data']['email']==email and body['data']['role']==role
            result['identities'][alias]={'id':body['data']['id'],'role':role,'status':status}
            result['checks'].append({'name':'identity-'+alias,'method':'GET','path':'/api/auth/me','expected':200,'actual':status,'passed':True})
            save()
        credentials=None
        sessions['V']=Session(http.cookiejar.CookieJar())
        def check(name,alias,path,expected):
            status,body=sessions[alias].request(path)
            record={'name':name,'role':alias,'method':'GET','path':path,'expected':expected,'actual':status,'passed':status==expected}
            if expected!=200:record.update({'errorCode':body.get('error',{}).get('code') if isinstance(body,dict) else None,'privateDataAbsent':not isinstance(body,dict) or 'data' not in body})
            result['checks'].append(record);save()
            assert record['passed'] and record.get('privateDataAbsent',True),(name,status)
            return body
        def pages(name,alias,path):
            rows=[];offset=0;seen=set()
            while True:
                assert offset not in seen;seen.add(offset)
                body=check(name+'-'+str(offset),alias,path+'?offset='+str(offset),200)
                rows.extend(body['data']);offset=body['page']['nextOffset']
                if offset is None:return rows
        mine=pages('own-list','P1','/api/registrations/mine')
        assert {A,C}<={x['id'] for x in mine}
        result['ownListRead']={'rows':len(mine),'foundActive':True,'foundCancelled':True,'paginationComplete':True}
        for rid,state in [(A,'ACTIVE'),(C,'CANCELLED')]:
            value=check('own-'+state,'P1','/api/registrations/'+rid,200)['data']
            assert value['id']==rid and value['status']==state and value['participantId']==result['identities']['P1']['id']
            result['records'][rid]={k:value[k] for k in ['id','participantId','createdAt','registeredAt','cancelledAt','status']}
            result['records'][rid]['eventId']=value['event']['id']
            assert value['event']['id']==(E if rid==A else EC)
        result['events']={};result['rosters']={};result['attendance']={}
        for eid in [E,EC]:
            event=check('owner-event-'+eid[:8],'O1','/api/organizer/events/'+eid,200)['data']
            assert event['id']==eid and event['capacity']==2
            result['events'][eid]={k:event[k] for k in ['id','capacity','startsAt','registrationDeadline','registeredCount','remainingPlaces']}
            roster=pages('owner-roster-'+eid[:8],'O1','/api/events/'+eid+'/registrations')
            result['rosters'][eid]=[{k:row[k] for k in ['id','createdAt','checkedInAt','canCheckIn']} for row in roster]
            assert C not in {x['id'] for x in roster}
            assert (len(roster)==1 and roster[0]['id']==A) if eid==E else len(roster)==0
            report=check('owner-report-'+eid[:8],'O1','/api/organizer/events/'+eid+'/attendance',200)['data']
            assert report['eventId']==eid and report['activeRegistered']==(1 if eid==E else 0)
            assert report['checkedIn']==(1 if eid==E else 0) and report['notCheckedIn']==0 and report['attendancePercent']==(100 if eid==E else 0)
            result['attendance'][eid]=report
        for path in ['/api/registrations/'+A,'/api/events/'+E+'/registrations?offset=0','/api/organizer/events/'+E+'/attendance']:
            check('anonymous-denied','V',path,401)
        for alias,expected in [('P1',403),('O2',404)]:
            for path in ['/api/organizer/events/'+E,'/api/events/'+E+'/registrations?offset=0','/api/organizer/events/'+E+'/attendance']:
                check('access-denied-'+alias,alias,path,expected)
        check('foreign-participant-denied','P2','/api/registrations/'+A,404)
        if mode=='post':
            before=json.loads((auth/'pre-public.json').read_text())
            comparisons={k:result[k]==before[k] for k in ['identities','records','events','rosters','attendance','ownListRead']}
            result['prePostComparison']=comparisons;assert all(comparisons.values()),comparisons
            result['sameSavedSessionsReadAfterRollout']=True
            for alias in ACCOUNTS:
                session=sessions[alias];status,body=session.request('/api/auth/csrf');assert status==200
                session.token=body['data']['csrfToken'];status,_=session.request('/api/auth/logout','POST',{});assert status==204
            result['testSessionsSignedOut']=True
        result['status']='PASS';result['completedAt']=now();save()
    except Exception as error:
        credentials=None;result['status']='STOP_AUTH_OR_READBACK';result['errorType']=type(error).__name__;result['stoppedAt']=now();save()
        print(json.dumps({'status':result['status'],'errorType':type(error).__name__,'lastChecks':result['checks'][-2:],'completedChecks':len(result['checks'])}));return 1
    print(json.dumps({'status':'PASS','mode':mode,'completedAt':result['completedAt'],'checks':len(result['checks']),'recordIds':list(result['records']),'savedSessionPostProof':result.get('sameSavedSessionsReadAfterRollout'),'domainPostRequests':0}));return 0

if __name__=='__main__':sys.exit(readback(sys.argv[1],Path(sys.argv[2])))
