"""Read-only Pandoc 3.1.11.1 replay of all seven scoped coupled W6 and curvature proofs."""
from pathlib import Path
import hashlib,json,re,subprocess
if not __debug__:
 raise RuntimeError("Run with assertions enabled.")
E=Path(__file__).resolve().parent
R=E.parents[2]
J=json.loads((E/'MANIFEST.json').read_text())['assets']
F='manuscript/unified_sections/coupled_w6_curvature_2145_2148.tex'
base=b''

def h(x):return hashlib.sha256(x if isinstance(x,bytes) else x.encode()).hexdigest()
suffix=r'''
% Complete coupled W6 and native curvature proofs after TRACE2144.
\begingroup\sloppy\setlength{\emergencystretch}{5em}
\newcommand{\GrothDisplay}[2]{\par\begingroup\smallskip\noindent\makebox[\linewidth][c]{\sbox0{\(\displaystyle #1\)}\ifdim\wd0>.90\linewidth\resizebox{.90\linewidth}{!}{\usebox0}\else\usebox0\fi\hspace{.5em}#2}\par\smallskip\endgroup}
'''
records=[]
args=['pandoc','-f','markdown+tex_math_single_backslash+tex_math_dollars-auto_identifiers','-t','json']
for k,g in J.items():
 for f in g['proofs']:
  s=(R/f['path']).read_bytes();assert h(s)==f['sha256']
  safe=re.sub(rb'\(\*+\)',lambda m:m[0].replace(b'*',br'\*'),s) # Prose-only labels (*)/(**) in these six exact inputs.
  safe=safe.replace(br'The (O(\log N))-edge',br'The $O(\log N)$-edge')
  # These seven frozen inputs occasionally use plain-text mathematics in prose.
  # Protect code spans and all already-delimited formulae before targeted repairs.
  quoted = re.compile(r'(`[^`\n]*`|\$\$.*?\$\$|\\\[.*?\\\]|\\\(.*?\\\)|(?<!\\)\$(?:\\.|[^$])*?(?<!\\)\$)',re.S)
  chunks=quoted.split(safe.decode())
  controls={
   '2^{M_N}':r'2^{M_N}', 'O(e^{-c3m})':r'O(e^{-c_3m})', 'η,c3>0':r'\eta,c_3>0',
   'c_*>0':r'c_*>0', 'm_i≥AN':r'm_i\ge AN','m≥AN':r'm\ge AN','ηm':r'\eta m',
   '1−ε':r'1-\epsilon','v−2':r'v-2','−4/3':r'-4/3','i∈S':r'i\in S','j∈T':r'j\in T',
   'r≥3':r'r\ge3','ℓ²':r'\ell^2','≥2':r'\ge2','≥1':r'\ge1',
  }
  for pos in range(0,len(chunks),2):
   c=chunks[pos]
   for plain,formula in controls.items(): c=c.replace(plain,'$'+formula+'$')
   c=c.replace('reducing c5 and','reducing $c_5$ and')
   chunks[pos]=c
  safe=''.join(chunks).encode()
  tree=json.loads(subprocess.check_output(args,input=safe));math=[]
  def walk(p):
   if isinstance(p,list):
    for x in p:walk(x)
   elif isinstance(p,dict):
    if p.get('t')=='Math':math.append(p['c'])
    for v in p.values():walk(v)
  walk(tree);tex=subprocess.check_output(['pandoc','-f','json','-t','latex','--wrap=none','--shift-heading-level-by=1'],input=json.dumps(tree).encode()).decode()
  def breakcode(m):
   literal=m[1].replace(r'\_', '_');return r'\nolinkurl{'+literal+'}' if len(literal)>34 and re.fullmatch(r'[A-Za-z0-9_./-]+',literal) else m[0]
  tex=re.sub(r'\\texttt\{([^{}]*)\}',breakcode,tex)
  tex=tex.replace('Sine₂',r'Sine\ensuremath{_{2}}').replace('…',r'\ldots{}')
  tex=tex.replace('≤',r'\ensuremath{\le}').replace('²',r'\textsuperscript{2}')
  tex=tex.replace(r'h\^{}\{-1\}',r'\(h^{-1}\)')
  tex=re.sub(r'(?<![A-Za-z])([MwBcm])\\_([Npi*])(?![A-Za-z])',lambda m:r'\('+m[1]+'_'+m[2]+r'\)',tex)
  for short in ('f','D','J'):
   tex=re.sub(r'(?<![A-Za-z])'+short+r'\\_N(?![A-Za-z])',lambda _:r'\('+short+r'_N\)',tex)
  tex=re.sub(r'\\label\{[^}]*\}','',tex)
  def display(m):
   body=m[1].strip().replace(r'\begin{split}',r'\begin{aligned}').replace(r'\end{split}',r'\end{aligned}')
   tags=re.findall(r'\\tag\{([^}]+)\}',body)
   assert len(tags)<=1,tags
   body=re.sub(r'\\tag\{([^}]+)\}','',body)
   if r'\\' in body and not r'\begin{' in body:body=r'\begin{gathered}'+body+r'\end{gathered}'
   return '\n'+r'\GrothDisplay{'+body+'}{'+('('+tags[0]+')' if tags else '')+'}\n'
  tex=re.sub(r'\\\[(.*?)\\\]',display,tex,flags=re.S)
  tex='\n'.join(line.rstrip() for line in tex.split('\n'))
  suffix+='\n% '+f['sha256']+'\n'+r'\noindent\textbf{BGS-TRACE-'+k+r'.} \BgsSource{'+f['path']+r'}{Proof source.}\par'+'\n'+tex+'\n'
  records.append(dict(row=k,source=f['path'],source_sha256=h(s),pandoc_math_asts=len(math),pandoc_math_sha256=h(json.dumps(math,ensure_ascii=False)),render_sha256=h(tex)))
suffix+='\\endgroup\n'
expected={'base_sha256':h(base),'append_sha256':h(suffix),'render':records}
assert (R/F).read_bytes()==suffix.encode(), "Canonical full proof section bytes diverged."
assert json.loads((E/'canonical_render.json').read_text())==expected
assert len(records)==7 and len(set(v['row'] for v in records))==4
print('PASS: seven complete proof notes for four claims, '+str(sum(r['pandoc_math_asts'] for r in records))+' formula bodies; canonical source and receipt match.')
