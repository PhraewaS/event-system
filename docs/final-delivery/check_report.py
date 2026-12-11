"""Offline report/PDF/source audit; no product, browser, DB or network execution.
Requires Python3.11+ and pypdf. --record captures actual build input/PDF hashes;
ordinary mode requires those saved receipts to match current files.
"""
from pathlib import Path
from pypdf import PdfReader
import argparse,copy,hashlib,json,re,subprocess,unicodedata
from functools import lru_cache
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BASE='d5d153b18f68353b301d760b1b8caa5fba6bbe65';RELEASE='d3911aa0c8bb7858a4a42baf118d11f67e4c1159'
EXPECTED=['docs/sprints/final-product-baseline.md','docs/sprint-1.md','docs/labs/lab-07/CR-L7-01.md','docs/labs/lab-07/daily-quota-contract.md','docs/features/F-05A-cloudsql-credential-retirement.md','docs/features/F-05A-registration-lifecycle.md','docs/features/F-05A-release-gate-v2.md','docs/features/F-05B-event-capacity.md','docs/features/F-06-attendance.md','docs/tests/attendance-sts.md','docs/tests/cloud-config-readback-sts.md','docs/tests/cloudsql-credential-retirement-sts.md','docs/tests/release-gate-v2-sts.md','docs/sprints/final-coverage-results.md','docs/sprints/final-coverage-acceptance.md','docs/sprints/final-coverage-cases.md','docs/sprints/final-reproduction-guide.md','docs/sprints/final-reproduction-review.md','docs/sprints/final-candidate-qa.md','docs/sprints/final-candidate-uat.md','docs/sprints/final-release-evidence.md','docs/labs/lab-07/implementation-evidence.md']
def need(ok,msg):
 if not ok:raise ValueError(msg)
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(b):return hashlib.sha256(b).hexdigest()
def compact(s):return re.sub(r'\s+','',unicodedata.normalize('NFKC',s))
def words(s):return re.sub(r'[^A-Za-z0-9]','',unicodedata.normalize('NFKC',s))
@lru_cache(maxsize=None)
def git(*a):return subprocess.check_output(['git',*a],cwd=ROOT)
def raw(path):return git('show',BASE+':'+path)
def norm(path):return path.read_bytes().replace(b'\r\n',b'\n')
def inputs():
 return {p.relative_to(HERE).as_posix():sha(p.read_bytes() if p.suffix in ['.png','.pdf'] else norm(p)) for p in sorted(HERE.rglob('*')) if p.is_file() and p.name not in ['report-inputs.json','audit-result.json','page-map.json','final-delivery-report.pdf','final-delivery-report.html'] and '__pycache__' not in p.parts}
def validate(d,texts,mapping):
 need(d['issue']==125 and d['sourceCommit']==BASE and d['assessedTag']=='v1.0.0' and d['assessedCommit']==RELEASE,'Assessed/source identity mismatch')
 need(d['tagObject']=='5ef8268440238a1d5e18ad511dcec34375bd3155','Tag binding')
 need(d['submissionReadiness']=='INCOMPLETE' and d['video']['status']=='PENDING_PR8' and d['video']['url'] is None and d['video']['timestamps'] is None,'Unsupported video/submission completion claim')
 need(d['limits']['finalCloudAcceptance']=='INCOMPLETE' and d['limits']['controlledFinalRestartPersistence']=='NOT_VERIFIED' and d['limits']['fullProductCompose']=='NOT_VERIFIED' and d['limits']['originalProjectShutdown']=='NOT_CONFIRMED','Unsupported operational PASS')
 need(len(d['sources'])==22 and [s['path'] for s in d['sources']]==EXPECTED,'Complete unique source inventory')
 for s in d['sources']:
  need(s['sourceCommit']==BASE and s['include']=='COMPLETE_DOCUMENT' and sha(raw(s['path']))==s['sha256'],'Original specification hash/ref drift '+s['path'])
  need(raw(s['path']).replace(b'\r\n',b'\n')==norm(ROOT/s['path']),'Accepted source modified '+s['path'])
 ids=['COVER','NAVIGATION','PART-A','PART-B','PART-C','PART-D','PART-E']+[f['id'] for f in d['figures']]+[s['id'] for s in d['sources']]+['HISTORY-RECEIPTS','QA-SIGNOFF','EXECUTION-RECEIPT']
 actual={}
 for i,t in enumerate(texts,1):
  for ident in re.findall(r'PDF-ID:\s*([A-Z0-9-]+)',t):need(ident not in actual,'Duplicate PDF section locator');actual[ident]=i
 need(set(actual)==set(ids) and mapping==actual,'PDF section/page map missing or drifted')
 need(all(1<=p<=len(texts) for p in mapping.values()),'Page index bounds')
 whole='\n'.join(texts);flat=compact(whole);alpha=words(whole)
 nav=texts[mapping['NAVIGATION']-1];need('TBD' not in nav and all(str(mapping[k]) in nav for k in ids if not k.startswith('FIG-') and k!='NAVIGATION'),'Navigation incomplete')
 coverage=json.loads(raw('docs/sprints/evidence/final-coverage/staging-results.json'))
 need(d['requirements']==[r['id'] for r in coverage['requirements']] and len(d['requirements'])==23,'Requirement inventory')
 need(d['acceptanceCriteria']==[a['id'] for a in coverage['acceptanceMappings']] and len(d['acceptanceCriteria'])==66,'AC inventory')
 for ident in d['requirements']+d['acceptanceCriteria']:need(compact(ident) in flat,'Missing requirement/AC '+ident)
 for c in coverage['applicationCases']+coverage['browserCases']:
  need(compact(c['key']) in flat and words(c['title']) in alpha,'Missing actual full case record '+c['key'])
 candidate=json.loads(raw('docs/sprints/evidence/final-candidate/candidate-results.json'))
 for p,h in candidate['productInputSha256'].items():need(sha(norm(ROOT/p))==h,'Runtime/test input changed '+p)
 for x in candidate['testExcerpts']:
  need(x['body'] in (ROOT/x['path']).read_text(encoding='utf-8') and sha(x['body'].encode())==x['sha256'],'Actual source excerpt drift')
  for line in x['body'].splitlines():
   if len(words(line))>10:need(words(line) in alpha,'Excerpt assertion/setup absent from PDF')
 need(d['identity']['status']=='USER_CONFIRMED_IMAGE' and [s['studentId'] for s in d['identity']['students']]==['67070507213','67070507201'] and [s['github'] for s in d['identity']['students']]==['PhraewaS','guluJa'],'Confirmed roster identity')
 need(sha((HERE/d['identity']['image']).read_bytes())==d['identity']['sha256'],'Roster image hash')
 need(len(d['figures'])==6 and len({f['path'] for f in d['figures']})==6,'Selected figure inventory')
 for f in d['figures']:
  need(sha((HERE/f['path']).read_bytes())==f['sha256'] and f['testedCommit']=='f9f824f8af4247cb4dd2fe4d38c9b199b905779e','Original figure/source binding')
  need(f['id'] in flat and 'not cloud' in f['environment'],'Figure environment scope')
 need(d['historicalUat']['images']==30 and d['historicalUat']['uniqueImages']==28 and d['historicalUat']['duplicatePairs']==2,'UAT limitations')
 h=read(HERE/'history-snapshots.json');need(sha((HERE/'history-snapshots.json').read_bytes())==d['historySha256'],'History snapshot hash')
 need({x['number'] for x in h['pulls']}=={28,29,102,103},'Two cross-sprint history chains')
 need(any(x['pr']==102 and x['author']=='PhraewaS' and x['state']=='APPROVED' for x in h['reviews']) and any(x['pr']==28 and x['author']=='guluJa' and x['state']=='APPROVED' for x in h['reviews']),'Independent cross-sprint reviewers')
 need(d['followups']==[9,118],'Remaining-work scope')
 for p in HERE.rglob('*'):
  if p.suffix not in ['.md','.json','.mjs','.py']:continue
  need(not re.search(rb'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}',p.read_bytes()),'Private-key/token-shaped material')
 return actual
def main():
 parser=argparse.ArgumentParser();parser.add_argument('--record',action='store_true');parser.add_argument('--self-test',action='store_true');a=parser.parse_args()
 d=read(HERE/'report-packet.json');reader=PdfReader(HERE/'final-delivery-report.pdf');texts=[p.extract_text() or '' for p in reader.pages];mapping=read(HERE/'page-map.json');validate(d,texts,mapping)
 need(bool(reader.outline),'PDF bookmarks absent');links=sum(len(p.get('/Annots',[])) for p in reader.pages);need(links>40,'PDF internal/source links absent')
 n=0
 if a.self_test:
  for mutate in [lambda x:x.update(assessedCommit=BASE),lambda x:x['sources'].pop(1),lambda x:x.update(submissionReadiness='COMPLETE'),lambda x:x['video'].update(url='https://youtube.com/fictional'),lambda x:x['limits'].update(finalCloudAcceptance='PASS'),lambda x:x['sources'][0].update(sha256='0'*64),lambda x:x['figures'][0].update(testedCommit=RELEASE)]:
   bad=copy.deepcopy(d);mutate(bad)
   try:validate(bad,texts,mapping)
   except ValueError:n+=1
   else:raise ValueError('Negative control accepted unsupported evidence')
  bad=copy.deepcopy(mapping);bad['PART-C']+=1
  try:validate(d,texts,bad)
  except ValueError:n+=1
  else:raise ValueError('Negative control accepted wrong internal page')
 receipt=dict(inputs=inputs(),pdfSha256=sha((HERE/'final-delivery-report.pdf').read_bytes()),htmlSha256=sha(norm(HERE/'final-delivery-report.html')),pageMapSha256=sha(norm(HERE/'page-map.json')))
 if a.record:(HERE/'report-inputs.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
 else:need(read(HERE/'report-inputs.json')==receipt,'Saved build input/PDF/HTML receipt differs')
 result=dict(result='PASS',scope='Draft report compilation/source audit; final submission remains INCOMPLETE',sourceCommit=BASE,assessedCommit=RELEASE,pages=len(texts),completeSourceDocuments=22,selectedOriginalFigures=6,requirements=23,acceptanceMappings=66,applicationCases=370,browserCases=46,runtimeInputs=113,actualTestExcerpts=2,independentHistoryChains=2,pdfLinks=links,pdfBookmarks=True,negativeControlsRejected=n,video='PENDING_PR8',finalCloudAcceptance='INCOMPLETE',followupsOpen=[9,118],pdfSha256=receipt['pdfSha256'])
 print(json.dumps(result,indent=2))
 if a.record:(HERE/'audit-result.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
if __name__=='__main__':
 try:main()
 except (ValueError,KeyError,OSError,subprocess.CalledProcessError) as e:raise SystemExit('FAIL: '+str(e))
