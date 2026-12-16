"""Read actual PDF-ID locators; --record updates map, default verifies stability."""
from pathlib import Path
from pypdf import PdfReader
import argparse,json,re
HERE=Path(__file__).resolve().parent
def main():
 p=argparse.ArgumentParser();p.add_argument('--record',action='store_true');a=p.parse_args()
 reader=PdfReader(HERE/'final-delivery-report.pdf');actual={}
 for i,page in enumerate(reader.pages,1):
  for key in re.findall(r'PDF-ID:\s*([A-Z0-9-]+)',page.extract_text() or ''):
   if key in actual:raise ValueError('Duplicate section locator '+key)
   actual[key]=i
 target=HERE/'page-map.json'
 if a.record:target.write_text(json.dumps(actual,indent=2)+'\n',encoding='utf-8')
 elif json.loads(target.read_text(encoding='utf-8'))!=actual:raise ValueError('Page map changed; record and render again before delivery')
 print(json.dumps({'result':'PASS','pages':len(reader.pages),'locators':len(actual),'recorded':a.record}))
if __name__=='__main__':main()
