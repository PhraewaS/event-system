import fs from 'node:fs/promises';
import path from 'node:path';
import {createRequire} from 'node:module';
import {pathToFileURL} from 'node:url';
const root=process.env.REPORT_ROOT || process.cwd();
const out=path.join(root,'docs/final-delivery');
const args=process.argv.slice(2);
const modules=args.includes('--tool-modules')?args[args.indexOf('--tool-modules')+1]:process.env.REPORT_NODE_MODULES;
const req=createRequire(import.meta.url);
const resolve=(name)=>req.resolve(name,{paths:modules?[path.dirname(modules)]:[root]});
const {marked}=await import(pathToFileURL(resolve('marked')).href);
const {chromium}=req(resolve('playwright'));
const packet=JSON.parse(await fs.readFile(path.join(out,'report-packet.json'),'utf8'));
const pageMap=args.includes('--page-map')?JSON.parse(await fs.readFile(path.join(out,'page-map.json'),'utf8')):{};
const entries=[['COVER','Team, release and submission boundary'],['PART-A','A - Working product'],['PART-B','B - Process and team'],['PART-C','C - Final specification and traceability'],['PART-D','D - QA, DoD and reproduction'],['PART-E','E - Actual video pending PR8'],...packet.sources.map(x=>[x.id,x.path]),['HISTORY-RECEIPTS','Full selected review/merge receipts'],['QA-SIGNOFF','Independent report and scoped acceptance'],['EXECUTION-RECEIPT','Actual CI stdout and source receipt']];
let body='';
function section(id,title,html,cls='') {return `<section id="${id}" class="report-section ${cls}"><div class="locator">PDF-ID: ${id}</div>${title?`<h1>${escape(title)}</h1>`:''}${html}</section>`;}
function escape(s){return String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');}
async function convert(md,source){
 let html=marked.parse(md,{gfm:true});
 // No executable source HTML is needed in an engineering appendix.
 html=html.replace(/<script\b[\s\S]*?<\/script>/gi,'').replace(/<iframe\b[\s\S]*?<\/iframe>/gi,'');
 const re=/<img\b[^>]*src="([^"]+)"[^>]*>/gi;
 const matches=[...html.matchAll(re)];
 for (const m of matches){
  if (/^https?:|^data:|^\/\//i.test(m[1])) {html=html.replace(m[0],`<p class="source-note">Historical external image reference: ${escape(m[1])}. Selected program evidence is embedded in PartA.</p>`);continue;}
  const f=path.resolve(path.dirname(source),decodeURIComponent(m[1]));
  if(!f.startsWith(path.resolve(root)+path.sep))throw new Error('Foreign image path '+f);
  try{const data=await fs.readFile(f);const mime=f.toLowerCase().endsWith('.jpg')||f.toLowerCase().endsWith('.jpeg')?'image/jpeg':'image/png';html=html.replace(m[0],m[0].replace(m[1],`data:${mime};base64,${data.toString('base64')}`));}
  catch {html=html.replace(m[0],`<p class="source-note">Historical image reference ${escape(m[1])} not in the accepted source snapshot; no image execution/result is inferred.</p>`);}
 }
 html=html.replace(/href="([^"]+)"/g,(full,target)=>{
  if(/^[a-z]+:|^#|^\/\//i.test(target))return full;
  const [name,fragment]=target.split('#');const abs=path.resolve(path.dirname(source),decodeURIComponent(name));const rel=path.relative(root,abs).replaceAll('\\','/');
  const appendix=packet.sources.find(s=>s.path===rel);
  return `href="${appendix?'#'+appendix.id:'https://github.com/PhraewaS/event-system/blob/'+packet.sourceCommit+'/'+rel+(fragment?'#'+fragment:'')}"`;
 });
 return html;
}
body+=section('COVER','',await convert(await fs.readFile(path.join(out,'report.md'),'utf8'),path.join(out,'report.md')),'cover');
body+=section('NAVIGATION','Page navigation / rubric map',`<p>Review draft. INCOMPLETE items remain visible; appendix pages contain the complete engineering sources. Page numbers refer to this PDF, not original Markdown line numbers.</p><div class="toc">${entries.map(([id,title])=>`<div class="toc-row"><a href="#${id}">${escape(id)}</a><a href="#${id}">${escape(title)}</a><span>${pageMap[id]||'TBD'}</span></div>`).join('')}</div>`);
for (const [name,id] of [['part-a.md','PART-A'],['part-b.md','PART-B'],['part-c.md','PART-C'],['part-d.md','PART-D'],['part-e.md','PART-E']]){
 let content=await convert(await fs.readFile(path.join(out,name),'utf8'),path.join(out,name));
 const linked=(ids)=>'<p class="source-note">Internal page references: '+ids.map(k=>'<a href="#'+k+'">'+k+' p.'+(pageMap[k]||'TBD')+'</a>').join('; ')+'.</p>';
 if(id==='PART-A')content+=linked([...packet.figures.map(f=>f.id),'PART-D']);
 if(id==='PART-B')content+=linked(['HISTORY-RECEIPTS','TDD-EVIDENCE']);
 if(id==='PART-C')content+=linked(packet.sources.map(s=>s.id));
 if(id==='PART-D')content+=linked(['QA-SIGNOFF','EXECUTION-RECEIPT','TDD-EVIDENCE',packet.sources.find(s=>s.path.endsWith('final-reproduction-guide.md')).id]);
 if(id==='PART-D')content=content.replace(/(<h3>[\s\S]*?<\/pre>)/g,'<div class="excerpt">$1</div>');
 if(id==='PART-B')content=content.replace(/(<h3>[\s\S]*?<\/p>)/g,'<div class="excerpt">$1</div>');
 body+=section(id,'',content);
 if(id==='PART-A')for(const f of packet.figures){const data=await fs.readFile(path.join(out,f.path));const tall=f.id==='FIG-A2'||f.id==='FIG-A6';
  body+=section(f.id,f.id+' - '+f.title,`<p><b>Source/environment:</b> ${escape(f.environment)}. Tested commit ${escape(f.testedCommit)}. Unchanged-source reuse only; not new final/cloud execution.</p><div class="figure-image"><img src="data:image/png;base64,${data.toString('base64')}" alt="${escape(f.title)}"></div><p><b>Role, preconditions, steps:</b> ${escape(f.rolePreconditionsSteps)}<br><b>Expected:</b> ${escape(f.expected)}<br><b>Actual and limits:</b> ${escape(f.actual)}</p><p>Original file: ${escape(f.originalPath)}. SHA256 ${f.sha256}. Full report/signoff in QA-SIGNOFF, p.${pageMap['QA-SIGNOFF']||'TBD'}.</p>`,tall?'figure-page portrait-figure':'figure-page');
 }
}
for (const s of packet.sources){const content=await fs.readFile(path.join(root,s.path),'utf8');body+=section(s.id,s.id+' - Complete source: '+s.path,`<p class="source-note">Complete engineering document from accepted evidence snapshot ${packet.sourceCommit}. Original Git-byte SHA256 ${s.sha256}. Historical pending/proposed/old-version statements below retain capture context; current report PartsA-D and accepted source-evidence receipts give current dispositions. Later feature contracts extend S1 rules; no historical test outcome is relabeled. The complete document follows.</p>`+await convert(content,path.join(root,s.path)),'appendix');}
for(const [file,id] of [['history-receipts.md','HISTORY-RECEIPTS'],['qa-signoff.md','QA-SIGNOFF'],['execution-receipt.md','EXECUTION-RECEIPT']])body+=section(id,'',await convert(await fs.readFile(path.join(out,file),'utf8'),path.join(out,file)),'appendix');
const css=`@page{size:A4;margin:18mm 15mm 18mm} @page figure{size:A3 landscape;margin:17mm 15mm} @page portraitfigure{size:420mm 594mm;margin:18mm 18mm} *{box-sizing:border-box} body{margin:0;color:#162f3c;font-family:Arial,Tahoma,sans-serif;font-size:10pt;line-height:1.45} h1{font-size:21pt;line-height:1.2;color:#154f53;margin:8pt 0 14pt} h2{font-size:14pt;color:#154f53;margin:15pt 0 7pt} h3{font-size:11pt;margin:12pt 0 5pt} h1,h2,h3,h4{break-after:avoid} p{margin:5pt 0 8pt} a{color:#17617a;text-decoration:none;overflow-wrap:anywhere} .report-section{break-before:page} .cover{break-before:auto;font-size:9.5pt;line-height:1.35}.cover h1{margin-bottom:9pt}.cover h2{margin:10pt 0 6pt} .locator{font-size:8pt;letter-spacing:.06em;color:#5b7883;border-bottom:1px solid #bfd2d7;padding-bottom:4pt} .source-note{background:#edf4f4;border-left:3px solid #4b8a8b;padding:8pt;font-size:9pt} table{border-collapse:collapse;width:100%;table-layout:fixed;margin:9pt 0 12pt;font-size:8.5pt;line-height:1.4} th,td{border:1px solid #c7d4d9;padding:5pt;vertical-align:top;overflow-wrap:anywhere;word-break:normal} th{background:#e0eeed;font-weight:bold;color:#123f43} thead{display:table-header-group} tr{break-inside:avoid} code{font-family:Consolas,monospace;font-size:8.3pt;overflow-wrap:anywhere} pre{background:#f3f6f7;border:1px solid #d2dfe3;padding:8pt;white-space:pre-wrap;overflow-wrap:anywhere;word-break:break-all;line-height:1.4;break-inside:auto} img{max-width:100%;height:auto} .cover img{width:100%;max-height:43mm;object-fit:contain} blockquote{margin:8pt 0;border-left:3px solid #8cb0b5;padding-left:10pt} li{margin-bottom:3pt}.toc-row{display:grid;grid-template-columns:36mm 1fr 10mm;gap:2mm;font-size:8.2pt;line-height:1.35;padding:2pt;border-bottom:1px solid #e6eeee;break-inside:avoid}.toc-row span{text-align:right} #PART-C table th:nth-child(1){width:25%} #PART-C table th:nth-child(2){width:23%} #PART-C table th:nth-child(3){width:40%} #PART-C table th:nth-child(4){width:12%}.figure-page{page:figure;font-size:10pt;line-height:1.3;break-before:page;break-after:page}.figure-page h1{font-size:17pt}.figure-image{height:177mm;display:flex;align-items:center;justify-content:center;margin:3mm 0}.figure-image img{max-height:177mm;max-width:365mm;object-fit:contain}.portrait-figure{page:portraitfigure}.portrait-figure .figure-image{height:444mm}.portrait-figure .figure-image img{max-height:444mm;max-width:382mm}.appendix{font-size:9.5pt}.appendix h1{font-size:17pt}.appendix table{font-size:8.5pt}.appendix pre{font-size:8.2pt} .appendix img{max-height:220mm;object-fit:contain} ul,ol{padding-left:17pt}`;
const html=`<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Gather Final delivery report - review draft</title><style>${css} .excerpt{break-inside:avoid} #EXECUTION-RECEIPT pre{break-inside:avoid}</style></head><body>${body}</body></html>`;
await fs.writeFile(path.join(out,'final-delivery-report.html'),html);
const browser=await chromium.launch({headless:true,executablePath:process.env.REPORT_CHROMIUM || undefined});
try{
 const context=await browser.newContext({javaScriptEnabled:false,serviceWorkers:'block'});await context.route('**/*',r=>r.abort());const page=await context.newPage();await page.setContent(html,{waitUntil:'load',timeout:120000});
 const bad=await page.evaluate(()=>[...document.images].filter(i=>!i.complete||i.naturalWidth===0).map(i=>i.alt));if(bad.length)throw new Error('Broken embedded images '+bad);
 await page.pdf({path:path.join(out,'final-delivery-report.pdf'),tagged:true,outline:true,printBackground:true,preferCSSPageSize:true,displayHeaderFooter:true,headerTemplate:'<div style="font:8px Arial;width:100%;padding:0 15mm;color:#58717a">GATHER / FINAL DELIVERY / REVIEW DRAFT / v1.0.0</div>',footerTemplate:'<div style="font:8px Arial;width:100%;padding:0 15mm;color:#58717a;text-align:right">Page <span class="pageNumber"></span> / <span class="totalPages"></span></div>'});
 console.log(JSON.stringify({result:'PASS',network:'ALL_REQUESTS_BLOCKED',sourceDocuments:packet.sources.length,selectedFigures:packet.figures.length,toolVersions:{marked:'17.0.5',playwright:'1.62.1'},mapped:args.includes('--page-map')}));
}finally{await browser.close();}
