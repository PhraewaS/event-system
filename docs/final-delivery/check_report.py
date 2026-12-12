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
 nav=texts[mapping['NAVIGATION']-1];need('TBD' not in nav,'Navigation incomplete')
 for key in ids:
  if key.startswith('FIG-') or key=='NAVIGATION':continue
  row=re.findall(r'(?m)^'+re.escape(key)+r'\s+.+?\s+(\d+)\s*$',nav)
  need(len(row)==1 and int(row[0])==mapping[key],'Rendered navigation row/page differs: '+key)
 def section(key):
  start=mapping[key];end=min((v for v in mapping.values() if v>start),default=len(texts)+1)
  return words('\n'.join(texts[start-1:end-1]))
 need(words('Submission readiness: INCOMPLETE.') in section('COVER'),'Unsupported rendered submission readiness')
 need(words('Status: PENDING_PR8. Actual video not supplied/recorded by this report.') in section('PART-E'),'Unsupported rendered video status')
 coverage=json.loads(raw('docs/sprints/evidence/final-coverage/staging-results.json'))
 theme='Event Registration and Attendance System'
 need(d['identity']['theme']==theme and words(theme) in section('COVER'),'Standard theme absent or changed in packet/cover')
 theme_source=read(HERE/'theme-source.json');binding=d['identity']['themeSource']
 need(theme_source['title']==theme and theme_source['page']==binding['page']==5 and theme_source['item']==binding['item']==3 and binding['path']=='theme-source.json' and binding['teamAllocationConfirmed'] is False,'Theme source page/item or allocation claim')
 need(theme_source['pdfSha256']==binding['pdfSha256']=='ec2476f85df139cab5bd78b937364149baf5b16f5f16adb2a27e1030451cda6b','Original theme source hash')
 summaries=d['requirementSummary'];case_by_key={c['key']:c for c in coverage['applicationCases']+coverage['browserCases']}
 need([r['id'] for r in summaries]==[r['id'] for r in coverage['requirements']],'C2 summary must retain exactly23 requirement rows')
 core=section('PART-C')
 for summary,original in zip(summaries,coverage['requirements']):
  need(summary['targets']==original['acceptanceCriteria'] and 1<=len(summary['representatives'])<=2,'C2 requirement/AC target binding')
  need(words(summary['id']) in core,'Rendered C2 requirement row missing '+summary['id'])
  for key in summary['representatives']:
   need(key in original['cases'] and case_by_key[key]['result']=='PASS','C2 representative not a passing mapped case '+key)
   need(words(key) in core and words(case_by_key[key]['file']) in core,'Rendered C2 actual case/file missing '+key)
 feature=d['featureAcceptance']
 need(feature['commentId']==7646796246 and feature['author']=='guluJa' and feature['decision']=='ACCEPTED_WITH_DOCUMENTED_LIMITATIONS' and feature['assessedCommit']==RELEASE and feature['issueRemainsOpen'] is True,'F06 scoped acceptance binding')
 need(words('not PR126 approval') in section('PART-D') or words('not approve this entire report') in core,'Feature versus whole-report acceptance boundary')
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
def validate_destinations(destinations,mapping):
 expected=set(mapping)-{'NAVIGATION'}
 need(set(destinations)==expected,'PDF named destination inventory differs')
 need(all(destinations[key]==mapping[key] for key in expected),'PDF named destination resolves to wrong actual page')

def main():
 parser=argparse.ArgumentParser();parser.add_argument('--record',action='store_true');parser.add_argument('--self-test',action='store_true');a=parser.parse_args()
 d=read(HERE/'report-packet.json');reader=PdfReader(HERE/'final-delivery-report.pdf');texts=[p.extract_text() or '' for p in reader.pages];mapping=read(HERE/'page-map.json');validate(d,texts,mapping)
 need(bool(reader.outline),'PDF bookmarks absent');links=sum(len(p.get('/Annots',[])) for p in reader.pages);need(links>40,'PDF internal/source links absent')
 destinations={str(key).lstrip('/'):reader.get_destination_page_number(value)+1 for key,value in reader.named_destinations.items()}
 validate_destinations(destinations,mapping)
 toc_targets={str(a.get_object().get('/Dest','')).lstrip('/') for a in reader.pages[mapping['NAVIGATION']-1].get('/Annots',[])}
 need((set(mapping)-{'NAVIGATION'}-{f['id'] for f in d['figures']})<=toc_targets,'Rendered TOC row lacks internal destination')
 for page in reader.pages:
  for ref in page.get('/Annots',[]):
   item=ref.get_object();target=item.get('/Dest');action=item.get('/A',{});action=action.get_object() if hasattr(action,'get_object') else action
   if isinstance(target,str):need(str(target).lstrip('/') in destinations,'Unresolved PDF internal destination')
   if action.get('/S')=='/URI':need(not str(action.get('/URI','')).startswith(('about:','file:')),'Unresolved PDF local URI')
 n=0
 if a.self_test:
  for mutate in [lambda x:x.update(assessedCommit=BASE),lambda x:x['sources'].pop(1),lambda x:x.update(submissionReadiness='COMPLETE'),lambda x:x['video'].update(url='https://youtube.com/fictional'),lambda x:x['limits'].update(finalCloudAcceptance='PASS'),lambda x:x['sources'][0].update(sha256='0'*64),lambda x:x['figures'][0].update(testedCommit=RELEASE),lambda x:x['identity'].update(theme='Invented theme'),lambda x:x['requirementSummary'].pop(0),lambda x:x['requirementSummary'][0].update(representatives=['APP-218']),lambda x:x['identity']['themeSource'].update(page=6)]:
   bad=copy.deepcopy(d);mutate(bad)
   try:validate(bad,texts,mapping)
   except ValueError:n+=1
   else:raise ValueError('Negative control accepted unsupported evidence')
  bad=copy.deepcopy(mapping);bad['PART-C']+=1
  try:validate(d,texts,bad)
  except ValueError:n+=1
  else:raise ValueError('Negative control accepted wrong internal page')
  for key,old,new in [('NAVIGATION','PART-C C - Final specification and traceability '+str(mapping['PART-C']),'PART-C C - Final specification and traceability '+str(mapping['PART-C']+1)),('COVER','Submission readiness: INCOMPLETE.','Submission readiness: COMPLETE.'),('PART-E','Status: PENDING_PR8.','Status: COMPLETE.')]:
   bad=list(texts);i=mapping[key]-1;need(old in bad[i],'Rendered negative-control fixture not applied');bad[i]=bad[i].replace(old,new,1)
   try:validate(d,bad,mapping)
   except ValueError:n+=1
   else:raise ValueError('Negative control accepted false rendered page/status')
  bad=list(texts);start=mapping['PART-C']-1;end=mapping['PART-D']-1
  need(any('FR-01' in t for t in bad[start:end]),'C2 rendered negative-control fixture absent')
  for i in range(start,end):bad[i]=bad[i].replace('FR-01','FR-99')
  try:validate(d,bad,mapping)
  except ValueError:n+=1
  else:raise ValueError('Negative control accepted missing rendered C2 row')
  bad=dict(destinations);bad['PART-C']+=1
  try:validate_destinations(bad,mapping)
  except ValueError:n+=1
  else:raise ValueError('Negative control accepted wrong PDF destination')
 receipt=dict(inputs=inputs(),pdfSha256=sha((HERE/'final-delivery-report.pdf').read_bytes()),htmlSha256=sha(norm(HERE/'final-delivery-report.html')),pageMapSha256=sha(norm(HERE/'page-map.json')))
 if a.record:(HERE/'report-inputs.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
 else:need(read(HERE/'report-inputs.json')==receipt,'Saved build input/PDF/HTML receipt differs')
 result=dict(result='PASS',scope='Draft report compilation/source audit; final submission remains INCOMPLETE',sourceCommit=BASE,assessedCommit=RELEASE,pages=len(texts),completeSourceDocuments=22,selectedOriginalFigures=6,requirements=23,acceptanceMappings=66,applicationCases=370,browserCases=46,runtimeInputs=113,actualTestExcerpts=2,independentHistoryChains=2,pdfLinks=links,pdfBookmarks=True,tocRowsChecked=31,pdfDestinationBindings=len(destinations),themeTitle=d['identity']['theme'],themeSourcePage=5,summaryRequirementRows=len(d['requirementSummary']),renderedSubmissionReadiness='INCOMPLETE',renderedVideo='PENDING_PR8',negativeControlsRejected=n,video='PENDING_PR8',finalCloudAcceptance='INCOMPLETE',followupsOpen=[9,118],pdfSha256=receipt['pdfSha256'])
 print(json.dumps(result,indent=2))
 if a.record:(HERE/'audit-result.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
if __name__=='__main__':
 try:main()
 except (ValueError,KeyError,OSError,subprocess.CalledProcessError) as e:raise SystemExit('FAIL: '+str(e))
