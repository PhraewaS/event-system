"""Bounded paired restoration. A possible send without success NEVER reopens."""
import time
from operations import *
def main():
    _,_,end=window();deadline=end-datetime.timedelta(minutes=5)
    while NOW()<deadline:
        if (OUT/'window-restored.json').exists():return
        time.sleep(10)
    if (OUT/'window-restored.json').exists() or not (OUT/'service-baseline.json').exists():return
    if (OUT/'activation-attempt.json').exists() and not (OUT/'activation-result.json').exists():
        save('WATCHDOG-DEFERRED-TO-ACTIVE-EXECUTOR.json',{'observedAt':NOW().isoformat(),'reason':'Execution attempt in progress or unresolved; never race the executor by reopening ingress.','automaticPatchOrUnlock':False})
        return
    try:restore()
    except Exception as e:
        save('CRITICAL-MAINTENANCE-REQUIRES-OPERATOR.json',{'observedAt':NOW().isoformat(),'errorType':type(e).__name__,'sendMayHaveStarted':(OUT/'activation-send-intent.json').exists(),'automaticPatchOrUnlock':False,'action':'Keep maintenance. Inspect exact operation and actual barrier/process state; do not blindly repeat PATCH or reopen public access.'})
if __name__=='__main__':main()
