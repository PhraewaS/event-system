"""Build static operator tools before a window. No credentials or Cloud calls."""
import ast,json,pathlib
B=pathlib.Path(__file__).resolve().parents[1];O=B/'activation-live-20261203';O.mkdir(exist_ok=True)
def write(n,s):ast.parse(s);(B/n).write_text(s,encoding='utf-8')
original=B/'actual-window-2145-20261203'
auth=json.loads((original/'user-authorization.json').read_text())
auth.update(state='PENDING_EXPLICIT_NEW_WINDOW_APPROVAL',windowStart=None,windowEnd=None,approvedIngressEntryAndRestoration=False,originalUserText=None,recordedAt=None,latestInstruction='Preparation only; new maintenance and later bound execution approval required.')
if not (O/'user-authorization.json').exists():(O/'user-authorization.json').write_text(json.dumps(auth,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
ready=json.loads((original/'reviewer-readiness.json').read_text());ready.update(confirmedByUser=False,confirmedByDirectGitHubReply=False,windowStart=None,windowEnd=None,source='Pending readiness for a new activation window; prior confirmations are not extended.',reviewRef=None)
if not (O/'reviewer-readiness.json').exists():(O/'reviewer-readiness.json').write_text(json.dumps(ready,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
s=(B/'maintenance-current-2145-20261203.py').read_text(encoding='utf-8').replace('actual-window-2145-20261203','activation-live-20261203')
old="START=datetime.datetime.fromisoformat('2026-12-03T21:45:00+07:00');END=datetime.datetime.fromisoformat('2026-12-03T22:30:00+07:00')"
new="_auth=json.loads((OUT/'user-authorization.json').read_text());assert _auth['state']=='APPROVED_MAINTENANCE_ONLY','NEW_WINDOW_NOT_APPROVED'\nSTART=datetime.datetime.fromisoformat(_auth['windowStart']);END=datetime.datetime.fromisoformat(_auth['windowEnd'])"
assert old in s;s=s.replace(old,new)
s=s.replace('RESTORE_REQUIRED_BEFORE_2230','RESTORE_REQUIRED_WITHIN_APPROVED_WINDOW')
s=s.replace("save('service-before.json',project(baseline));","save('service-baseline.json',baseline);save('service-before.json',project(baseline));")
s=s.replace("r=api(URL+'?updateMask=ingress','PATCH'", "save('ingress-send-intent.json',{'state':'MAY_SEND','observedAt':NOW().isoformat(),'targetIngress':value})\n r=api(URL+'?updateMask=ingress','PATCH'")
s=s.replace("result=settle(r['data']);s=get(URL);", "result=settle(r['data']);save('ingress-send-intent.json',{'state':'SETTLED','name':result['name']});s=get(URL);")
start=s.index('def restore():');end=s.index("if __name__=='__main__':",start)
s=s[:start]+"def restore():\n sys.path.insert(0,str(BASE/'activation-tools'))\n from operations import restore as paired_restore\n return paired_restore()\n"+s[end:]
write('activation-collect.py',s)
s=(B/'read-writer-channels-2145-20261203.py').read_text(encoding='utf-8').replace('actual-window-2145-20261203','activation-live-20261203')
guard="_auth=json.loads((ROOT/'activation-live-20261203/user-authorization.json').read_text());assert _auth['state']=='APPROVED_MAINTENANCE_ONLY'\nassert datetime.datetime.fromisoformat(_auth['windowStart'])<=datetime.datetime.now(datetime.timezone.utc)<datetime.datetime.fromisoformat(_auth['windowEnd'])\n"
s=s.replace('NOW=lambda:',guard+'NOW=lambda:');write('activation-current-channels.py',s)
s=(B/'collect-current-delta-2145.py').read_text(encoding='utf-8').replace('actual-window-2145-20261203','activation-live-20261203')
old="assert datetime.datetime.fromisoformat('2026-12-03T21:45:00+07:00')<=datetime.datetime.now(datetime.timezone.utc)<datetime.datetime.fromisoformat('2026-12-03T22:15:00+07:00')"
new="_auth=json.loads((O/'user-authorization.json').read_text());assert _auth['state']=='APPROVED_MAINTENANCE_ONLY'\nassert datetime.datetime.fromisoformat(_auth['windowStart'])<=datetime.datetime.now(datetime.timezone.utc)<datetime.datetime.fromisoformat(_auth['windowEnd'])"
assert old in s;s=s.replace(old,new).replace('2026-12-03T11:19:43.774389+00:00','2026-12-03T14:46:40.586357+00:00').replace('2026-12-03T12:16:43.388398+00:00','2026-12-03T14:46:40.586357+00:00')
write('activation-current-delta.py',s)
s=(B/'assemble-current-proof-2145.py').read_text(encoding='utf-8').replace('actual-window-2145-20261203','activation-live-20261203').replace('for21:45–22:30','for the exact approved activation window')
write('activation-assemble.py',s)
s=(B/'retain-actual-review-2145.py').read_text(encoding='utf-8').replace('actual-window-2145-20261203','activation-live-20261203')
s=s.replace("B/'maintenance-current-2145-20261203.py'","B/'activation-collect.py'")
# The old review tool could retain an expired content review without readback;
# callers must check review-usability before execution, not treat it as approval.
write('activation-retain-review.py',s)
print('STATIC_COLLECTION_TOOLS_BUILT; pending approval; no cloud/SQL/maintenance')
if __name__=='__main__':pass
