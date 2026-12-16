from pathlib import Path
from pypdf import PdfReader,PdfWriter
from pypdf.generic import NameObject,ArrayObject,ContentStream
from pypdf.annotations import Link
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
import io,json,hashlib,re,pdfplumber
import pypdfium2 as pdfium
from PIL import Image,ImageDraw

import sys
O=Path(sys.argv[1]).resolve()
cfg=json.loads((O/'build-config.json').read_text(encoding='utf-8'));nums=cfg['allRenderedPages']
r=PdfReader(cfg['sourcePdf']);assert len(r.pages)==212
sw=PdfWriter()
for i,n in enumerate(nums):
 one=PdfReader(O/f'single-{i+1:02}.pdf');assert len(one.pages)==1,(n,len(one.pages));sw.append(one)
with (O/'replacement-pages.pdf').open('wb') as f:sw.write(f)
rep=PdfReader(O/'replacement-pages.pdf');w=PdfWriter();w.append(r,import_outline=True)
for i,n in enumerate(nums):
 if n<=212:
  page=w.pages[n-1];page[NameObject('/Contents')]=ArrayObject()
  if '/Annots' in page:del page['/Annots']
  page.merge_page(rep.pages[i])
 else:
  assert n==213;w.add_page(rep.pages[i])
assert len(w.pages)==213
removed=0
for i,page in enumerate(w.pages):
 cs=ContentStream(page.get_contents(),w);ops=[]
 for args,op in cs.operations:
  if op==b'Tj' and args and isinstance(args[0],str) and (re.fullmatch(r'\d{1,3} / (?:70|202|203|206|208|210|211|212|213)',args[0]) or args[0].startswith(('R8 FINAL CHECKED |','R8 FINAL STATUS UPDATED |','R8 NORMAL PROCESS REVIEW |'))):
   removed+=1;continue
  ops.append((args,op))
 cs.operations=ops;page[NameObject('/Contents')]=cs
 b=io.BytesIO();width=float(page.mediabox.width);height=float(page.mediabox.height);c=canvas.Canvas(b,pagesize=(width,height))
 c.setFillColorRGB(1,1,1);c.rect(0,0,width,34,fill=1,stroke=0)
 c.setFillColor(HexColor('#577780'));c.setFont('Helvetica',7);c.drawRightString(width-45,22,f'{i+1} / 213')
 if i in (0,1):c.drawString(45,22,'R8 STAGING MERGED / PROMOTION REVIEW | PRODUCT F52BE2D | VIDEO H | 16 DEC 2026')
 if i+1 in nums and i>1:
  c.setFillColorRGB(1,1,1);c.rect(0,height-40,width,40,fill=1,stroke=0)
  c.setFillColor(HexColor('#e7f0f0'));c.rect(35,height-35,width-70,18,fill=1,stroke=0)
  c.setFillColor(HexColor('#27535a'));c.setFont('Helvetica',6.4)
  c.drawString(40,height-28,'R8 STAGING MERGED | CURRENT PROMOTION: p. 213 | HISTORICAL PREPARATION: pp. 211-212 | GAPS: p. 195')
 c.save();page.merge_page(PdfReader(b).pages[0]);page.compress_content_streams(level=6)

with pdfplumber.open(O/'replacement-pages.pdf') as pp:
 nav=pp.pages[nums.index(2)];seen=set()
 for word in nav.extract_words():
  target=None
  for n in [213,212,211,210,209,208,207,203,193,187,195,14,17,18,12]:
   if word['text']==str(n) or word['text'].startswith(str(n)+'/') or word['text'].startswith(str(n)+'–'):target=n;break
  row=round(word['top'])
  if target and row not in seen:
   seen.add(row);w.add_annotation(1,Link(rect=(43,nav.height-word['bottom']-2,551,nav.height-word['top']+2),target_page_index=target-1))
w.add_outline_item('Actual PR128 staging integration and main promotion gates',212)
w.add_outline_item('Historical normal review preparation before staging merge',211)
w.add_outline_item('Historical administrative closure dated15December',210)
w.add_outline_item('R8 final evidence gaps / remaining acceptance limits',194)
w.add_metadata({'/Title':'Gather Final Project Delivery - Omega-3 - R8 STAGING MERGED PROMOTION REVIEW','/Author':'Omega-3','/Subject':'Product F preserved; PR128 approved/merged by guluJa to staging4bd6b63; actual staging CI49803403035 successful; main documentation promotion not merged; AI-assisted evidence not relabelled human acceptance; original H clip retained.','/Keywords':'R8 promotion review,213 pages,f52be2d,PR128 merged,4bd6b63,49803403035,main draft,video H'})
dest=O/cfg['outputPdf']
with dest.open('wb') as f:w.write(f)
out=PdfReader(dest,strict=True);texts=[p.extract_text() or '' for p in out.pages];norm=[''.join(t.split()) for t in texts]
assert len(texts)==213
assert cfg['candidate'] in norm[0] and cfg['imageDigest'] in norm[0]
assert all(x in norm[212] for x in ['PR128MERGED','6371672455','cf1e7d0e2a373346c7e31bc1e86d10dc33852ac8','4bd6b63700c394b92e2056e20557d9bc16d28797','49803403035','20:05:11','294inputs','370','46'])
assert all(x in norm[16] for x in ['MERGEDBYguluJa','ACTUALSTAGINGCIPASS','DRAFTREVIEW','humanAttestation=false'])
assert 'Historical' in norm[210] and 'Historical' in norm[211] and '213' in norm[1]
assert all(x in norm[202] for x in [cfg['candidate'],'49345398367','395','50','130'])
assert all(x in norm[208] for x in [cfg['imageDigest'],cfg['revision'],'a6b61958-40ec-4f1a-bd72-6b531d58378a'])
assert all(x in '\n'.join(texts[192:194]) for x in [f'FR-{i:02}' for i in range(1,8)]+[f'BR-{i:02}' for i in range(1,12)]+[f'NFR-{i:02}' for i in range(1,6)])

def remove_footer(t):
 t=re.sub(r'\b\d{1,3}\s*/\s*(?:70|202|203|206|208|210|211|212|213)\b','',t)
 return ''.join(t.split())
unchanged=[]
for n in range(1,213):
 if n in cfg['replacementPages']:continue
 before=remove_footer(r.pages[n-1].extract_text() or '');after=remove_footer(texts[n-1])
 assert before in after,('unchanged source text',n)
 unchanged.append(n)
assert all('HISTORICAL SPEC SNAPSHOT' in texts[n-1] for n in range(103,187))
assert all('HISTORICAL INDEPENDENT UAT' in texts[n-1] for n in range(197,203))

refs={p.indirect_reference.idnum for p in out.pages};bad=[];links={'internalDirect':0,'internalNamed':0,'external':0}
for n,page in enumerate(out.pages):
 for ref in page.get('/Annots',[]):
  a=ref.get_object();assert a is not None,(n+1,'null annotation');act=a.get('/A',{});d=a.get('/Dest') or act.get('/D')
  if act.get('/S')=='/URI':links['external']+=1
  if isinstance(d,list) and d:
   links['internalDirect']+=1
   if hasattr(d[0],'idnum') and d[0].idnum not in refs:bad.append(n+1)
  elif isinstance(d,str):
   links['internalNamed']+=1
   if d not in out.named_destinations:bad.append((n+1,d))
assert not bad,bad
stale=[]
for n,t in enumerate(norm,1):
 if n in list(range(103,187))+list(range(197,203))+[211,212]:continue
 for pattern in [r'PR128(?:ยัง|remains)(?:OPEN|Draft)',r'R8self-contained210pages',r'ไม่เปลี่ยนbranchprotection/IAM/seed/schemaหรือIssueclosure',r'RELEASECHECKLIST:COMPLETE']:
  if re.search(pattern,t,re.I):stale.append({'page':n,'pattern':pattern})
assert not stale,stale
assert all(re.search(rf'\b{n}\s*/\s*213\b',texts[n-1]) for n in range(1,214))

R=O/'qa-renders';R.mkdir(exist_ok=True);doc=pdfium.PdfDocument(dest);inspect=sorted(set(nums+[11,18,103,197,203,209,210]))
for n in inspect:doc[n-1].render(scale=1.5).to_pil().convert('RGB').save(R/f'page-{n:03}.png')
for off in range(0,len(inspect),6):
 batch=inspect[off:off+6];sheet=Image.new('RGB',(1500,1500),'#dae3e4');draw=ImageDraw.Draw(sheet)
 for k,n in enumerate(batch):
  im=Image.open(R/f'page-{n:03}.png');im.thumbnail((480,710));x=k%3*500;y=k//3*750;sheet.paste(im,(x,y+24));draw.text((x+8,y+5),'PAGE '+str(n),fill='#133e46')
 sheet.save(R/f'contact-{off//6+1:02}.jpg',quality=92)
qa={'pages':213,'bytes':dest.stat().st_size,'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'edition':'R8_STAGING_MERGED_PROMOTION_REVIEW','replacedPages':cfg['replacementPages'],'currentWorkflowPage':213,'historicalClosurePage':211,'unmodifiedSourceTextPreserved':len(unchanged),'historicalSpecPagesLabeled':84,'historicalUatPagesLabeled':6,'requirementsPresent':23,'removedOldFooters':removed,'allPageNumbersUpdated':True,'badLinkTargets':bad,'links':links,'staleCurrentStateMatches':stale,'main':cfg['candidate'],'revision':cfg['revision'],'imageDigest':cfg['imageDigest'],'videoSource':cfg['videoSource'],'pr129':'MERGED','pr128':'APPROVED_SCOPED_DOCS_AND_MERGED_TO_STAGING','issue118':'OPEN','issue127':'OPEN','openIssues':2,'mainDocsPromotion':'DRAFT_PREPARED_NOT_MERGED','unmetCriteriaClaimedComplete':False,'wholeReportHumanSignoff':False,'newHumanUiSignoff':False,'submissionPerformed':False,'visualInspectionPages':inspect,'visualReview':'PENDING','scoreEstimateBeforeLatePenalty':92}
(O/'final-qa.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(O/'all-pages-text.txt').write_text('\n\n'.join(f'PAGE {n+1}\n{t}' for n,t in enumerate(texts)),encoding='utf-8')
print(json.dumps(qa,ensure_ascii=False,indent=2))
