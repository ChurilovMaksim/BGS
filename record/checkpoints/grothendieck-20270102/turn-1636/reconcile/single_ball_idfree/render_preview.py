from pathlib import Path
import sys,re,json,hashlib
sys.path.insert(0,str(Path('..').resolve()))
from native_tex_renderer import renderbody
D=Path('render_preview');D.mkdir(exist_ok=True)
M=json.load(open('admission_manifest.json'))
pat=re.compile(r'(?<!\\)\$\$(.*?)\$\$|\\\[(.*?)\\\]|(?<![\\$])\$(?!\$)(.*?)(?<!\\)\$(?!\$)|\\\((.*?)\\\)',re.S)
H=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
rows=[]
for e in M['entries']:
 p=Path((e.get('maintained_scope') or e['raw_source'])['path']);s=p.read_text();f=[]
 def repl(m):
  k=next(i for i,v in enumerate(m.groups())if v is not None);body=m.group(k+1).replace('σ',r'\sigma{}');display=k<2
  if display:
   tag='';z=re.search(r'\\tag\{([^{}]+)\}',body)
   if z:tag='('+z.group(1)+')';body=body[:z.start()]+body[z.end():]
   t=r'\PhaseFitDisplay{'+body+'}{'+tag+'}'
  else:t=r'\('+body+r'\)'
  token='ZZM'+str(len(f)).zfill(5)+'Q';f.append((token,t,m.group(0)));return token
 tmp=pat.sub(repl,s);q=renderbody(tmp)
 if e['stage']=='7e21bfee-single-ball': q=q.replace(r'J\ensuremath{_{2}} admits',r'\texorpdfstring{J\ensuremath{_{2}}}{J2} admits',1)
 for x,t,o in f:
  assert q.count(x)==1;q=q.replace(x,t)
 p_out=D/(e['stage']+'.tex');p_out.write_text(q+'\n');rows.append({'stage':e['stage'],'source_sha256':H(p),'fragment_sha256':H(p_out),'exact_formula_tokens':len(f),'display_tokens':sum(z[1].startswith(r'\PhaseFitDisplay')for z in f)})
 print(e['stage'],len(f))
meta=(Path('../phase_render_preview/preview.tex').read_text().split('\\begin{document}')[0]);q=meta+'\\begin{document}\n\\sloppy\\setlength{\\emergencystretch}{5em}\n'+''.join('\\input{'+e['stage']+'.tex}\n'for e in M['entries'])+'\\end{document}\n';(D/'preview.tex').write_text(q)
(D/'receipt.json').write_text(json.dumps(rows,indent=2)+'\n')
