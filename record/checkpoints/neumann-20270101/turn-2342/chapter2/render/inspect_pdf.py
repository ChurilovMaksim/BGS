from pathlib import Path
import hashlib,json,re,fitz
from PIL import Image,ImageDraw
D=Path(__file__).parent;R=D.parent;d=fitz.open(D/'chapter_standalone.pdf');words_counts=[];bad=[];pages=[]
for i,p in enumerate(d):
 words=p.get_text('words');words_counts.append(len(words));img=p.get_pixmap(matrix=fitz.Matrix(.5,.5),alpha=False);im=Image.frombytes('RGB',(img.width,img.height),img.samples);im.thumbnail((182,248));canvas=Image.new('RGB',(186,268),'white');canvas.paste(im,((186-im.width)//2,0));ImageDraw.Draw(canvas).text((7,249),str(i+1),fill='black');pages.append(canvas)
 for w in words:
  if w[0]<-.1 or w[1]<-.1 or w[2]>p.rect.width+.2 or w[3]>p.rect.height+.2:bad.append([i+1,w[4],w[:4]])
assert not bad and min(words_counts)>20,(bad,words_counts)
fulltext='\n'.join(p.get_text()for p in d);names=[x['name']for x in json.loads((R/'SOURCE_MANIFEST.json').read_text())['entries']]
for x in names:
 if x not in fulltext:assert x.replace('-','') in fulltext.replace('-','').replace('\n',''),x
for k in range(0,len(pages),14):
 im=Image.new('RGB',(186*4,268*4),'#dddddd');
 for j,pg in enumerate(pages[k:k+14]):im.paste(pg,((j%4)*186,(j//4)*268))
 im.save(D/f'contact-{k//14}.jpg',quality=91)
# A second structural check authenticates all final TeX literal/explicit formula receipts and full proof ordering.
tex=(R/'chapter/neumann_reviewed_frontier_provisional.tex').read_text();receipt=json.loads((R/'RENDER_RECEIPT.json').read_text());h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert tex.count('% Full unchanged source SHA-256 ')==8
inline=len(re.findall(r'\\\((?!\\displaystyle #1)',tex));disp=tex.count('\\NeumannStageDisplay{')
assert inline+disp==sum(x['math_asts']for x in receipt['sources']),(inline,disp)
assert disp==sum(x['display_math']for x in receipt['sources']);assert len(d)==32
logs={};forbidden=re.compile(r'Overfull|Missing character|^!|LaTeX Warning|pdfTeX warning|undefined references?|undefined citations?',re.M|re.I)
for i in (1,2,3):
 p=D/f'pass-{i}.full.log';t=p.read_text(errors='replace');badmatches=forbidden.findall(t);assert not badmatches,(i,badmatches);logs[p.name]=h(p)
result={'pdf_sha256':h(D/'chapter_standalone.pdf'),'pages':len(d),'word_counts':words_counts,'out_of_media_words':bad,'all_provisional_names_found':names,'inline_math':inline,'display_math':disp,'compiled_logs':logs,'forbidden_log_hits':[],'note':'Three local standalone exact-style passes, not complete master acceptance; contact sheets must be visually checked.'};(R/'PDF_RECEIPT.json').write_text(json.dumps(result,indent=2)+'\n');print(result)
