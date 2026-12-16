"""Rebuild promotion PDF from actual staging's immutable reviewed PDF."""
from pathlib import Path
import argparse,subprocess,json,hashlib,shutil,sys
from pypdf import PdfReader,PdfWriter
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[3]
p=argparse.ArgumentParser();p.add_argument('--output',required=True);p.add_argument('--rendered-dir');args=p.parse_args();out=Path(args.output).resolve();out.mkdir(parents=True,exist_ok=True)
recipe=json.loads((HERE/'recipe.json').read_text(encoding='utf-8'))
baseline=subprocess.check_output(['git','show',recipe['baselineCommit']+':'+recipe['baselinePdfPath']],cwd=ROOT)
assert hashlib.sha256(baseline).hexdigest()==recipe['baselinePdfSha256'];(out/'baseline.pdf').write_bytes(baseline)
cfg=json.loads((HERE/'build-config.json').read_text(encoding='utf-8'));cfg['sourcePdf']=str(out/'baseline.pdf');(out/'build-config.json').write_text(json.dumps(cfg,indent=2)+'\n',encoding='utf-8')
if args.rendered_dir:
 for i in range(len(cfg['allRenderedPages'])):shutil.copy2(Path(args.rendered_dir)/f'single-{i+1:02}.pdf',out/f'single-{i+1:02}.pdf')
else:
 changed=PdfReader(HERE/'changed-pages.pdf');assert len(changed.pages)==len(cfg['allRenderedPages'])
 for i,page in enumerate(changed.pages):
  w=PdfWriter();w.add_page(page)
  with (out/f'single-{i+1:02}.pdf').open('wb') as f:w.write(f)
subprocess.run([sys.executable,str(HERE/'merge_report.py'),str(out)],check=True)
