"""Publish one fresh content packet; no Cloud/SQL/approval generation."""
import base64,concurrent.futures,hashlib,subprocess,sys,zipfile
from operations import *
GH='C:/Program Files/GitHub CLI/gh.exe';REPO='repos/PhraewaS/event-system';BRANCH='codex/candidate107-release-evidence';PREFIX='docs/sprints/evidence/activation-live-20261203/'
def api(path,data=None,method='POST'):
    args=[GH,'api',REPO+'/'+path];raw=None
    if data is not None:args+=['--method',method,'--input','-'];raw=json.dumps(data,ensure_ascii=False)
    r=subprocess.run(args,input=raw,capture_output=True,text=True,encoding='utf-8',timeout=80)
    require(r.returncode==0,'GitHub request failed');return json.loads(r.stdout)
def publish():
    auth,start,end=window();require(not (OUT/'window-restored.json').exists(),'Window already restored')
    receipt=OUT/'review-publication.json'
    if receipt.exists():return load('review-publication.json')
    proof=load('currentProof.json');h=load('actual-hash-index.json')
    require(canonical_hash(proof)==h['currentProofHash'],'Current content/hash mismatch')
    require((NOW()-datetime.datetime.fromisoformat(proof['verifiedAt'])).total_seconds()<180,'Publication too late for planned review budget')
    P=OUT/'review-packet';P.mkdir(exist_ok=True)
    names=['currentProof.json','currentProof.canonical.json','actual-hash-index.json','inventoryEvidence.json','continuityEvidence.json','historicalEvidence.ACCEPTED.json','historical-fence.ACCEPTED.json','historical-workflow.json','accepted-historicalHashes.json','HISTORY-ACCEPTANCE-RECEIPT.json','expected-target.json','full-config.json','full-config.canonical.json','config-export-verification.json','current-sql-profile.json','current-registration-persistence.json','current-sql-invariants.json','current-backup.json','image-digest.json','user-authorization.json','reviewer-readiness.json','maintenance-policy.json','ingress-enter.json','terminal-service-observation.json','terminal-maintenance-observation.json','current-audit-delta.json','DELTA-ASSESSMENT.json','writer-channels-live.json','current-extra-metadata.json']
    for n in names:(P/n).write_bytes((OUT/n).read_bytes())
    for n in ('release_proof_v2.py','verify_credential_fence.py'):
        (P/'accepted-source').mkdir(exist_ok=True);(P/'accepted-source'/n).write_bytes((BASE/'accepted-history-20261203/accepted-source'/n).read_bytes())
    # Reuse the pure verifier; it never calls coordinator or manufactures review.
    verifier=(BASE/'currentproof-review-packet-2145/verify-current-content.py').read_text(encoding='utf-8')
    (P/'verify-current-content.py').write_text(verifier,encoding='utf-8')
    manifest={p.relative_to(P).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in P.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.name not in ('FILE-SHA256.json','OFFLINE-VERIFICATION.json')}
    (P/'FILE-SHA256.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
    r=subprocess.run([sys.executable,'-X','utf8',str(P/'verify-current-content.py')],capture_output=True,text=True,encoding='utf-8');require(r.returncode==0,'Packet offline verification failed')
    (P/'OFFLINE-VERIFICATION.json').write_text(r.stdout,encoding='utf-8')
    archive=OUT/'Gather-Activation-CurrentProof.zip'
    with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
        for p in sorted(P.rglob('*')):
            if p.is_file() and '__pycache__' not in p.parts:z.write(p,p.relative_to(P).as_posix())
    extraction=OUT/'extracted-review-check'
    with zipfile.ZipFile(archive) as z:z.extractall(extraction)
    r=subprocess.run([sys.executable,'-X','utf8',str(extraction/'verify-current-content.py')],capture_output=True,text=True,encoding='utf-8');require(r.returncode==0,'Extracted packet verification failed')
    files={p.relative_to(P).as_posix():p for p in P.rglob('*') if p.is_file() and '__pycache__' not in p.parts};files[archive.name]=archive
    head=api('git/ref/heads/'+BRANCH)['object']['sha'];parent=api('git/commits/'+head)
    def upload(item):
        n,p=item;return n,api('git/blobs',{'encoding':'base64','content':base64.b64encode(p.read_bytes()).decode()})['sha']
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:blobs=dict(pool.map(upload,files.items()))
    tree=api('git/trees',{'base_tree':parent['tree']['sha'],'tree':[{'path':PREFIX+n,'mode':'100644','type':'blob','sha':s} for n,s in blobs.items()]})
    commit=api('git/commits',{'message':'docs: bind fresh current content for authorized activation review [skip ci]','tree':tree['sha'],'parents':[head]})
    api('git/refs/heads/'+BRANCH,{'sha':commit['sha'],'force':False},'PATCH')
    def verify(item):n,s=item;require(base64.b64decode(api('git/blobs/'+s)['content'])==files[n].read_bytes(),'Remote blob readback mismatch')
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:list(pool.map(verify,blobs.items()))
    root='https://github.com/PhraewaS/event-system/blob/'+commit['sha']+'/'+PREFIX
    result={'evidenceCommit':commit['sha'],'rootUrl':root,'zipUrl':root+archive.name+'?raw=true','zipSha256':hashlib.sha256(archive.read_bytes()).hexdigest(),'hashes':h,'newPrCreated':False,'sourceChanged':False}
    save('review-publication.json',result)
    body=f'''## Fresh current content for activation — independent review requested

@PhraewaS รอบนี้ใช้historical fence/workflowที่รับรองแล้ว **ไม่ทำfence/UATหรือauditประวัติเดิมซ้ำ** รบกวนตรวจเฉพาะcurrentProof/configurationและdeltaชุดสดในwindow `{start.isoformat()}` ถึง `{end.isoformat()}` ค่ะ

Actual verifiedAt: `{proof['verifiedAt']}`

- currentProofHash: `{h['currentProofHash']}`
- configReviewHash: `{h['configReviewHash']}`
- historical fence: `{h['historicalHashes']['fence']}`
- historical workflow: `{h['historicalHashes']['workflow']}`

[Full currentProof]({root}currentProof.json) · [Full config]({root}full-config.json) · [ZIP/manifest/pure verifier]({result['zipUrl']})

ZIP SHA256: `{result['zipSha256']}` แตกZIPแล้วรัน `python verify-current-content.py` ตรวจhash/schemaแบบoffline จากนั้นอ่านinventory/continuity, DELTA-ASSESSMENT, raw current observations และขอบเขตbackup/userauthorizationที่แนบ คงข้อจำกัดnamed exceptions/controlled owner SET pathเดิม ไม่อ้างทุกSQL/message/token/foreign project

ขอคำตอบAPPROVEDหรือNEEDS CHANGESหลังตรวจจริง พร้อม4hashesข้างต้น ใช้เวลาGitHubจริง ไม่ลงย้อนหลัง เมื่อผ่านจะเก็บreadbackและขอผู้ใช้อนุมัติexecutionที่ผูกexacthashesในwindowเดียวกัน **ยังไม่activation/PATCHจากคำรีวิวเพียงอย่างเดียว** ไม่สร้างPRหรือแก้main/stagingค่ะ
'''
    p=OUT/'ISSUE8-CURRENT-REVIEW.md';p.write_text(body,encoding='utf-8')
    r=subprocess.run([GH,'issue','comment','8','--repo','PhraewaS/event-system','--body-file',str(p)],capture_output=True,text=True,encoding='utf-8',timeout=80);require(r.returncode==0,'Comment failed; publication receipt already saved')
    result['issueCommentUrl']=r.stdout.strip();save('review-publication.json',result);return result
if __name__=='__main__':print(json.dumps(publish()))
