"""Exact format replay, for the signed turning, pressure, tower and charge occupancy packet."""
from pathlib import Path
import hashlib,json,re,subprocess
if not __debug__:
 raise RuntimeError("Run with assertions enabled.")
E=Path(__file__).resolve().parent
R=E.parents[2]
J=json.loads((E/'MANIFEST.json').read_text())['assets']
F='manuscript/unified_sections/fullspark_confluent_sine_path_and_conditioned_orbit_ldp_2235_2242.tex'
base=b''

def h(x):return hashlib.sha256(x if isinstance(x,bytes) else x.encode()).hexdigest()
suffix=r'''
% Full-spark and confluent clock uncertainty, Sine-pair Gaussian path equivalence and conditioned deviation laws after TRACE2234.
\begingroup\sloppy\setlength{\emergencystretch}{5em}
\newcommand{\GrothDisplay}[2]{\par\begingroup\smallskip\noindent\makebox[\linewidth][c]{\sbox0{\(\displaystyle #1\)}\ifdim\wd0>.90\linewidth\resizebox{.90\linewidth}{!}{\usebox0}\else\usebox0\fi\hspace{.5em}#2}\par\smallskip\endgroup}
'''
def literal_notation(word):
 # Preserve grouping in historical plain-text formulas; never infer where an
 # unbraced power ends. Display mathematics already has explicit TeX.
 greek=dict(zip('ΔΣΨβγδεηθκλμνπρστφψωℓ',('Delta','Sigma','Psi','beta','gamma','delta','varepsilon','eta','theta','kappa','lambda','mu','nu','pi','rho','sigma','tau','phi','psi','omega','ell')))
 greek['ξ']='xi'
 op={'→':r'\to','∂':r'\partial','∈':r'\in','−':'-','√':r'\surd','∞':r'\infty','∧':r'\wedge','∫':r'\int','≈':r'\approx','≍':r'\asymp','≠':r'\ne','≥':r'\ge','≤':r'\le','≪':r'\ll','≫':r'\gg','⊕':r'\oplus','⊗':r'\otimes','⟨':r'\langle','⟩':r'\rangle','′':r'{}^{\prime}','²':'{}^2','³':'{}^3','·':r'\cdot','±':r'\pm','…':r'\ldots','×':r'\times'}
 markers='_^^ξΔΣΨβγδεηθκλμνπρστφψωℓ→∂∈−√∞∧∫≈≍≠≥≤≪≫⊕⊗⟨⟩′²³±'
 if not any(c in markers for c in word) or '.md' in word or word.startswith(('http','www.')) or '\\' in word or '`' in word:return None
 escaped={'{':r'\{','}':r'\}','_':r'\_','^':r'\textasciicircum{}','%':r'\%','#':r'\#','&':r'\&','~':r'\textasciitilde{}','<':r'\textless{}','>':r'\textgreater{}','|':r'\textbar{}'}
 # Render only unambiguous single-letter variables/subscripts as conventional math.
 m=re.fullmatch(r'([A-Za-zΔΣΨβγδεηθκλμνπρστφψωℓ])([′\']?)(?:_([A-Za-z0-9*]+))?',word)
 if m:
  a,prime,sub=m.groups();a=('\\'+greek[a]+' ') if a in greek else a
  return r'\('+a+("'" if prime else '')+('_{'+sub+'}' if sub else '')+r'\)'
 out=[]
 for c in word:
  if c in greek:out.append(r'\ensuremath{'+chr(92)+greek[c]+'}')
  elif c in op:out.append(r'\ensuremath{'+op[c]+'}')
  elif c=='⃗':
   if not out:raise ValueError('vector mark lost its base')
   v=out.pop();out.append(r'\ensuremath{\vec{\text{'+v+'}}}')
  else:out.append(escaped.get(c,c))
 return r'{\normalfont '+''.join(out)+'}'

records=[]
args=['pandoc','-f','markdown+tex_math_single_backslash+tex_math_dollars-auto_identifiers','-t','json']
for k,g in J.items():
 for f in g['proofs']:
  s=(R/f['path']).read_bytes();assert h(s)==f['sha256']
  safe=re.sub(rb'\(\*+\)',lambda m:m[0].replace(b'*',br'\*'),s) # Prose-only labels (*)/(**) in these six exact inputs.
  if f['path'].endswith('/native_multiclock_signed_laguerre_factorization.md'):
   src=br'Let C_{\mathbf j,h} be the complete signed subtotal';new=br'Let $C_{\mathbf j,h}$ be the complete signed subtotal'
   assert safe.count(src)==1;safe=safe.replace(src,new)
   src=r'Σ δ³≤exp[-(\tfrac12\log5-o(1))N]'.encode();new=br'$\sum \delta^3\le\exp[-(\tfrac12\log 5-o(1))N]$'
   assert safe.count(src)==1;safe=safe.replace(src,new)
  if f['sha256'].startswith('a7468416'):
   for phrase in (br'L_q(x)=\sum_{k=0}^q {q\choose k}(-x)^k/k!',br'C r^{3/2}\max_\gamma|z_\gamma|/\sqrt A \le1'):
    assert safe.count(phrase)==1;safe=safe.replace(phrase,b'$'+phrase+b'$')
  if f['path'].endswith('/native_arbitrary_clock_signed_variation_cone_factorization.md'):
   old=r'A_{il}=Σ_γ z_{iγ}\bar z_{lγ}'.encode();new=br'$A_{il}=\sum_\gamma z_{i\gamma}\bar z_{l\gamma}$'
   assert safe.count(old)==1;safe=safe.replace(old,new)
  safe=safe.replace(br'Its finite trace $ \operatorname{Tr}',br'Its finite trace $\operatorname{Tr}')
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
  corrections={}
  for pos in range(0,len(chunks),2):
   c=chunks[pos]
   for plain,formula in []: c=c.replace(plain,'$'+formula+'$')
   c=c.replace('reducing c5 and','reducing $c_5$ and')
   chunks[pos]=c
  # Exact raw tokens are replaced by unique placeholders before parsing so
  # Pandoc cannot silently eat formula underscores, carets or closing stars.
  historical={}
  def reserve(m):
   y=m[0];pre=post=''
   while y.startswith('*'):pre+='*';y=y[1:]
   while y.endswith('**'):post='**'+post;y=y[:-2]
   while y and y[-1] in '.,:;!':post=y[-1]+post;y=y[:-1]
   expr=literal_notation(y)
   if expr is None:return m[0]
   key='BGSRAWEXACT'+str(len(historical))+'TOKEN';assert key not in safe.decode()
   historical[key]=[y,expr];return pre+key+post
  if True:
   for pos in range(0,len(chunks),2):chunks[pos]=re.sub(r'[^\s]+',reserve,chunks[pos])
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
  tex=re.sub(r'\\\(\\textit\{([A-Za-z0-9_]+)\}\\\)',lambda m:r'\nolinkurl{'+m[1]+'}',tex)
  tex=re.sub(r'\\texttt\{([^{}]*)\}',breakcode,tex)
  tex=tex.replace('Sine₂',r'Sine\ensuremath{_{2}}').replace('…',r'\ldots{}')
  tex=tex.replace('≤',r'\ensuremath{\le}').replace('²',r'\textsuperscript{2}')
  tex=tex.replace(r'h\^{}\{-1\}',r'\(h^{-1}\)')
  tex=re.sub(r'(?<![A-Za-z])([MwBcm])\\_([Npi*])(?![A-Za-z])',lambda m:r'\('+m[1]+'_'+m[2]+r'\)',tex)
  for short in ('f','D','J'):
   tex=re.sub(r'(?<![A-Za-z])'+short+r'\\_N(?![A-Za-z])',lambda _:r'\('+short+r'_N\)',tex)
  tex=re.sub(r'\\label\{[^}]*\}','',tex)
  tex=tex.replace(r'{q\choose k}',r'\binom{q}{k}').replace(r'{r\choose j}',r'\binom{r}{j}')
  def display(m):
   body=m[1].strip().replace(r'\begin{split}',r'\begin{aligned}').replace(r'\end{split}',r'\end{aligned}')
   tags=re.findall(r'\\tag\{([^}]+)\}',body)
   assert len(tags)<=1,tags
   body=re.sub(r'\\tag\{([^}]+)\}','',body)
   body=re.sub(r'\n[ \t]*\n', '\n', body)  # A separate display tag must not introduce a paragraph inside aligned.
   if r'\\' in body and not r'\begin{' in body:body=r'\begin{gathered}'+body+r'\end{gathered}'
   return '\n'+r'\GrothDisplay{'+body+'}{'+('('+tags[0]+')' if tags else '')+'}\n'
  tex=re.sub(r'\\\[(.*?)\\\]',display,tex,flags=re.S)
  for key,(original,typeset) in historical.items():
   assert tex.count(key)==1,(key,original)
   tex=tex.replace(key,typeset)
  tex=tex.replace('Ω',r'\ensuremath{\Omega}').replace('·',r'\ensuremath{\cdot}').replace('∏',r'\ensuremath{\prod}').replace('¹',r'\textsuperscript{1}')
  for glyph,command in {'↓': '\\downarrow', 'ε': '\\varepsilon', 'δ': '\\delta', '³': '{}^{3}', 'α': '\\alpha', 'θ': '\\theta', 'ψ': '\\psi', '∼': '\\sim', '≥': '\\ge', '∥': '\\Vert', '₁': '{}_{1}', '↦': '\\mapsto', '∓': '\\mp'}.items():tex=tex.replace(glyph,r'\ensuremath{'+command+'}')
  # Extra literal glyphs from the frozen recovered charge and pressure proofs.
  tex=tex.replace('f̂',r'\ensuremath{\hat f}').replace('ĝ',r'\ensuremath{\hat g}').replace('½',r'\ensuremath{1/2}')
  for glyph, command in {'Φ':'Phi','ζ':'zeta','γ':'gamma','⊂':'subset','≳':'gtrsim','₀':'{}_{0}'}.items():
   tex=tex.replace(glyph,r'\ensuremath{'+(command if command.startswith('{}') else chr(92)+command)+'}')
  for glyph, command in {'Π':'Pi','ι':'iota','⇒':'Rightarrow','₂':'{}_{2}','×':'times','σ':'sigma','β':'beta'}.items():
   tex=tex.replace(glyph,r'\ensuremath{'+(command if command.startswith('{}') else chr(92)+command)+'}')
  tex=tex.replace('10⁻⁸⁰',r'\ensuremath{10^{-80}}')
  # Exact glyph-only presentation transliteration for the new prose/code sources.
  def convert_new_glyphs(piece,verbatim=False):
   if verbatim:
    for a,b in {'⁴':'^4','⁸':'^8','ⁿ':'^n','⁻':'^-','₊':'_+','₄':'_4','ℝ':'R','ℂ':'C','ᵀ':'^T','≡':'=','χ':'chi','↑':' -> ','∑':'sum','̄':'bar'}.items():piece=piece.replace(a,b)
    return piece
   piece=piece.replace('⁻\\textsuperscript{1}',r'\ensuremath{{}^{-1}}').replace('⁻\\ensuremath{{}^2}',r'\ensuremath{{}^{-2}}')
   supers={'⁰':'0','¹':'1','²':'2','³':'3','⁴':'4','⁵':'5','⁶':'6','⁷':'7','⁸':'8','⁹':'9','⁻':'-','ⁿ':'n','ᵀ':'T'}
   piece=re.sub('[⁰¹²³⁴⁵⁶⁷⁸⁹⁻ⁿᵀ]+',lambda m:r'\ensuremath{{}^{'+''.join(supers[c] for c in m[0])+'}}',piece)
   piece=re.sub(r'([A-Za-z])\u0304',lambda m:r'\ensuremath{\overline{'+m[1]+'}}',piece)
   for a,b in {'₊':'{}_{+}','₄':'{}_{4}','ℝ':r'\mathbb{R}','ℂ':r'\mathbb{C}','≡':r'\equiv','χ':r'\chi','↑':r'\uparrow','∑':r'\sum'}.items():piece=piece.replace(a,r'\ensuremath{'+b+'}')
   return piece
  parts=re.split(r'(\\begin\{verbatim\}.*?\\end\{verbatim\})',tex,flags=re.S)
  tex=''.join(convert_new_glyphs(part,part.startswith(r'\begin{verbatim}')) for part in parts)
  # Math-like indented source examples arrive as verbatim from Pandoc. Its
  # earlier normal-form macro pass has already escaped their math tokens, so
  # typeset those exact tokens rather than printing the TeX commands literally.
  def readable_formula_block(m):
   body=m[1].strip('\n'); body=body.replace(r'\textbar{}_4',r'\textbar{}\ensuremath{{}_{4}}').replace(')_+)',r')\ensuremath{{}_{+}})').replace(')_+]',r')\ensuremath{{}_{+}}]').replace(')^T',r')\ensuremath{{}^{T}}')
   body=re.sub(r'(?<!\\)_([0-9+])',lambda v:r'\ensuremath{{}_{'+v[1]+'}}',body)
   body=body.replace(r'^-\textsuperscript{1}',r'\ensuremath{{}^{-1}}')
   body=body.replace('L^4(Haar)',r'L\ensuremath{{}^{4}}(Haar)')
   body='\n'.join(r'\noindent '+line.lstrip()+r'\par' for line in body.splitlines() if line.strip())
   return r'\begin{quote}\raggedright\small'+'\n'+body+'\n'+r'\end{quote}'
  tex=re.sub(r'\\begin\{verbatim\}(.*?)\\end\{verbatim\}',readable_formula_block,tex,flags=re.S)
  for glyph,command in {'ℬ':r'\mathcal{B}','ℒ':r'\mathcal{L}','∇':r'\nabla','Γ':r'\Gamma'}.items():tex=tex.replace(glyph,r'\ensuremath{'+command+'}')
  tex=tex.replace('₋',r'\ensuremath{{}_{-}}').replace('π',r'\ensuremath{\pi}')
  assert '\u0302' not in tex, 'Unresolved combining hat in exact source rendering'
  # Break long escaped source filenames without changing their visible text.
  tex=re.sub(r'(?<![A-Za-z0-9])(?:[A-Za-z0-9.-]+\\_)+[A-Za-z0-9.-]+\.md',lambda m:r'\nolinkurl{'+m[0].replace(r'\_','_')+'}',tex)
  tex='\n'.join(line.rstrip() for line in tex.split('\n'))
  suffix+='\n% '+f['sha256']+'\n'+r'\noindent\textbf{BGS-TRACE-'+k+r'.} \BgsSource{'+f['path']+r'}{Proof source.}\par'+'\n'+tex+'\n'
  records.append(dict(row=k,source=f['path'],source_sha256=h(s),pandoc_math_asts=len(math),literal_math_tokens=len(historical),literal_tokens_sha256=h(json.dumps(list(historical.values()),ensure_ascii=False)),pandoc_math_sha256=h(json.dumps(math,ensure_ascii=False)),render_sha256=h(tex)))
# ERR-144: explicitly tether the new article attribution note to its immutable review.
attribution=R/'record/audits/trace2217_priority_and_independent_mechanism_20261229.md'
assert h(attribution.read_bytes())=='8d824d09dddb3c83ffebcee11e2d974a4f59592cc8f8b8fa61d833ebbcd0baca'
suffix+=r'''
\paragraph*{ERR-144: attribution and independent proof mechanism.}
TRACE1005 already establishes all-order projective native phase independence on the literal tower by toric wall monodromy. TRACE1163 proves the stronger relative-field exclusion on the common literal coupling. TRACE2217 gives an independent elementary proof from nonzero adjacent crossed minors and distinct adjacent generator gaps, not chronological priority or a stronger relative-field exclusion. TRACE2050 already records the single late-clock Poisson phenomenon; TRACE2226--2227 add multi-channel and quantitative transition results. TRACE1115 has all-clock observability at two physical sites for $\gcd(N,35)=1$; TRACE2236 covers arbitrary proper spectral subsets, all distinct integer clock sets and exact difference-set rank bounds throughout odd $7\nmid N$. No proof conclusion or prior registered state changes. \BgsSource{record/audits/trace2217_priority_and_independent_mechanism_20261229.md}{Complete exact attribution audit.}\par
'''
suffix+='\\endgroup\n'
expected={'base_sha256':h(base),'append_sha256':h(suffix),'render':records}
def verify_receipt(expected):
 historical=json.loads((E/'canonical_render.json').read_text())
 if historical==expected:return
 # Pin the independently replayed serializer-specific AST hashes, with
 # identical source/token counts, literal-token hashes and full TeX hashes.
 assert subprocess.check_output(['pandoc','--version'],text=True).splitlines()[0]=='pandoc 3.1.11.1'
 path=R/'record/audits/dirac_fresh_main_union_20261229/hilbert_ninth_pandoc_3_1_11_1.json'
 assert h(path.read_bytes())=='bd75ee6a0afaa580addc04cb79d46ae4f6dc0600e25bdc6f05c0ba3a6f6f2197'
 alternate=json.loads(path.read_text())
 assert alternate==expected
 assert historical['base_sha256']==alternate['base_sha256'] and historical['append_sha256']==alternate['append_sha256']
 assert len(historical['render'])==len(alternate['render'])
 for a,b in zip(historical['render'],alternate['render']):
  assert all(a.get(k)==b.get(k) for k in set(a)|set(b) if k!='pandoc_math_sha256')
import sys
# The published historical rendering and its byte receipt remain exact.
# The already-merged editorial ERR-144 takes precedence; only the live
# attribution identifier in this unmerged successor is renumbered to ERR-145.
errata=json.loads((R/'record/errata.json').read_text())['entries']
renumber=any(x['id']=='ERR-145' and x['authority']=='record/audits/trace2217_priority_and_independent_mechanism_20261229.md' for x in errata)
live=suffix
if renumber:
 old_label=r'\paragraph*{ERR-144: attribution and independent proof mechanism.}'
 assert live.count(old_label)==1
 live=live.replace(old_label,old_label.replace('ERR-144','ERR-145'))
if '--write' in sys.argv:
 if (E/'canonical_render.json').exists():
  verify_receipt(expected)
 else:
  (E/'canonical_render.json').write_text(json.dumps(expected,ensure_ascii=False,indent=2)+'\n')
 (R/F).write_bytes(live.encode())
else:
 assert (R/F).read_bytes()==live.encode(), 'Canonical full proof section bytes diverged.'
 verify_receipt(expected)
assert len(records)==sum(len(g['proofs']) for g in J.values()) and len(set(v['row'] for v in records))==len(J)
print('exact full-source render PASS',len(records),'proofs')
