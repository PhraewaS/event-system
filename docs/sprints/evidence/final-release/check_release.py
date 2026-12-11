"""Read-only release packet audit. No network/DB/product execution; --self-test mutates copies in memory."""
from pathlib import Path
import copy, hashlib, json, subprocess, sys
ROOT=Path(__file__).resolve().parents[4]
HERE=Path(__file__).resolve().parent
BASE='a34e2a0a5b50c9ade7e6b8ed86e6eb66a7b3a181'
STAGE='f9f824f8af4247cb4dd2fe4d38c9b199b905779e'
def require(x,msg):
    if not x: raise ValueError(msg)
OBJECTS={}
def git(*args):
    if args[0]=='show':
        if not OBJECTS:
            specs=[]
            for ref in [BASE,STAGE]:
                names=subprocess.check_output(['git','ls-tree','-r','--name-only',ref],cwd=ROOT).decode().splitlines()
                specs.extend(ref+':'+name for name in names)
            data=subprocess.check_output(['git','cat-file','--batch'],input=('\n'.join(specs)+'\n').encode(),cwd=ROOT)
            pos=0
            for spec in specs:
                end=data.index(b'\n',pos); header=data[pos:end].split(); require(header[1]==b'blob','Non-blob Git object')
                size=int(header[2]); start=end+1; OBJECTS[spec]=data[start:start+size]; pos=start+size+1
        return OBJECTS[args[1]]
    return subprocess.check_output(['git',*args],cwd=ROOT)

def sha(b): return hashlib.sha256(b).hexdigest()
def validate(d):
    require(d['issue']==119 and d['baseMain']==BASE and d['acceptedStaging']==d['uatTestedCommit']==STAGE,'Source binding')
    require(d['targetBranch']=='sprint3-staging' and d['futureReleaseTarget']=='main' and d['promotionOrder']==['sprint3-staging','main through a separate reviewed promotion after staging acceptance'] and d['branch']=='codex/final-assessed-app-release','Branch/target')
    expected=json.loads((ROOT/'docs/sprints/evidence/final-candidate/candidate-results.json').read_text(encoding='utf-8-sig'))['productInputSha256']
    require(d['productInputSha256']==expected and len(expected)==113,'Runtime manifest identity')
    for p,h in expected.items():
        require(sha(git('show',BASE+':'+p))==sha(git('show',STAGE+':'+p))==h,'Frozen runtime source: '+p)
        require(sha((ROOT/p).read_bytes().replace(b'\r\n',b'\n'))==h,'Working runtime drift: '+p)
    files=git('diff','--name-only',BASE,STAGE).decode().splitlines()
    require(d['promotionFiles']==files and len(files)==42,'Promotion inventory')
    require(d['promotionCommitCount']==int(git('rev-list','--count',BASE+'..'+STAGE))==14,'Promotion commits')
    require(git('merge-base',BASE,STAGE).decode().strip()==BASE,'Main ancestry')
    for p,h in d['historicalFileSha256'].items():
        require(sha(git('show',STAGE+':'+p))==sha((ROOT/p).read_bytes() if p.endswith('.png') else (ROOT/p).read_bytes().replace(b'\r\n',b'\n'))==h,'Historical evidence changed: '+p)
    require(set(d['historicalFileSha256'])==set(files)-{'README.md'},'Historical inventory')
    changed=set(git('diff','--name-only',STAGE,'HEAD').decode().splitlines())|set(git('diff','--name-only','HEAD').decode().splitlines())
    require(changed==set(d['prScopeFiles']) and len(changed)==5 and all(p=='README.md' or p.startswith('docs/') for p in changed),'Staging-target preparation scope')
    r=d['release']; require(r['status']=='PROPOSED_PENDING_REVIEW_AND_TEAMMATE_MERGE' and r['proposedTag']=='v1.0.0','Proposed release state')
    require(not r['tagCreated'] and not r['deploymentPerformed'] and all(r[k] is None for k in ['actualMainMergeCommit','finalAssessedCommit','imageDigest','cloudRevision']),'Premature actual release/deploy assertion')
    require(r['finalAcceptance']=='INCOMPLETE_FINAL_RELEASE_EVIDENCE','Final acceptance overclaim')
    q=d['qa']; require(q['acceptance']=='ACCEPTED_WITH_DOCUMENTED_LIMITATIONS' and q['candidateIssue']['state']=='closed','QA disposition')
    require((q['imageFiles'],q['uniqueContents'],q['duplicatePairs'])==(30,28,2) and len(q['limitations'])==5,'UAT limits')
    require('R5.2 NOT_MANUALLY_TESTED' in q['limitations'][1] and 'R6' in q['limitations'][2],'Manual scope')
    require(q['limitations']==['R2 duplicate images do not independently establish separate re-login/reactivation steps or id/createdAt invariance.', 'R5.2 NOT_MANUALLY_TESTED; automated support only.', 'R6 inspected changed layouts/basic focus only; not exhaustive accessibility/screen-reader acceptance.', 'HTTP/API/DB/concurrency/access/repeat-check-in assertions not visible in images remain attributed to independent report; no raw trace/source receipt in ZIP.', 'Local Node plus Docker PostgreSQL only; full product Compose and final cloud/persistence/release acceptance excluded.'],'Accepted limitation text drift')
    require(q['zipSha256']=='f842c92091fa48de71df58ee35dd42cbffebc56f97ac2a31a17db3c8a22d7b0e','Original ZIP identity')
    require(q['candidateIssue']['number']==116 and q['candidateIssue']['state_reason']=='completed' and q['candidateIssue']['html_url']=='https://github.com/PhraewaS/event-system/issues/116','Candidate Issue binding')
    require(q['stageArtifact']==15853558938,'Staging artifact identity')
    for s,who,ident in zip(q['snapshots'],['meebotsompurin-stack','guluJa'],[7559373977,7616579181]):
        require(s['author']==who and s['id']==ident and sha(s['body'].encode())==s['bodySha256'],'Original acceptance snapshot binding')
        require(s['url']==f'https://github.com/PhraewaS/event-system/issues/116#issuecomment-{ident}','Acceptance source URL binding')
        require(STAGE in s['body'] and 'Accepted with documented limitations' in s['body'],'Tested source/decision')
    require(len(q['snapshots'])==2,'Acceptance sources')
    c=q['stageCi']; require(c['id']==47361135581 and c['head_sha']==STAGE and c['conclusion']=='success' and c['event']=='push','Staging CI binding')
    require(q['counts']==dict(python=130,application=370,applicationFiles=26,browser=46),'Inherited case counts')
    g=d['gates']; require(g['requiredApprovals']==1 and all(g[k] for k in ['dismissStaleReviews','strictChecks','conversationResolution','enforceAdmins']) and 'build-and-test' in g['checks'],'Review/check gates')
    require(g['targetBranch']=='sprint3-staging' and g['deployWorkflow']['id']==425195927 and g['deployWorkflow']['path']=='.github/workflows/deploy.yml','Target/deploy workflow identity')
    require(not g['allowForcePush'] and not g['allowDelete'] and g['deployWorkflow']['state']=='disabled_manually','Protection/deploy state')
    require(d['followupIssue']==118 and d['featureIssueMustStayOpen']==9,'Open follow-ups')
    subprocess.run(['git','diff','--check'],cwd=ROOT,check=True)
def main():
    d=json.loads((HERE/'release-packet.json').read_text(encoding='utf-8')); validate(d)
    n=0
    if '--self-test' in sys.argv:
        for change in [lambda x:x.update(uatTestedCommit=BASE),lambda x:x['productInputSha256'].update({'server/index.ts':'0'*64}),lambda x:x['release'].update(tagCreated=True),lambda x:x['gates']['deployWorkflow'].update(state='active'),lambda x:x.update(targetBranch='main'),lambda x:x['gates']['deployWorkflow'].update(id=0,path='.github/workflows/other.yml'),lambda x:x['qa']['limitations'].__setitem__(0,'R2 all steps proven'),lambda x:x['qa']['snapshots'][1].update(url='https://github.com/PhraewaS/event-system/issues/9#issuecomment-7616579181')]:
            b=copy.deepcopy(d); change(b)
            try: validate(b)
            except ValueError: n+=1
            else: raise ValueError('Negative control accepted')
    print(json.dumps(dict(result='PASS',mode='read-only packet/source consistency; GitHub snapshots attributed, live CI separate',runtimeInputs=113,unchangedInheritedEvidence=41,historicalMainToStagingFiles=42,historicalMainToStagingCommits=14,prTarget='sprint3-staging',prPreparationFiles=5,uat='ACCEPTED_WITH_DOCUMENTED_LIMITATIONS',negativeControlsRejected=n,release='PROPOSED_PENDING_REVIEW_AND_TEAMMATE_MERGE',finalAcceptance='INCOMPLETE_FINAL_RELEASE_EVIDENCE'),indent=2))
if __name__=='__main__':
    try: main()
    except (ValueError,KeyError,OSError,subprocess.CalledProcessError) as e: raise SystemExit('FAIL: '+str(e))
