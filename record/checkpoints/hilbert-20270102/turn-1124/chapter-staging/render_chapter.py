import hashlib,subprocess,re,json,os
from pathlib import Path
from playwright.sync_api import sync_playwright
import fitz
P=Path(__file__).resolve().parent
src=P/'full_article.md'
ts=lambda b:hashlib.sha256(b).hexdigest()
raw=json.loads(subprocess.check_output(['pandoc','-f','markdown+tex_math_single_backslash+tex_math_dollars-smart','-t','json',src]))
count=0; roman=0
def proc(x):
 global count,roman
 if isinstance(x,dict):
  if x.get('t')=='Math':
   count+=1
   s=x['c'][1]
   a,b=re.subn(r'\{\\rm\s+([^{}]+?)\}',lambda q:r'\mathrm{'+q[1]+'}',s)
   roman+=b;x['c'][1]=a
  else:
   for v in x.values():proc(v)
 elif isinstance(x,list):
  for v in x:proc(v)
proc(raw)
converted=subprocess.run(['pandoc','-f','json','-t','html5','--mathml','--wrap=none'],input=json.dumps(raw).encode(),stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
(P/'render-pandoc.log').write_bytes(converted.stderr)
if converted.stderr:raise ValueError(converted.stderr.decode()[:600])
body=converted.stdout.decode()
# Each proof starts on a new sheet. Only formatting is changed, not the original source bytes.
body=re.sub(r'<hr />\s*<p><strong>(Study [^<]+)</strong></p>',r'<div class="part">\1</div>',body)
css="""
@page{size:A4;margin:20mm 20mm 21mm 21mm}
*{box-sizing:border-box}html{font-family:"DejaVu Serif",serif;color:#182329}body{font-size:10pt;line-height:1.41;margin:0;padding:0}
h1,h2,h3,h4{font-family:"DejaVu Sans",sans-serif;line-height:1.15;break-after:avoid;color:#163d50;font-weight:600}
h1{font-size:21pt;letter-spacing:-.65pt;margin:.8em 0 .6em}h2{font-size:14pt;margin:1.35em 0 .45em}h3{font-size:12pt}p{margin:.46em 0;widows:3;orphans:3}
.part{break-before:page;border-top:2px solid #337187;padding-top:1.1em;font:600 9pt "DejaVu Sans",sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#317180;break-after:avoid}
ol,ul{padding-left:1.5em}li{margin:.3em 0}strong{font-weight:600}
a{color:#145769;text-decoration:none}code,pre{font-family:"DejaVu Sans Mono",monospace;font-size:.81em;white-space:pre-wrap;overflow-wrap:anywhere}
p,li{overflow-wrap:anywhere}pre{padding:.35em;border-left:2px solid #789;background:#f6f7f8}
math{font-family:"Latin Modern Math","DejaVu Math TeX Gyre",serif}math[display=block]{display:block;margin:.45em auto;break-inside:avoid}
body{max-width:169mm}
"""
html='<!doctype html><html lang="en"><meta charset="utf-8"><title>BGS · January 2 provisional chapter</title><style>'+css+'</style><body>'+body+'</body></html>'
(P/'full_article.html').write_text(html)
with sync_playwright() as W:
 br=W.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--allow-file-access-from-files'])
 page=br.new_page(viewport={'width':639,'height':1000})
 page.goto((P/'full_article.html').as_uri());page.emulate_media(media='print');page.evaluate('document.fonts.ready')
 adjustments=page.evaluate('''() => {let ans=[]; const width=document.body.getBoundingClientRect().width;for(const m of document.querySelectorAll('math')){const cs=Array.from(m.querySelectorAll('*')).filter(x=>!['semantics','annotation','mspace'].includes(x.tagName.toLowerCase())).map(x=>x.getBoundingClientRect()).filter(q=>q.width&&q.height);if(!cs.length)continue;const l=Math.min(...cs.map(q=>q.left)),r=Math.max(...cs.map(q=>q.right));const w=r-l;if(w>width-4){const factor=(width-8)/w;m.style.fontSize=(parseFloat(getComputedStyle(m).fontSize)*factor)+'px';ans.push([m.getAttribute('display'),factor]);}}return ans;}''')
 page.pdf(path=str(P/'full_article.pdf'),format='A4',print_background=True,prefer_css_page_size=True,display_header_footer=True,header_template='<div style="font:8px Arial;color:#73818b;width:100%;margin:0 20mm">BGS RESEARCH PROGRAMME &nbsp; / &nbsp; PROVISIONAL FULL-TEXT CHAPTER</div>',footer_template='<div style="font:8px Arial;color:#73818b;width:100%;text-align:right;margin:0 20mm">2 JANUARY 2027 &nbsp;·&nbsp; <span class="pageNumber"></span> / <span class="totalPages"></span></div>')
 br.close()
doc=fitz.open(P/'full_article.pdf')
pages=[]
for i,p in enumerate(doc):
 boxes=p.get_text('words')
 if len(boxes)<10:raise ValueError('empty page '+str(i))
 # A running header/footer may be outside the body box, but no text can leave its physical page.
 outside=[b for b in boxes if b[0]<0 or b[2]>p.rect.width+.5 or b[1]<0 or b[3]>p.rect.height+1]
 if outside: raise ValueError(('physical clipping',i,outside[:2]))
 pages.append({'page':i+1,'words':len(boxes),'bounds':[round(min(b[0] for b in boxes),1),round(max(b[2] for b in boxes),1)]})
receipt={'full_md_sha256':ts(src.read_bytes()),'html_sha256':ts((P/'full_article.html').read_bytes()),'pdf_sha256':ts((P/'full_article.pdf').read_bytes()),'pages':len(doc),'complete_math_nodes':count,'format_only_roman_font_commands':roman,'pandoc_mathml_warnings':0,'display_adjustments':adjustments,'page_checks':pages,'note':'Immutable Markdown is authoritative. The render alone modernizes roman-font controls, renders math as MathML and fits wide formulas, without editing a proof source.'}
(P/'RENDER_RECEIPT.json').write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')
print({k:v for k,v in receipt.items() if k not in ('page_checks','display_adjustments','note')},'adjusted',len(adjustments))

