"""Offline archive/source receipt integrity; no product/network/DB execution."""
from pathlib import Path
import json,hashlib,zipfile
HERE=Path(__file__).resolve().parent
manifest=json.loads((HERE/'review-manifest.json').read_text(encoding='utf-8'))
archive=HERE/manifest['peerZip']['path']
assert hashlib.sha256(archive.read_bytes()).hexdigest()==manifest['peerZip']['sha256']
with zipfile.ZipFile(archive) as z:
 assert z.testzip() is None
 hashes=json.loads(z.read('Gather-PR128-Peer-Review/package-file-hashes.json'))
 for name,digest in hashes.items():
  assert hashlib.sha256(z.read('Gather-PR128-Peer-Review/'+name)).hexdigest()==digest,name
 assert hashes['report/R8-content-baseline-20261215.pdf']==manifest['reportBaseline']['sha256']
 assert hashes['report/CURRENT-ADDENDUM-TH.md']==manifest['currentAddendumSha256']
 qa=json.loads(z.read('Gather-PR128-Peer-Review/QA-AUTOMATED-ONLY.json'))
 assert qa['humanUiAcceptance'] is False and qa['manualResultRows']=={'UI-01':'NOT_RUN','UI-02':'NOT_RUN'}
 assert qa['wholeReportHumanSignoff'] is False
print(json.dumps({'archiveHash':'PASS','memberHashesVerified':len(hashes),'zipCrc':'PASS','scope':'integrity of prepared packet only; not human acceptance'}))
