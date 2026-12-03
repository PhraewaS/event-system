"""Offline-capable per-window coordination and phase/attempt-bound journals."""
import json,os,pathlib,uuid
def require(value,message):
    if not value:raise ValueError(message)
def atomic_write(path,value):
    temp=path.with_name(path.name+'.'+uuid.uuid4().hex+'.tmp')
    temp.write_text(json.dumps(value,indent=2)+'\n',encoding='utf-8');temp.replace(path)
def create_exclusive(path,value):
    try:fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    except FileExistsError:raise ValueError('Existing active/unknown claim or attempt; never steal/retry') from None
    with os.fdopen(fd,'w',encoding='utf-8') as f:json.dump(value,f);f.write('\n')
class StageClaims:
    def __init__(self,root,window_key):
        self.root=pathlib.Path(root);self.root.mkdir(parents=True,exist_ok=True)
        self.path=self.root/'stage-claim.json';self.window_key=window_key
    def acquire(self,stage):
        require(stage in ('collect','execute','restore'),'Invalid stage')
        record={'claimId':uuid.uuid4().hex,'stage':stage,'windowKey':self.window_key,'pid':os.getpid(),'state':'ACTIVE'}
        create_exclusive(self.path,record);return record['claimId']
    def validate(self,token,stage):
        require(self.path.is_file(),'Stage not claimed')
        try:r=json.loads(self.path.read_text(encoding='utf-8'))
        except (ValueError,OSError):raise ValueError('Stage claim unreadable; stop') from None
        require(r.get('claimId')==token and r.get('stage')==stage and r.get('windowKey')==self.window_key and r.get('state')=='ACTIVE','Stage claim mismatch/unknown')
        return r
    def finish(self,token,stage,*,retain_unknown=False):
        record=self.validate(token,stage)
        if retain_unknown:record['state']='UNKNOWN_REQUIRES_OPERATOR';atomic_write(self.path,record)
        else:self.path.unlink()
class IngressJournals:
    targets={'entry':'INGRESS_TRAFFIC_INTERNAL_ONLY','restoration':'INGRESS_TRAFFIC_ALL'}
    def __init__(self,root,window_key,service,uid):
        self.root=pathlib.Path(root);self.root.mkdir(parents=True,exist_ok=True)
        self.window_key=window_key;self.service=service;self.uid=uid
        self.operation_prefix=service.split('/services/')[0]+'/operations/'
    def path(self,phase):
        require(phase in self.targets,'Invalid ingress phase');return self.root/('ingress-'+phase+'-journal.json')
    def exists(self,phase):return self.path(phase).is_file()
    def begin(self,phase):
        r={'phase':phase,'attemptId':uuid.uuid4().hex,'windowKey':self.window_key,'service':self.service,'serviceUid':self.uid,'targetIngress':self.targets[phase],'state':'MAY_SEND','operationName':None,'receiptForAttemptId':None}
        create_exclusive(self.path(phase),r);return r['attemptId']
    def load(self,phase):
        r=json.loads(self.path(phase).read_text(encoding='utf-8'))
        require(r.get('phase')==phase and r.get('windowKey')==self.window_key and r.get('service')==self.service and r.get('serviceUid')==self.uid and r.get('targetIngress')==self.targets[phase],'Ingress phase/window/target mismatch')
        require(isinstance(r.get('attemptId'),str) and len(r['attemptId'])==32,'Attempt identity missing')
        return r
    def receipt(self,phase,attempt_id,operation_name):
        r=self.load(phase);require(r['attemptId']==attempt_id and r['state']=='MAY_SEND' and r['operationName'] is None,'Wrong/already-receipted attempt')
        require(isinstance(operation_name,str) and operation_name.startswith(self.operation_prefix) and len(operation_name.split('/'))==6,'Wrong operation scope')
        other='entry' if phase=='restoration' else 'restoration'
        if self.exists(other):require(self.load(other).get('operationName')!=operation_name,'Operation belongs to another phase')
        r.update(state='RECEIPT',operationName=operation_name,receiptForAttemptId=attempt_id);atomic_write(self.path(phase),r)
    def require_receipt(self,phase,attempt_id=None):
        r=self.load(phase)
        require(attempt_id is None or r['attemptId']==attempt_id,'Wrong ingress attempt')
        require(r['state'] in ('RECEIPT','SETTLED','FAILED') and r['receiptForAttemptId']==r['attemptId'] and isinstance(r['operationName'],str) and r['operationName'].startswith(self.operation_prefix) and len(r['operationName'].split('/'))==6,'Unknown send: no receipt for this phase/attempt')
        return r
    def settle(self,phase,attempt_id,*,succeeded):
        r=self.require_receipt(phase,attempt_id);r['state']='SETTLED' if succeeded else 'FAILED';atomic_write(self.path(phase),r)
