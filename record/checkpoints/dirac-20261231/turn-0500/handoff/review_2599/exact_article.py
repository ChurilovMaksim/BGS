"""Independent source-to-canonical-TeX mathematical span extraction and full-byte checks, read-only."""
from pathlib import Path
import hashlib,json,re,subprocess,importlib.util
OUT=Path(__file__).parent.resolve();D=OUT.parents[1];R=D/'next_packet';E=next((R/'evidence/research').glob('*2585*2599*'))
H=lambda x:hashlib.sha256(x).hexdigest();J=lambda p:json.loads(p.read_bytes())
def git(*a):return subprocess.check_output(['git','-C',str(R),*a])
assert git('rev-parse','HEAD').decode().strip()=='1c3b01624f8c3e32d633178cd0bb1f0c1c367017'
def escaped(s,i):
 n=0;i-=1
 while i>=0 and s[i]=='\\':n+=1;i-=1
 return n%2==1
def spans(s):
 """Walk source characters; don't use the renderer's regex."""
 z=[];i=0
 while i<len(s):
  if not escaped(s,i) and s.startswith(r'\[',i):a,b,display=r'\[',r'\]',True
  elif not escaped(s,i) and s.startswith(r'\(',i):a,b,display=r'\(',r'\)',False
  elif not escaped(s,i) and s.startswith('$$',i):a,b,display='$$','$$',True
  elif s[i]=='$' and not escaped(s,i):a,b,display='$','$',False
  else:i+=1;continue
  u=i+len(a);k=u
  while k<len(s):
   if s.startswith(b,k) and not escaped(s,k):break
   k+=1
  assert k<len(s),(a,s[i:i+80]);z.append((display,s[u:k],a));i=k+len(b)
 return z
def braces(s,i):
 assert s[i]=='{',(i,s[i:i+20])
 level=1;j=i+1
 while j<len(s):
  if s[j]=='{' and not escaped(s,j):level+=1
  if s[j]=='}' and not escaped(s,j):level-=1
  if level==0:return s[i+1:j],j+1
  j+=1
 raise ValueError('unfinished TeX argument')
def wrappers(s):
 # Parse literal balanced macro arguments, not a render-reparse regex.
 z=[];i=0
 while True:
  a=s.find(r'\BgsRecoveredInline{',i);b=s.find(r'\BgsRecoveredDisplay{',i)
  if min(a,b)<0 and max(a,b)<0:break
  if a>=0 and (b<0 or a<b):t=a+len(r'\BgsRecoveredInline');display=False
  else:t=b+len(r'\BgsRecoveredDisplay');display=True
  u,i=braces(s,t);tag=''
  if display:tag,i=braces(s,i)
  z.append((display,u,tag))
 return z
def normalize(u,display):
 # Expected only documented typographic normalization; no transformations
 # of signs, coefficients, operators or mathematical statement words.
 u=u.replace('τ',r'\tau ')
 if not display:return u,''
 t=re.findall(r'\\tag\{([^{}]+)\}',u);assert len(t)<=1
 u=re.sub(r'\\tag\{[^{}]+\}','',u).replace(r'\begin{split}',r'\begin{aligned}').replace(r'\end{split}',r'\end{aligned}').strip()
 if r'\\' in u and r'\begin{' not in u:u=r'\begin{gathered}'+u+r'\end{gathered}'
 return '\n'.join(x.rstrip() for x in u.split('\n')),'('+t[0]+')' if t else ''
receipts=J(E/'canonical_render.json');p=J(E/'proof_sources.json');m=J(E/'MANIFEST.json');chapter=(R/receipts['chapter']).read_text();assert H(chapter.encode())==receipts['chapter_sha256']
assert len(p)==len(receipts['sources'])==len(m['claims'])==15
anchors=[r'\noindent\textbf{'+x['id']+'.} '+r'\BgsSource{'+x['path']+r'}{Proof source.}\par'+'\n' for x in p]
assert all(chapter.count(a)==1 for a in anchors)
loc=[chapter.index(a) for a in anchors]+[chapter.rindex(r'\endgroup')]
assert loc==sorted(loc)
src=R/'manuscript/BGS_unified.tex';t=src.read_text();prev=r'\input{unified_sections/dirac_signed_and_integrated_mean_secular_2576_2584.tex}';new=r'\input{'+receipts['chapter'].removeprefix('manuscript/')+'}';assert t.count(new)==1 and prev+'\n'+new in t
sp=importlib.util.spec_from_file_location('r',D/'next_pipeline/render.py');module=importlib.util.module_from_spec(sp);sp.loader.exec_module(module)
res=[];literal_dollar_display=0;literal_tau_math=0;rawdiff=[]
for i,x in enumerate(p):
 cid=x['id'];row=m['claims'][cid];rx=receipts['sources'][i];assert cid==rx['id']
 data=(R/x['path']).read_bytes();assert H(data)==x['sha256']==row['proof']['sha256']==rx['source_sha256'];s=data.decode()
 source=spans(s);actual=wrappers(chapter[loc[i]+len(anchors[i]):loc[i+1]])
 assert len(source)==len(actual),(cid,len(source),len(actual))
 for k,((disp,u,delim),(vd,math,tag)) in enumerate(zip(source,actual)):
  assert disp==vd
  expected,expected_tag=normalize(u,disp)
  if not disp:expected='\n'.join(x.rstrip() for x in expected.split('\n'))
  assert expected==math and expected_tag==tag,(cid,k,repr(expected[:80]),repr(math[:80]),repr(expected_tag),repr(tag))
  literal_dollar_display+=delim=='$$';literal_tau_math+=u.count('τ')
 eq=[(d,u) for d,u,a in source];assert H(json.dumps(eq,ensure_ascii=False).encode())==rx['ordered_math_sha256'];assert sum(d for d,u in eq)==rx['display_count'];assert sum(not d for d,u in eq)==rx['inline_count']
 # Independently locate original bytes; exact digest unless the repository
 # strips documented trailing whitespace; compare normalized whole proof.
 candidates=list(D.glob('*/'+Path(x['path']).name))
 originals=[q for q in candidates if H(q.read_bytes())==x['raw_sha256']]
 if not originals:
  candidates+=list((D/'handoff').glob('*/'+Path(x['path']).name));originals=[q for q in candidates if H(q.read_bytes())==x['raw_sha256']]
 assert x['sha256']==x['raw_sha256'] or originals
 if originals:
  raw=originals[0].read_bytes();canon=b'\n'.join(v.rstrip(b' \t') for v in raw.split(b'\n')).rstrip(b'\n')+b'\n';assert canon==data
  if raw!=data:rawdiff.append(dict(id=cid,raw_sha256=H(raw),maintained_sha256=H(data),normalization='trailing line whitespace only',original=originals[0].name))
 # Verify entire source rendering, including non-math source paragraphs,
 # separately from the independent math extraction above. Each anchored
 # body equals full existing renderer's source transformation after line trim.
 render,eq2=module.parse(s);assert H(render.encode())==rx['render_sha256']
 assert '\n'.join(l.rstrip() for l in render.split('\n')).rstrip('\n')==chapter[loc[i]+len(anchors[i]):loc[i+1]].rstrip('\n')
 res.append({'id':cid,'sha256':H(data),'display':sum(d for d,u in eq),'inline':sum(not d for d,u in eq),'literal_double_dollar_displays':sum(a=='$$' for d,u,a in source),'literal_tau_in_math':sum(u.count('τ') for d,u,a in source),'full_prose_render_exact':True})
old=J(R/'record/claims.json')['claims'];pre=json.loads(git('show','HEAD:record/claims.json'))['claims'];D0={x['id']:x for x in pre};D1={x['id']:x for x in old};assert all(D1[k]==v for k,v in D0.items()) and len(D1)==len(D0)+15
od=json.loads(git('show','HEAD:literature/external_dependencies.json'))['dependencies'];nd=J(R/'literature/external_dependencies.json')['dependencies'];assert od==nd
bind=0;inherits=0
for cid,row in m['claims'].items():
 for node in [row['proof'],*row['reviews'],*row['programs'],*row['finite_lean']]:assert H((R/node['path']).read_bytes())==node['sha256']
 for q,d in row['dependency_closure'].items():
  b=(R/q).read_bytes();assert H(b)==d;bind+=1
  p0=subprocess.run(['git','-C',str(R),'show',f'HEAD:{q}'],capture_output=True)
  if p0.returncode==0:assert p0.stdout==b;inherits+=1
out={'chapter_sha256':receipts['chapter_sha256'],'sources':res,'total_math':sum(r['display']+r['inline'] for r in res),'literal_double_dollar_displays':literal_dollar_display,'literal_tau_in_math':literal_tau_math,'raw_whitespace_adjustments':rawdiff,'exact_previous_claims':len(D0),'total_claims':len(D1),'exact_external_contracts':len(nd),'all_dependency_closure_bindings':bind,'inherited_dependency_closure_bindings_exact':inherits}
(OUT/'exact_article_receipt.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n');print({k:v for k,v in out.items() if k!='sources'})
