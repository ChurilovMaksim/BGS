from spec import *
import subprocess
Z=R/E
manifest=json.loads((Z/'MANIFEST.json').read_text());m=manifest['assets'];srefs=json.loads((Z/'proof_sources.json').read_text());rec=[];blocks=[];m0=r'''% Exact native source chapter. All finite mechanical kernels retain bounded scope.
\begingroup\sloppy\setlength{\emergencystretch}{5em}
\newcommand{\BgsRecoveredInline}[1]{\sbox0{\(#1\)}\ifdim\wd0>.82\linewidth\resizebox{.82\linewidth}{!}{\usebox0}\else\usebox0\fi}
\newcommand{\BgsRecoveredDisplay}[2]{\par\begingroup\smallskip\noindent\makebox[\linewidth][c]{\sbox0{\(\displaystyle #1\)}\ifdim\wd0>.89\linewidth\resizebox{.89\linewidth}{!}{\usebox0}\else\usebox0\fi\hspace{.5em}#2}\par\smallskip\endgroup}
'''
def plain(s):
 d={'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}','<':r'\textless{}','>':r'\textgreater{}','°':r'\textdegree{}','±':r'\ensuremath{\pm}','²':r'\textsuperscript{2}','³':r'\textsuperscript{3}','¹':r'\textsuperscript{1}','⁴':r'\textsuperscript{4}','·':r'\ensuremath{\cdot}','↦':r'\ensuremath{\mapsto}','−':r'\ensuremath{-}','§':r'\S{}','“':r'``','”':"''"}
 # Punctuation is literal except marked emphasis delimiters handled outside this function.
 out=[]
 for v in re.split(r'(\s+)',s):
  if not v:continue
  if len(v)>27 and not v.isspace():out.append(r'\allowbreak{}'.join(''.join(d.get(c,c) for c in v[i:i+12]) for i in range(0,len(v),12)))
  else:out.append(''.join(d.get(c,c) for c in v))
 return ''.join(out)
def fmt_text(s):
 return ''.join((r'\textbf{'+plain(x[2:-2])+'}') if x.startswith('**') and x.endswith('**') and len(x)>4 else plain(x) for x in re.split(r'(\*\*[^*\n]+?\*\*)',s))
def parse(s):
 pat=r'(\\\[.*?\\\]|\\\(.*?\\\))';sp=re.split(pat,s,flags=re.S);eq=[];data=[]
 for x in sp:
  if x.startswith(r'\[') or x.startswith(r'\('):
   disp=x.startswith(r'\[');u=x[2:-2];eq.append((disp,u));tag=re.findall(r'\\tag\{([^}]+)\}',u);assert len(tag)<=1
   if disp:
    body=re.sub(r'\\tag\{[^}]+\}','',u).replace(r'\begin{split}',r'\begin{aligned}').replace(r'\end{split}',r'\end{aligned}').strip()
    if r'\\' in body and r'\begin{' not in body:body=r'\begin{gathered}'+body+r'\end{gathered}'
    data.append('\n'+r'\BgsRecoveredDisplay{'+body+'}{'+('('+tag[0]+')' if tag else '')+'}\n')
   else:data.append(r'\BgsRecoveredInline{'+u+'}')
  else:
   out=[]
   for ln in x.splitlines(keepends=True):
    end='\n' if ln.endswith('\n') else '';l=ln[:-1] if end else ln
    mt=re.match(r'^(#{1,5}) +(.*)$',l)
    if mt:out.append(r'\par\medskip\noindent\textbf{'+fmt_text(mt[2])+'}'+r'\par'+end)
    elif l.startswith(('- ','* ')):out.append(r'\par\noindent\textbullet{} '+fmt_text(l[2:])+end)
    else:out.append(fmt_text(l)+end)
   data.append(''.join(out))
 assert ''.join(sp)==s
 # A whole-source parser receipt binds every math interior and the reversible exact source, not sampled formulas.
 return ''.join(data),eq
last=None
for r in srefs:
 s=(R/r['path']).read_text();cid=r['id'];assert sha(R/r['path'])==m[cid][r['path']];tex,eq=parse(s);assert len(eq)+sum(u.count(r'\(')+u.count(r'\[') for _,u in eq)==s.count(r'\(')+s.count(r'\[')
 # Keep the canonical claim marker in the form recognized by the unchanged maintained parser.
 title=(r'\noindent\textbf{'+cid+'.} ' if last!=cid else r'\noindent\textbf{Exact audited companion proof.} ');last=cid;blocks.append(title+r'\BgsSource{'+r['path']+r'}{Proof source.}\par'+'\n'+tex);rec.append(dict(id=cid,path=r['path'],raw_sha256=r['raw_sha256'],source_sha256=sha(R/r['path']),render_sha256=hashlib.sha256(tex.encode()).hexdigest(),display_count=sum(d for d,_ in eq),inline_count=sum(not d for d,_ in eq),ordered_math_sha256=hashlib.sha256(json.dumps(eq,ensure_ascii=False).encode()).hexdigest()))
out=m0+'\n'.join(blocks)+'\n'+r'\endgroup'+'\n';(R/C).write_text('\n'.join(l.rstrip() for l in out.split('\n')));p=R/'manuscript/BGS_unified.tex';s=subprocess.check_output(['git','-C',str(R),'show','HEAD:manuscript/BGS_unified.tex']).decode();old=r'\input{unified_sections/neumann_refereed_native_and_positive_heat_2526_2541.tex}';assert s.count(old)==1;p.write_text(s.replace(old,old+'\n'+r'\input{'+C[11:]+'}'));(Z/'canonical_render.json').write_text(json.dumps(dict(scope='Entire proof sources; original delimited formula order/bytes retained, only layout wrappers and text escaping applied for LaTeX.',chapter=C,chapter_sha256=sha(R/C),sources=rec),ensure_ascii=False,indent=2)+'\n');print('sources',len(rec),'math',sum(x['inline_count']+x['display_count'] for x in rec))
