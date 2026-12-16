"""Read-only verification of promotion artifacts and preserved product inputs."""
from pathlib import Path
import json,hashlib,subprocess,re
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT)
m=json.loads((HERE/'report-manifest.json').read_text(encoding='utf-8'));rt=json.loads((HERE/'runtime-inputs.json').read_text(encoding='utf-8'));ci=json.loads((HERE/'staging-ci.json').read_text(encoding='utf-8'));limits=json.loads((HERE/'remaining-evidence.json').read_text(encoding='utf-8'));q=json.loads((HERE/'report-qa.json').read_text(encoding='utf-8'))
assert hashlib.sha256((HERE/m['report']['path']).read_bytes()).hexdigest()==m['report']['sha256']==q['sha256']
assert q['pages']==213 and q['visualReview']=='PASS' and not q['badLinkTargets']
assert ci['run']['event']=='push' and ci['run']['head_sha']==m['stagingCommit']==ci['actualCheckout']
assert ci['run']['conclusion']=='success' and len(ci['jobs'])==2 and all(j['conclusion']=='success' for j in ci['jobs'])
assert not limits['uiEvidence']['humanAttestation'] and limits['personalWholeReportSignoffs']=={'PhraewaS':None,'guluJa':None}
assert not m['actualMainMerge'] and not m['unmetCriteriaClaimedComplete']
current=[]
for row in git('ls-tree','-r','-z','HEAD').split(b'\0'):
 if not row:continue
 meta,path=row.split(b'\t',1);path=path.decode()
 if path.startswith('docs/') or path=='README.md':continue
 mode,kind,sha=meta.decode().split();current.append({'path':path,'mode':mode,'type':kind,'gitBlobSha1':sha})
assert current==rt['inputs'] and len(current)==294
for path in git('diff','--name-only',m['productCommit']).decode().splitlines():assert path.startswith('docs/') or path=='README.md',path
for path in git('ls-files','--others','--exclude-standard').decode().splitlines():assert path.startswith('docs/') or path=='README.md',path
links=0
for p in [ROOT/'README.md',ROOT/'docs/final-demo/README.md',HERE/'README.md']:
 for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
  if re.match(r'\w+://',target) or target.startswith('#'):continue
  dest=(p.parent/target.split('#')[0]).resolve();assert dest.exists(),(str(p),target);links+=1
print(json.dumps({'reportHash':'PASS','pdfVisualAndLinks':'PASS','actualStagingCi':'PASS','productNonDocInputsEqualF':len(current),'localMarkdownLinks':links,'humanAttestation':False,'mainMergePerformed':False}))
