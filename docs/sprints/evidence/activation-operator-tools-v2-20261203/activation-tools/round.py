"""Prepared stages, no implicit current review or execution approval."""
import concurrent.futures,subprocess,sys
from operations import *
def run(name,*args):
    r=subprocess.run([sys.executable,'-X','utf8',str(BASE/name),*args],capture_output=True,text=True,encoding='utf-8')
    require(r.returncode==0,'Stage stopped: '+name)
    return r.stdout.strip()
def collect():
    window()
    try:
        with stage_claim('collect') as token:return _collect(token)
    except Exception:
        if (OUT/'service-baseline.json').exists() and not (OUT/'window-restored.json').exists():
            try:restore()
            except Exception:save('RESTORE-REQUIRES-OPERATOR.json',{'observedAt':NOW().isoformat(),'automaticRetry':False})
        raise

def _collect(stage_token):
    require(load('reviewer-readiness.json')['confirmedByUser'] is True,'Reviewer not ready for this window')
    require(not (OUT/'service-before.json').exists(),'Collection already started; no automatic replay')
    with (OUT/'paired-restoration-watchdog.log').open('ab') as log:
        p=subprocess.Popen([sys.executable,'-X','utf8',str(BASE/'activation-tools/watchdog.py')],stdout=log,stderr=log,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
        save('watchdog.json',{'pid':p.pid,'restoreDeadlinePolicy':'Five minutes before approved end, only atomic-claimed known safe state.'})
    run('activation-collect.py','collect',stage_token)
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        jobs=[pool.submit(run,n) for n in ('activation-current-channels.py','activation-current-delta.py')]
        for job in jobs:job.result()
    from assess_and_observe import main as assess
    assess();run('activation-assemble.py')
    from publish_review import publish
    return publish()

def review(comment_id):
    window();run('activation-retain-review.py',comment_id)
    from bind_review import main as bind
    bind();return load('execution-approval.PENDING.json')
def execute_and_restore():
    from execute import execute
    try:result=execute()
    except Exception:
        if not (OUT/'activation-send-intent.json').exists() and (OUT/'service-baseline.json').exists():restore()
        raise
    restored=restore()
    return {'activation':result,'restoration':restored}
if __name__=='__main__':
    try:
        action=sys.argv[1]
        if action=='collect':result=collect()
        elif action=='review':result=review(sys.argv[2])
        elif action=='execute':result=execute_and_restore()
        elif action=='restore':result=restore()
        else:raise ValueError('Unknown stage')
        print(json.dumps(result,ensure_ascii=False))
    except Exception as e:
        print(json.dumps({'stopped':True,'errorType':type(e).__name__,'rawCredentialsPrinted':False,'automaticRetry':False}));sys.exit(1)
