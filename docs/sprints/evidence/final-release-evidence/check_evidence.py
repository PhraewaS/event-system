"""Read-only evidence/source audit; no network, product execution or credential access.
Default is derivative/source consistency. --original-evidence checks immutable raw Git records.
--comment-snapshot-dir points to authenticated gh API comment JSONs named <id>.json.
"""
from pathlib import Path
import argparse,copy,hashlib,json,re,subprocess
ROOT=Path(__file__).resolve().parents[4]; HERE=Path(__file__).resolve().parent
APP='89d0d065dddfe015c74c001c76da47981ceb4bf1'; RELEASE='d3911aa0c8bb7858a4a42baf118d11f67e4c1159'; STAGE='6132b2e2c972bee3da8662a572ba8fecfb2f4f95'
TAG='5ef8268440238a1d5e18ad511dcec34375bd3155'; DIGEST='sha256:37dd0a6285618c9ce0467ce6a0f5e85eae24ac29a587b71df9776e52824dee62'
SOURCES={'deployment-20261204.json': ('d262dbb45de9cde1e71928879063d3967b99907a', 'docs/sprints/evidence/main109-completion-20261204/deployment-metadata-readonly.json', 'raw'), 'runtime-equivalence-20261204.json': ('d262dbb45de9cde1e71928879063d3967b99907a', 'docs/sprints/evidence/main109-completion-20261204/runtime-build-input-equivalence.json', 'raw'), 'f05-readiness-20261204.json': ('d262dbb45de9cde1e71928879063d3967b99907a', 'docs/sprints/evidence/main109-completion-20261204/F05-COMPLETION-READINESS.json', 'raw'), 'manual-recovery-projection.json': ('88c8e97120b14268ff8b2d863d50b0ef6d685507', 'docs/sprints/evidence/activation-manual-recovery-result-20261203/manual-recovery-outcome.json', 'recovery_projection'), 'lifecycle-20261204.json': ('d943e09bb69a6ed8072f81aa1346b82b088c7b8d', 'docs/sprints/evidence/lifecycle-acceptance-20261204/LIVE-RESULT.json', 'raw')}
COMMENT_IDS=[7402019155, 7402093601, 7347314194, 7347716197, 7347907935, 7390377845, 7385892220, 7347893055, 7347703999, 7348789543]
OBJECTS={}
def need(ok,msg):
 if not ok:raise ValueError(msg)
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT)
def blob(ref,path):
 if not OBJECTS:
  specs=[]
  for commit in [APP,RELEASE,STAGE]:specs.extend(commit+':'+n for n in git('ls-tree','-r','--name-only',commit).decode().splitlines())
  data=subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=('\n'.join(specs)+'\n').encode());pos=0
  for spec in specs:
   e=data.index(b'\n',pos);h=data[pos:e].split();need(h[1]==b'blob','Git source is not blob');n=int(h[2]);start=e+1;OBJECTS[spec]=data[start:start+n];pos=start+n+1
 return OBJECTS[ref+':'+path]
def sha(b):return hashlib.sha256(b).hexdigest()
def read(path):return json.loads(path.read_text(encoding='utf-8-sig'))
def normalized(path):return path.read_bytes() if path.suffix=='.png' else path.read_bytes().replace(b'\r\n',b'\n')
def local(name):
 p=(HERE/name).resolve();need(p.is_relative_to(HERE) and p.is_file(),'Missing/foreign evidence path');return p
def project_recovery(raw):
 d=json.loads(raw);keys=['state','observedAt','manualRecovery','coreAutomaticVerificationPassed','coordinatorSuccessClaimed','lifecycle','revision','traffic','ingress','http','lifecyclePatchRetried','sqlSessionTerminationUsed','businessDataTestsRun'];o={k:d[k] for k in keys};o['serviceIdentity']={k:d['service'][k] for k in ['name','uid','uri','urls','latestReadyRevision']};o['image']=d['service']['template']['containers'][0]['image'];return o
def validate(d, report_override=None):
 need(d['issue']==123 and d['stagingBase']==STAGE,'Issue/base binding')
 a=d['assessed'];need(a==dict(tag='v1.0.0',tagObject=TAG,commit=RELEASE,tagRuleset=29280945,mainCi=48786127128,mainArtifact=16524220681),'Assessed tag/commit/CI binding')
 need(git('rev-parse','v1.0.0').decode().strip()==TAG and git('rev-parse','v1.0.0^{commit}').decode().strip()==RELEASE,'Local immutable tag object/target')
 names=git('ls-tree','-r','--name-only',APP,'server','client','package.json','package-lock.json','vite.config.ts','Dockerfile','.dockerignore').decode().splitlines()
 need(len(names)==37 and set(d['dockerInputs'])==set(names),'Docker COPY/build input closure')
 for name,h in d['dockerInputs'].items():need(sha(blob(APP,name))==sha(blob(RELEASE,name))==sha(blob(STAGE,name))==sha(normalized(ROOT/name))==h,'Docker input drift: '+name)
 changed=git('diff','--name-only',APP,RELEASE).decode().splitlines();need(len(changed)==57 and d['changedOutsideDockerInputs']==changed and not set(changed)&set(names),'Outside-input diff inventory')
 product=json.loads(blob(RELEASE,'docs/sprints/evidence/final-candidate/candidate-results.json'))['productInputSha256'];need(len(product)==113,'Runtime manifest count')
 for name,h in product.items():need(sha(normalized(ROOT/name))==h,'Current product input changed: '+name)
 current=set(git('diff','--name-only',STAGE,'HEAD').decode().splitlines())|set(git('diff','--name-only','HEAD').decode().splitlines())|set(git('diff','--cached','--name-only').decode().splitlines())
 need(all(p=='README.md' or p=='docs/sprints/final-release-evidence.md' or p.startswith('docs/sprints/evidence/final-release-evidence/') for p in current),'Non-packet/historical source modification')
 dep=d['deployment'];meta=read(local('originals/deployment-20261204.json'));recovery=read(local('originals/manual-recovery-projection.json'));life=read(local('originals/lifecycle-20261204.json'))
 need(dep['imageSource']==APP and dep['imageDigest']==DIGEST and dep['imageUri']==meta['image']=='asia-southeast1-docker.pkg.dev/cpe334-omega-3/gather/gather@'+DIGEST,'Image/source/digest binding')
 need(dep['service']==meta['service']=='projects/cpe334-omega-3/locations/asia-southeast1/services/gather' and dep['serviceUid']==meta['serviceUid']=='cfc807f4-7b0e-4bc4-9f35-c1d5a3d3f39d','GCP service identity')
 need(dep['recordedRevision']=='gather-00017-6hd' and meta['latestReadyRevision']==dep['service']+'/revisions/gather-00017-6hd' and meta['deployedAppSourceSha']==APP,'Recorded revision/source')
 need(dep['metadataObservedAt']==meta['observedAt']=='2026-12-04T05:06:45.907398+00:00' and meta['lifecycle']=='true' and meta['ready'] and meta['traffic'][0]['revision']=='gather-00017-6hd' and meta['traffic'][0]['percent']==100,'Dated deployment metadata')
 need(dep['recordedLifecycle'] is True and dep['recordedReady'] is True and dep['recordedTraffic']==100,'Recorded flags')
 need(dep['currentLiveMetadata']=='NOT_RECHECKED' and dep['currentRegistryAndCloudBuild']=='NOT_REQUERIED' and dep['exactTagBuiltOrDeployed'] is False and dep['newDeployment'] is False,'Unsupported new/current cloud claim')
 need(dep['serviceUrls']==recovery['serviceIdentity']['urls'] and recovery['image']==dep['imageUri'],'Historical recovery service/image binding')
 limits=d['limits'];need(limits['activationOutcome']==recovery['state']=='MANUAL_RECOVERY_VERIFIED_ENABLED' and limits['automaticCoordinatorVerified'] is False and recovery['coreAutomaticVerificationPassed'] is False and recovery['coordinatorSuccessClaimed'] is False,'Manual recovery relabeled automatic')
 need(limits['controlledFinalRestartPersistence']=='NOT_VERIFIED' and limits['fullProductCompose']=='NOT_VERIFIED' and limits['originalProjectShutdown']=='NOT_CONFIRMED' and limits['newIndependentCloudUat']=='NOT_EXECUTED' and limits['newProductOrCloudExecution'] is False and limits['finalCloudAcceptance']=='INCOMPLETE','Unsupported final PASS')
 need(life['sourceSha']==APP and life['revision']=='gather-00017-6hd' and life['lifecycle'] is True and life['checks']['sameRegistrationIdAndCreatedAt'] and life['checks']['reactivatedStatePersistedAfterReloadAndIndependentSqlConnection'],'Lifecycle original binding')
 need(len(d['sourceRecords'])==5 and {r['file'] for r in d['sourceRecords']}=={'originals/'+n for n in SOURCES},'Unique complete original record inventory')
 for row in d['sourceRecords']:
  name=Path(row['file']).name;need(name in SOURCES and row['file']=='originals/'+name,'Original local name')
  commit,path,kind=SOURCES[name];need(row['sourceCommit']==commit and row['sourcePath']==path and row['sourceUrl']=='https://github.com/PhraewaS/event-system/blob/'+commit+'/'+path and row['kind']==kind,'Immutable source reference drift')
  need(sha(local(row['file']).read_bytes())==row['localSha256'] and re.fullmatch('[0-9a-f]{64}',row['originalSha256']),'Evidence derivative hash')
  if kind=='raw':need(row['originalSha256']==row['localSha256'],'Raw original/derivative hash mismatch')
 comments=read(local('originals/comments.json'));need([c['id'] for c in comments]==COMMENT_IDS and sha(local('originals/comments.json').read_bytes())==d['commentSnapshotSha256'],'Comment inventory/hash')
 for c in comments:
  issue=9 if c['id'] in [7347314194,7347716197,7347907935] else 8
  need(c['url']==f"https://github.com/PhraewaS/event-system/issues/{issue}#issuecomment-{c['id']}" and c['author'] in ['guluJa','PhraewaS'] and sha(c['body'].encode())==c['bodySha256'],'Comment author/reference/body binding')
 need(life['registration']['id'] in next(c['body'] for c in comments if c['id']==7347907935),'Cross-record persisted ID')
 rows=d['reuse'];need([x['id'] for x in rows]==[f'REUSE-{i:02}' for i in range(1,9)],'Reuse matrix inventory')
 need(rows[3]['source']=='89d0d06 / gather-00016-wvx / lifecycle=false' and rows[4]['source']=='89d0d06 / gather-00016-wvx / lifecycle=false','Revision16 checks silently promoted')
 need(rows[6]['result']=='HISTORICAL_CROSS_RECORD_ID_SUPPORT' and 'Not a controlled' in rows[6]['remaining'] and 'R5.2NOT_MANUALLY_TESTED' in rows[7]['remaining'],'Reuse/persistence/UAT limits')
 report=(ROOT/'docs/sprints/final-release-evidence.md').read_text(encoding='utf-8-sig') if report_override is None else report_override
 evidence_by_row=[
  ['https://github.com/PhraewaS/event-system/issues/121#issuecomment-7621317269'],
  ['originals/deployment-20261204.json'],
  ['originals/lifecycle-20261204.json'],
  ['https://github.com/PhraewaS/event-system/issues/9#issuecomment-7347314194'],
  ['https://github.com/PhraewaS/event-system/issues/8#issuecomment-7347703999','https://github.com/PhraewaS/event-system/issues/8#issuecomment-7347893055'],
  ['https://github.com/PhraewaS/event-system/issues/9#issuecomment-7347314194'],
  ['https://github.com/PhraewaS/event-system/issues/9#issuecomment-7347907935','originals/lifecycle-20261204.json'],
  ['https://github.com/PhraewaS/event-system/issues/116#issuecomment-7616579181','originals/manual-recovery-projection.json']]
 need(all(row['evidence']==expected for row,expected in zip(rows,evidence_by_row)), 'Reuse evidence source mapping differs')
 need('**Current live metadata NOT_RECHECKED; final cloud acceptance INCOMPLETE.**' in report,'Rendered acceptance boundary')
 for row in rows:
  rendered=next((line for line in report.splitlines() if line.startswith('| '+row['id']+' ')), '')
  expected='| '+row['id']+' '+row['area']+' | '+row['source']+'; '+row['recorded']+' | **'+row['result']+'**. Expected: '+row['expected']+' Actual: '+row['actual']
  need(rendered.startswith(expected) and rendered.endswith('| '+row['remaining']+' |'),'Rendered reuse row differs: '+row['id'])
  links=re.findall(r'\]\(([^)]+)\)',rendered)
  need(links==[e if e.startswith('https://') else 'evidence/final-release-evidence/'+e for e in row['evidence']],'Rendered evidence link differs: '+row['id'])
  for evidence in row['evidence']:
   if not evidence.startswith('https://'):local(evidence)
 need(d['followupIssue']==118 and d['featureIssueMustStayOpen']==9,'Open followups')
 for p in (HERE/'originals').glob('*.json'):
  need(not re.search(rb'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}',p.read_bytes()),'Private-key/token-shaped evidence')
 refs=0
 for p in [ROOT/'README.md',ROOT/'docs/sprints/final-release-evidence.md']:
  for target in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8-sig')):
   if re.match(r'[a-z]+://',target):continue
   name,_,fragment=target.partition('#');q=(p.parent/name).resolve();need(q.is_relative_to(ROOT) and q.is_file(),'Broken local reference '+target);refs+=1
 git('diff',STAGE,'--check');return refs
def main():
 parser=argparse.ArgumentParser();parser.add_argument('--self-test',action='store_true');parser.add_argument('--original-evidence',action='store_true');parser.add_argument('--comment-snapshot-dir',type=Path);args=parser.parse_args()
 d=read(HERE/'release-evidence.json');refs=validate(d);original='NOT_REQUESTED; derivative/source consistency only';raw_count=0;comment_count=0
 if args.original_evidence:
  for row in d['sourceRecords']:
   raw=git('show',row['sourceCommit']+':'+row['sourcePath']);need(sha(raw)==row['originalSha256'],'Original Git evidence hash')
   expected=project_recovery(raw) if row['kind']=='recovery_projection' else json.loads(raw);need(read(local(row['file']))==expected,'Original/derivative content');raw_count+=1
  original='PASS: immutable original Git records reconciled'
 if args.comment_snapshot_dir:
  for c in read(local('originals/comments.json')):
   raw=read(args.comment_snapshot_dir/(str(c['id'])+'.json'));need(raw['id']==c['id'] and raw['html_url']==c['url'] and raw['user']['login']==c['author'] and raw['body']==c['body'] and raw['updated_at']==c['updatedAt'],'Original authenticated comment snapshot differs');comment_count+=1
 n=0
 if args.self_test:
  for mutate in [lambda x:x['assessed'].update(commit=APP),lambda x:x['deployment'].update(imageDigest='sha256:'+'0'*64),lambda x:x['deployment'].update(imageSource=RELEASE),lambda x:x['deployment'].update(currentLiveMetadata='PASS'),lambda x:x['reuse'][3].update(source='89d0d06 / gather-00017-6hd / lifecycle=true'),lambda x:x['sourceRecords'][0].update(sourceUrl='https://github.com/PhraewaS/event-system/blob/'+APP+'/wrong.json'),lambda x:x['dockerInputs'].pop('Dockerfile'),lambda x:x['limits'].update(activationOutcome='AUTOMATIC_VERIFIED'),lambda x:x['limits'].update(controlledFinalRestartPersistence='PASS'),lambda x:x.update(commentSnapshotSha256='0'*64),lambda x:x['reuse'][0].update(actual='All production journeys PASS on v1.0.0'),lambda x:x['sourceRecords'].__setitem__(1,copy.deepcopy(x['sourceRecords'][0])),lambda x:x['reuse'][0].update(evidence=['https://github.com/PhraewaS/event-system/issues/99999#issuecomment-0']),lambda x:x['sourceRecords'][0].update(originalSha256='0'*64)]:
   bad=copy.deepcopy(d);mutate(bad)
   try:validate(bad)
   except ValueError:n+=1
   else:raise ValueError('Negative control accepted fabricated evidence')
  report=(ROOT/'docs/sprints/final-release-evidence.md').read_text(encoding='utf-8-sig')
  bad_report=report.replace('[source report](https://github.com/PhraewaS/event-system/issues/121#issuecomment-7621317269)','[source report](https://github.com/PhraewaS/event-system/issues/99999#issuecomment-0)')
  need(bad_report!=report,'Rendered link negative control was not applied')
  try:validate(d,report_override=bad_report)
  except ValueError:n+=1
  else:raise ValueError('Negative control accepted substituted rendered evidence link')
 print(json.dumps(dict(result='PASS',assessedTag='v1.0.0',assessedCommit=RELEASE,imageSource=APP,dockerInputs=37,changedOutsideInputs=57,currentRuntimeInputs=113,immutableGitRecords=5,originalGitRecordsChecked=raw_count,commentRecords=10,originalCommentsChecked=comment_count,reuseRows=8,localReferences=refs,negativeControlsRejected=n,originalEvidenceMode=original,currentLiveMetadata='NOT_RECHECKED',registryBuildProvenance='NOT_REQUERIED',finalCloudAcceptance='INCOMPLETE'),indent=2))
if __name__=='__main__':
 try:main()
 except (ValueError,KeyError,OSError,subprocess.CalledProcessError) as e:raise SystemExit('FAIL: '+str(e))
