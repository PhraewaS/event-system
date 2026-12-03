"""Authorized candidate operator helpers. Credentials remain in memory."""
import json,os,pathlib,subprocess,sys,urllib.error,urllib.request
PROJECT='cpe334-omega-3';NUMBER='297614851283';REGION='asia-southeast1'
SHA='89d0d065dddfe015c74c001c76da47981ceb4bf1'
OUT=pathlib.Path(__file__).parent
SDK=pathlib.Path(os.environ['LOCALAPPDATA'])/'GatherGcpPrep/sdk-594.0.1/google-cloud-sdk/lib/gcloud.py'
ENV=os.environ.copy();ENV['CLOUDSDK_CONFIG']=str(pathlib.Path(ENV['LOCALAPPDATA'])/'GatherGcpPrep/gcloud-config');ENV['CLOUDSDK_CORE_LOG_HTTP']='false';ENV['CLOUDSDK_CORE_DISABLE_PROMPTS']='1'
def gcloud(args,timeout=60):
    return subprocess.run([sys.executable,str(SDK),*args,'--account=natthawadee.phukhamao@gmail.com','--quiet','--verbosity=error'],env=ENV,capture_output=True,text=True,encoding='utf-8',timeout=timeout)
def token():
    p=gcloud(['auth','print-access-token'])
    if p.returncode:raise RuntimeError('Authorized operator login required.')
    return p.stdout.strip()
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a,**k):raise ValueError('Redirect rejected.')
def api(url,method='GET',body=None):
    req=urllib.request.Request(url,method=method,data=None if body is None else json.dumps(body).encode(),headers={'Authorization':'Bearer '+token(),'Content-Type':'application/json'})
    try:
        with urllib.request.build_opener(NoRedirect()).open(req,timeout=50) as r:return {'http':r.status,'data':json.load(r)}
    except urllib.error.HTTPError as error:
        # Google error messages may contain only resource names here, but never
        # collect arbitrary response bodies/credentials in evidence.
        return {'http':error.code,'error':'GOOGLE_REQUEST_REJECTED'}
def save(name,data):
    (OUT/name).write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
