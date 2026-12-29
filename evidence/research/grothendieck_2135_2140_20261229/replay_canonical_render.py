"""Read-only Pandoc 3.1.11.1 replay of all seven scoped proofs."""
from pathlib import Path
import hashlib,json,re,subprocess
if not __debug__:
 raise RuntimeError("Run with assertions enabled.")
E=Path(__file__).resolve().parent
R=E.parents[2]
J=json.loads((E/'MANIFEST.json').read_text())['assets']
F='manuscript/unified_sections/winding_w6_2135_2140.tex'
base=b''

def h(x):return hashlib.sha256(x if isinstance(x,bytes) else x.encode()).hexdigest()
suffix=r'''
% Full native winding, signed W6 and nonnative comparator proofs; continuation after TRACE2134.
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
  for short in ('f','D','J'):
   tex=re.sub(r'(?<![A-Za-z])'+short+r'\\_N(?![A-Za-z])',lambda _:r'\('+short+r'_N\)',tex)
  tex=re.sub(r'\\label\{[^}]*\}','',tex)
  def display(m):
   body=m[1].strip()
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
assert len(records)==7 and len(set(v['row'] for v in records))==6
print('PASS: seven complete proof notes for six claims, '+str(sum(r['pandoc_math_asts'] for r in records))+' formula bodies; canonical source and receipt bytes match.')
