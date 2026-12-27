#!/usr/bin/env python3
"""Standalone explicit local integration of reviewed TRACE-1781 after TRACE-1780.

No git commit, push, merge, or artifact publication. Exact immutable reviewed
proof/audit/replay/Lean SHA manifest preflight; local --apply only.
"""
from __future__ import annotations
import argparse, ast, hashlib, json, os, re, subprocess
from pathlib import Path

D = '2026-12-27'
TEX = 'manuscript/unified_sections/fixed_map_frontier.tex'
E = Path('evidence/research/neumann_elementary_abelian_deck_20261227')
M = Path('mathematics/fixed-map')
PRIMARY_SHAS = {'elementary-abelian-deck-circuit-inverse.md': 'ee6dbf9f5b6b75649207ab3852270a43fe2a891d0c469efe2076aa861ec6b7af',
 'audit-elementary-abelian-deck-circuit-inverse.md': '659c625ea1a77566e17cac169d0489da6d5ddad5d29e9a9a8da9bd2ab4418924',
 'audit-elementary-abelian-deck-circuit-inverse-gibbs.md': 'f735eb92fb254234fb07d02d5ca545199e23964864c12cbf58bbf43e97c19d4b',
 'elementary-abelian-deck-source-attribution.md': 'cea8018d4cb326c25372326b4e66082739b33bcd110f266799b8fc510b47f618',
 'ElementaryAbelianDeckCircuitFinite.lean': '0f0d4e16ef89112b8b320dad608420842e316b0e8d604634989605ff519768bd',
 'elementary-abelian-deck-circuit-replay.py': '1972562f92707609fd2e0cdc191baa7d2301010ebd250bcbdcaa4ddb2b6f083d',
 'audit-elementary-abelian-deck-circuit-replay.py': '344887f516d5e1d5733a20c12c4199b2d5ddf08c4cc2041f7bdaf4d967f3e150',
 'audit-elementary-abelian-metric-replay.py': '4200f7decc257da266918f640059f5dc2bbee9c83d45225258ba6a4d4e5f3627'}
SPEC = [('1781',
  'elementary-abelian-deck-circuit-inverse.md',
  'elementary-abelian-deck-circuit-inverse.md',
  'Exact binary relation orbit fibres, anchored linear metric criterion and uniform physical quantum response '
  'inverse for elementary abelian deck signs',
  ['522', '1740', '1770', '1777'],
  'Real orthogonal sign blocks H=F2^d, active set C, K character relation kernel and K_{<=D} span of weight<=D '
  'relations: ideal moment fibre has 2^(dim K-dim K_{<=D}) deck orbits. Cubic full-support and universal sparse '
  'd+1 sharp separating degree already known. Anchored linear ideal inverse requires full relation generation and '
  'each inactive permitted character sum of <=D-1 active characters; explicit constants and necessary local '
  'quadratic inactive obstruction. If inactive character outside active span, actual analytic one-step moment '
  'families all even along that perturbation, so no anchored linear inverse, an explicit stabilizer obstruction. '
  'Given actual uniform signed input one-step law and common bare, exact algebraic comparison gives ideal '
  'identities via qualitative LW; metric small fixed physical tau gives uniform-N linear inverse under stated '
  'amplitude, character and perturbation gates (all wrapped Weyl words controlled). Abstract phase dimension q, '
  'fibre n=N^q, natural Heisenberg m~n: calibrated coefficient Duhamel gives sqrt O(N n^(3/2) eps), additive O(N '
  'n^2 eps), unfolded W1 O(N n eps). No generic invariant-degree novelty, no direct full-adjoint individual-atom '
  'recovery, no rank>d native cover assertion and no Heisenberg-to-pin transfer or pinned limit.',
  ['verify_neumann_elementary_abelian_deck_circuit.py',
   'verify_neumann_elementary_abelian_deck_circuit_independent.py',
   'verify_neumann_elementary_abelian_metric.py'],
  ['ElementaryAbelianDeckCircuitFinite'],
  ['audit-elementary-abelian-deck-circuit-inverse.md',
   'audit-elementary-abelian-deck-circuit-inverse-gibbs.md',
   'elementary-abelian-deck-source-attribution.md'],
  ['EXT-POPESCU-2023'])]
COMPANIONS = []
VERIFIERS = [('elementary-abelian-deck-circuit-replay.py', 'verify_neumann_elementary_abelian_deck_circuit.py'),
 ('audit-elementary-abelian-deck-circuit-replay.py',
  'verify_neumann_elementary_abelian_deck_circuit_independent.py'),
 ('audit-elementary-abelian-metric-replay.py', 'verify_neumann_elementary_abelian_metric.py')]
AUDITS = ['audit-elementary-abelian-deck-circuit-inverse.md',
 'audit-elementary-abelian-deck-circuit-inverse-gibbs.md',
 'elementary-abelian-deck-source-attribution.md']
LEAN = ['ElementaryAbelianDeckCircuitFinite']

GUARD = "if not __debug__:\n    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')\n\n"

def dep(v):
 return v if v.startswith('BGS-') else 'BGS-TRACE-'+v

def digest_bytes(b):
 return hashlib.sha256(b).hexdigest()

def dump(x):
 return json.dumps(x,ensure_ascii=False,indent=2)+'\n'

def canonical_guard(text):
 """Normalize exactly one fail-closed guard before any ordinary imports."""
 tree=ast.parse(text)
 lines=text.splitlines(keepends=True)
 guards=[n for n in tree.body if isinstance(n,ast.If) and ast.unparse(n.test)=='not __debug__']
 for n in reversed(guards):
  if n.orelse or not all(isinstance(z,ast.Raise) for z in n.body):
   raise RuntimeError('Unrecognized pre-existing assertion guard; review manually')
  del lines[n.lineno-1:n.end_lineno]
 text=''.join(lines)
 tree=ast.parse(text)
 if not ast.get_docstring(tree):
  # Preserve an existing shebang / coding declaration at the top.
  lines=text.splitlines(keepends=True)
  cut=0
  while cut<min(2,len(lines)) and (lines[cut].startswith('#!') or 'coding:' in lines[cut]):
   cut+=1
  lines.insert(cut,'"""Finite exact or numerical scoped verification, not the analytic theorem."""\n')
  text=''.join(lines);tree=ast.parse(text)
 assert ast.get_docstring(tree)
 cut=tree.body[0].end_lineno
 for n in tree.body[1:]:
  if isinstance(n,ast.ImportFrom) and n.module=='__future__':cut=n.end_lineno
  else:break
 lines=text.splitlines(keepends=True)
 out=''.join(lines[:cut])+GUARD+''.join(lines[cut:])
 ast.parse(out)
 return out.rstrip()+'\n'

def header(text,cid,comp=None):
 lines=text.splitlines(keepends=True)
 assert lines and lines[0].startswith('# ')
 label=('**Registry:** BGS-TRACE-'+cid+'. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.' if not comp else
        '**Companion to BGS-TRACE-'+cid+'.** '+comp)
 return lines[0]+'\n'+label+'\n'+''.join(lines[1:]).rstrip()+'\n'

def latex(text,key,pandoc):
 raw=subprocess.check_output([pandoc,'-f','markdown+tex_math_single_backslash','-t','latex','--wrap=none'],input=text,text=True)
 # Namespace all internal generated headings/anchors, not external URLs.
 anchors=set(re.findall(r'\\(?:label|hypertarget)\{([^}]+)\}',raw))
 pref='bgs-'+key+'-'
 raw=re.sub(r'\\(label|hypertarget|hyperlink|ref|eqref|autoref)\{([^}]+)\}',lambda m:'\\'+m.group(1)+'{'+(pref+m.group(2) if m.group(2) in anchors else m.group(2))+'}',raw)
 mapping={'≤':r'\ensuremath{\le}','≥':r'\ensuremath{\ge}','→':r'\ensuremath{\to}','∞':r'\ensuremath{\infty}','−':r'\ensuremath{-}','β':r'\ensuremath{\beta}','τ':r'\ensuremath{\tau}','⊗':r'\ensuremath{\otimes}','≪':r'\ensuremath{\ll}','≈':r'\ensuremath{\approx}','∼':r'\ensuremath{\sim}','∑':r'\ensuremath{\sum}','∈':r'\ensuremath{\in}','≠':r'\ensuremath{\ne}','σ':r'\ensuremath{\sigma}','λ':r'\ensuremath{\lambda}','ρ':r'\ensuremath{\rho}','∎':r'\ensuremath{\square}','±':r'\ensuremath{\pm}','×':r'\ensuremath{\times}','η':r'\ensuremath{\eta}','μ':r'\ensuremath{\mu}','π':r'\ensuremath{\pi}','φ':r'\ensuremath{\phi}','ζ':r'\ensuremath{\zeta}','ω':r'\ensuremath{\omega}','ε':r'\ensuremath{\varepsilon}','₂':r'\ensuremath{{}_2}','²':r'\ensuremath{{}^2}','κ':r'\ensuremath{\kappa}','ℓ':r'\ensuremath{\ell}','δ':r'\ensuremath{\delta}','θ':r'\ensuremath{\theta}','α':r'\ensuremath{\alpha}','≳':r'\ensuremath{\gtrsim}','≲':r'\ensuremath{\lesssim}'}
 mapping.update({'χ':r'\ensuremath{\chi}','Δ':r'\ensuremath{\Delta}','Λ':r'\ensuremath{\Lambda}','Σ':r'\ensuremath{\sum}','Γ':r'\ensuremath{\Gamma}','ν':r'\ensuremath{\nu}','ψ':r'\ensuremath{\psi}','·':r'\ensuremath{\cdot}','′':r'\ensuremath{\prime}','₀':r'\ensuremath{{}_0}','₁':r'\ensuremath{{}_1}','₃':r'\ensuremath{{}_3}','₄':r'\ensuremath{{}_4}','¹':r'\ensuremath{{}^1}','³':r'\ensuremath{{}^3}','∤':r'\ensuremath{\nmid}','≡':r'\ensuremath{\equiv}','⋯':r'\ensuremath{\cdots}','∏':r'\ensuremath{\prod}','⊂':r'\ensuremath{\subset}','∩':r'\ensuremath{\cap}','∪':r'\ensuremath{\cup}','∉':r'\ensuremath{\notin}','√':r'\ensuremath{\surd}'})
 mapping.update({'ξ':r'\ensuremath{\xi}','≫':r'\ensuremath{\gg}','…':r'\ldots','⊥':r'\ensuremath{\perp}','↦':r'\ensuremath{\mapsto}','†':r'\ensuremath{\dagger}','⁴':r'\ensuremath{{}^4}'})
 # Render code-display notation with readable ASCII, not raw TeX control
 # sequences inside a verbatim environment. Preserve mathematical text/macros.
 ascii_symbols=dict(zip('≤≥→∞−βτ⊗≪≈∼∑∈≠σλρ∎±×ημπφζωε₂²κℓδθα≳≲χΔΛΣΓνψ·′₀₁₃₄¹³∤≡⋯∏⊂∩∪∉√','<= >= -> infinity - beta tau tensor << approx ~ sum in != sigma lambda rho QED +/- x eta mu pi phi zeta omega eps _2 ^2 kappa ell delta theta alpha >=~ <=~ chi Delta Lambda sum Gamma nu psi * prime _0 _1 _3 _4 ^1 ^3 does-not-divide equiv ... prod subset intersect union not-in sqrt'.split()))
 ascii_symbols.update({'ξ':'xi','≫':'>>','…':'...','⊥':'perp','↦':'|->','†':'dagger','⁴':'^4','⁻':'^-','§':'Sec. ','–':'--'})
 def convert_segment(seg):
  if seg.startswith(r'\begin{verbatim}'):
   seg=seg.replace('Ĥ','Hhat').replace('⁻¹','^-1')
   for u,t in ascii_symbols.items():seg=seg.replace(u,t)
   return seg
  # The only combining macron in the reviewed proof is the residue of u.
  seg=seg.replace('ū',r'\ensuremath{\bar u}').replace('Ĥ',r'\ensuremath{\widehat H}').replace('⁻¹',r'\ensuremath{{}^{-1}}').replace('⁻',r'\ensuremath{{}^{-}}')
  for u,t in mapping.items():seg=seg.replace(u,t)
  return seg
 raw=''.join(convert_segment(seg) for seg in re.split(r'(\\begin\{verbatim\}.*?\\end\{verbatim\})',raw,flags=re.S))
 # Exact reviewed prose math-delimiter repairs in native proof renderings.
 raw=raw.replace('t\\_0=N and t\\_\\{-m\\}=\\bar t\\_m','\\(t_0=N\\) and \\(t_{-m}=\\bar t_m\\)')
 raw=raw.replace('2(\\bar u\\_j\\ensuremath{-}\\bar u\\_l)=0','\\(2(\\bar u_j-\\bar u_l)=0\\)')
 raw=raw.replace('a fixed r\\_\\tau with','a fixed \\(r_\\tau\\) with')
 raw=raw.replace('matrices A\\_t(x), V\\_x\\^{}\\{\\pm1\\}, M\\_N\\^{}\\{\\pm1\\}','matrices \\(A_t(x), V_x^{\\pm1}, M_N^{\\pm1}\\)')
 raw=raw.replace('\\texttt{half-character-deck-rigidity.md}','\\nolinkurl{half-character-deck-rigidity.md}')
 raw=raw.replace('\\texttt{unshadowed-odd-winding-operator-obstruction.md}','\\nolinkurl{unshadowed-odd-winding-operator-obstruction.md}')
 raw=raw.replace('\\texttt{arbitrary-word-block-signed-union.md}','\\nolinkurl{arbitrary-word-block-signed-union.md}')
 def move_inner_tag(m):
  content=m.group(2);tags=re.findall(r'\\tag\{[^}]+\}',content)
  if not tags:return m.group(0)
  assert len(tags)==1
  return '\\begin{'+m.group(1)+'}'+content.replace(tags[0],'').rstrip()+'\n \\end{'+m.group(1)+'}'+tags[0]
 raw=re.sub(r'\\begin\{(split|aligned|alignedat|gathered|array)\}(.*?)\\end\{\1\}',move_inner_tag,raw,flags=re.S)
 raw=raw.replace('\\textbar D\\_m\\textbar=\\ensuremath{\\lambda}\\textsuperscript{m+\\ensuremath{\\lambda}}\\{-m\\}\\ensuremath{-}2','\\(|D_m|=\\lambda^m+\\lambda^{-m}-2\\)')
 raw=raw.replace('R\\_0=D\\_m\\B','\\(R_0=D_m\\setminus B\\)')
 raw=raw.replace('Cm(\\ensuremath{\\lambda}\\textsuperscript{\\{-B\\_0\\}+\\ensuremath{\\Delta}}-1/2)','\\(Cm(\\lambda^{-B_0}+\\Delta^{-1/2})\\)')
 raw=raw.replace('{[}2\\textsuperscript{j,2}\\{j+1\\})','\\([2^j,2^{j+1})\\)')
 raw=raw.replace('Cm \\ensuremath{\\sum}\\_j Q\\_j\\ensuremath{{}^3}(\\ensuremath{\\lambda}\\textsuperscript{\\{-H\\_j\\}+\\ensuremath{\\Delta}}-1/2)','\\(Cm\\sum_j Q_j^3(\\lambda^{-H_j}+\\Delta^{-1/2})\\)')
 raw=raw.replace('poly(m) exp(O(m/log\\ensuremath{{}^2}N))\\ensuremath{\\Delta}\\textsuperscript{-1/2=o(N}-D)','\\(\\operatorname{poly}(m)\\exp(O(m/\\log^2 N))\\Delta^{-1/2}=o(N^{-D})\\)')
 raw=raw.replace('(8R\\_qr)\\textsuperscript{8\\ensuremath{\\cdot}8}(-B\\_0length/3)','\\((8R_{qr})^8\\,8^{-B_0\\mathrm{length}/3}\\)')
 raw=raw.replace('Then U(B\\_0\\ensuremath{\\cup}S)','Then \\(U\\setminus(B_0\\cup S)\\)')
 raw=raw.replace('\\textbar D\\_m\\B\\textbar','\\(|D_m\\setminus B|\\)')
 raw=raw.replace('U\\B\\_0','\\(U\\setminus B_0\\)')
 raw=raw.replace('S\\B\\_0','\\(S\\setminus B_0\\)')
 raw=raw.replace('(N\\ensuremath{-}1)(\\ensuremath{\\lambda}\\textsuperscript{-j+\\ensuremath{\\lambda}}-(m\\ensuremath{-}j))/(1\\ensuremath{-}\\ensuremath{\\lambda}\\^{}-m)','\\((N-1)(\\lambda^{-j}+\\lambda^{-(m-j)})/(1-\\lambda^{-m})\\)')
 raw=raw.replace("(8R')\\textsuperscript{8\\ensuremath{\\cdot}8}(-B\\_0length/3)","\\((8R')^8\\,8^{-B_0\\mathrm{length}/3}\\)")
 raw=raw.replace('\\textbar\\textbar H\\_y\\ensuremath{-}Q\\textbar\\textbar\\ensuremath{\\le}\\textbar\\textbar H\\_y\\textsuperscript{(m+1)\\ensuremath{-}Q}(m+1)\\textbar\\textbar+\\textbar\\textbar H\\_y\\textsuperscript{m\\ensuremath{-}Q}m\\textbar\\textbar{}','\\(\\|H_y-Q\\|\\le\\|H_y^{m+1}-Q^{m+1}\\|+\\|H_y^m-Q^m\\|\\)')
 raw=raw.replace('\\boxed{\n \\left|\\sum_{a\\in\\Gamma\\setminus\\{0\\}}\n          B(a)A_\\beta(k,a)\\chi_0(a)\\right|\n \\le C\\|B\\|_{\\mathcal A}N^2\n       [K(H+1)+1]^3 (m+H+1)^{12}\n       \\big(e^{-cH/(\\log N)^2}+m e^{-c_\\tau N}\\big).}','\\boxed{\\begin{gathered}\n \\left|\\sum_{a\\in\\Gamma\\setminus\\{0\\}}\n          B(a)A_\\beta(k,a)\\chi_0(a)\\right|\n \\le C\\|B\\|_{\\mathcal A}N^2\n       [K(H+1)+1]^3 (m+H+1)^{12}\\\\\n       \\qquad\\cdot\\big(e^{-cH/(\\log N)^2}+m e^{-c_\\tau N}\\big).\n\\end{gathered}}')
 raw=raw.replace('V_+^T=U^T,\\quad\n \\|V_+-U\\|_{\\rm op}=O(L/N),\\quad\n \\max_{1\\le m\\le H_N}|q_m(V_+)-q_m(U)|=O(H_N^2L^2/N^2),\\quad\n {\\cal V}_N(V_+)\\ge cL .\n\\tag{4}','\\begin{gathered}\n V_+^T=U^T,\\quad \\|V_+-U\\|_{\\rm op}=O(L/N),\\\\\n \\max_{1\\le m\\le H_N}|q_m(V_+)-q_m(U)|=O(H_N^2L^2/N^2),\\quad\n {\\cal V}_N(V_+)\\ge cL .\n\\end{gathered}\n\\tag{4}')
 return '\n\\begingroup\n\\setlength{\\emergencystretch}{6em}\n'+raw.rstrip()+'\n\\endgroup\n'

def verify_readonly_graph(root):
 """Check exact frozen base and proposed attachment deltas without writes."""
 root=root.resolve()
 def load(p): return json.loads((root/p).read_text())
 r=load('record/claims.json'); old=r['claims']; by={x['id']:x for x in old}
 required={f'BGS-TRACE-{k}' for k in range(1778,1781)}
 assert len(by)==len(old) and required<=by.keys()
 ids={'BGS-TRACE-'+s[0] for s in SPEC}
 assert not ids.intersection(by)
 new=[dict(id='BGS-TRACE-'+s[0],dependencies=list(map(dep,s[4])),external_dependencies=s[9]) for s in SPEC]
 assert all(set(c['dependencies'])<=set(by)|ids for c in new)
 pointer=load('literature/metadata_audit.json'); prior=pointer['cache']
 assert prior.endswith('registry_metadata_20261227_trace1780.json'),prior
 cache=load(prior); ext=load('literature/external_dependencies.json')
 active={x['id']:x for x in ext['dependencies']}; records={x['id']:x for x in cache['records']}
 assert set(active)==set(records)
 fields=('title','authors','identifier','pinned_version','locator','dependency_role','mapping','project_sources','additional_uses')
 impact=[]
 for rid,rec in records.items():
  for field in fields: assert active[rid].get(field)==rec['accepted_registry_fields'].get(field),(rid,field)
  direct={c['id'] for c in old+new if rid in c.get('external_dependencies',[])}
  closure=set(direct)
  while True:
   delta={c['id'] for c in old+new if closure.intersection(c.get('dependencies',[]))}-closure
   if not delta: break
   closure.update(delta)
  tr=closure-direct;od=set(rec['direct_claim_dependencies']);ot=set(rec['transitive_claim_dependencies'])
  assert not od-direct and not ot-tr and tr-ot<=ids,(rid,od-direct,ot-tr,tr-ot)
  assert direct-od==({'BGS-TRACE-1781'} if rid=='EXT-POPESCU-2023' else set()),(rid,direct-od)
  if direct!=od or tr!=ot:impact.append((rid,sorted(direct-od),sorted(tr-ot)))
 print('Frozen base verified;',len(impact),'external attachment deltas; no removals or changed source contracts.')
 print(json.dumps(impact,ensure_ascii=False))

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--root',type=Path)
 ap.add_argument('--draft-dir',type=Path,default=Path(__file__).parent)
 ap.add_argument('--pandoc',default='pandoc')
 ap.add_argument('--apply',action='store_true',help='write only the specified local working tree')
 ap.add_argument('--no-render',action='store_true',help='skip renderers explicitly; not recommended')
 a=ap.parse_args();w=a.draft_dir.resolve()
 for f,h in PRIMARY_SHAS.items():
  if digest_bytes((w/f).read_bytes())!=h:raise RuntimeError('Reviewed source hash changed: '+f)
 for f,new in VERIFIERS:
  assert (w/f).is_file()
 for f in LEAN:assert (w/(f+'.lean')).is_file()
 for f in AUDITS:assert (w/f).is_file()
 if not a.apply:
  print('REVIEWED DRAFT PLAN ONLY, no repository writes')
  for s in SPEC:print('TRACE-'+s[0],s[3])
  print('All proof and audit input hashes match; verifier and Lean inputs exist.')
  if a.root is not None:verify_readonly_graph(a.root)
  return
 if a.root is None:raise RuntimeError('--apply requires an explicit --root')
 root=a.root.resolve();os.chdir(root)
 if not Path('record/claims.json').is_file():raise RuntimeError('Not a BGS worktree')
 first=subprocess.check_output([a.pandoc,'--version'],text=True).splitlines()[0]
 if first.split()[:2]!=['pandoc','3.12.1']:raise RuntimeError('Use pinned pandoc 3.12.1, found '+first)
 def load(p):return json.loads(Path(p).read_text())
 r=load('record/claims.json');by={x['id']:x for x in r['claims']}
 assert len(by)==len(r['claims'])
 required={f'BGS-TRACE-{k}' for k in range(1778,1781)}
 if not required<=by.keys():raise RuntimeError('Expected TRACE1778–1780 base absent')
 if any('BGS-TRACE-'+s[0] in by for s in SPEC):raise RuntimeError('Integration already present; no overwrite')
 allids=set(by)|{'BGS-TRACE-'+s[0] for s in SPEC}
 for s in SPEC:
  missing=set(map(dep,s[4]))-allids
  if missing:raise RuntimeError(f'Missing dependency for {s[0]}: {missing}')
 # Construct all edits in memory; no repository write before source, dependency and
 # bibliographic checks complete.
 writes={}; newpaths=set(); rows=[]; append_tex=[]
 def addnew(path,text):
  path=str(path)
  if Path(path).exists():raise RuntimeError('Refusing to overwrite new artifact '+path)
  if path in writes:raise RuntimeError('Duplicate staged output '+path)
  writes[path]=text;newpaths.add(path)
 def edit(path,text):writes[str(path)]=text
 ct=[]
 for cid,f,filename,title,deps,bound,vs,ls,auds,extern in SPEC:
  raw=(w/f).read_text()
  text=header(raw,cid)
  p=M/filename;addnew(p,text);ct.append(str(p));append_tex.append((cid,text))
  rows.append(dict(id='BGS-TRACE-'+cid,title=title,ledger_status='PROVED SCOPED ANALYTIC RESULT',source=str(p),
    dependencies=list(map(dep,deps)),dependency_scope='Independent mathematical review of exact scoped inverse or symbolic prime coefficient uniqueness proof. Finite replays and Lean verify only listed constituent finite identities and numerical gates; no literal BGS conclusion.',
    evidence=[str(E/'README.md')]+[str(E/f) for f in auds],verifiers=['computations/verification/'+v for v in vs],
    boundary=bound,state='proved',external_dependencies=extern,formalization=['formalization/Bgs/'+v+'.lean' for v in ls],manuscript=[TEX]))
 for cid,f,filename,comp in COMPANIONS:
  raw=(w/f).read_text()
  text=header(raw,cid,comp)
  p=M/filename;addnew(p,text);ct.append(str(p));append_tex.append((cid+'-companion-'+filename.removesuffix('.md'),text))
 for f in AUDITS:addnew(E/f,(w/f).read_text())
 for f,new in VERIFIERS:addnew(Path('computations/verification')/new,canonical_guard((w/f).read_text()))
 for f in LEAN:addnew(Path('formalization/Bgs')/(f+'.lean'),(w/(f+'.lean')).read_text())
 addnew('literature/elementary_abelian_deck_sources_20261227.md',(w/'elementary-abelian-deck-source-attribution.md').read_text())
 # Contextual citations: all four bibliographic entries and both surfaces are
 # edited together. None is added as an external proof dependency.
 note=(w/'elementary-abelian-deck-source-attribution.md').read_text()
 bibadd=note.split('```bibtex\n',1)[1].split('```',1)[0].strip()
 # Use published journal/PDF author order here; the proof's pinned arXiv
 # landing citation preserves its recorded order as a metadata variant.
 bibadd=bibadd.replace('Perry, Amelia and Niles-Weed, Jonathan','Niles-Weed, Jonathan and Perry, Amelia').replace('Author order follows arXiv v4 consulted','Journal author order; arXiv v4 landing metadata lists Perry first')
 p='literature/references.bib';original=Path(p).read_text()
 keys=('Domokos2017Separating','Domokos2023Monomials','BandeiraEtAl2023Orbits','CahillIversonMixon2024Bilipschitz')
 assert all('{'+k+',' not in original for k in keys)
 edit(p,original.rstrip()+'\n\n'+bibadd+'\n')
 p='manuscript/unified_bibliography.tex';original=Path(p).read_text()
 assert all('\\bibitem{'+k+'}' not in original for k in keys)
 texadd=r"""
\bibitem{Domokos2017Separating}
M.~Domokos, \emph{Degree bound for separating invariants of abelian groups}, Proc. Amer. Math. Soc. 145 (2017), 3695--3708, doi:10.1090/proc/13534; arXiv:1602.06597v1.

\bibitem{Domokos2023Monomials}
M.~Domokos, \emph{Separating monomials for diagonalizable actions}, Bull. London Math. Soc. 55 (2023), 205--223, doi:10.1112/blms.12722; arXiv:2202.07002v3.

\bibitem{BandeiraEtAl2023Orbits}
A.~S.~Bandeira, B.~Blum-Smith, J.~Kileel, J.~Niles-Weed, A.~Perry and A.~S.~Wein, \emph{Estimation under group actions: recovering orbits from invariants}, Appl. Comput. Harmon. Anal. 66 (2023), 236--319, doi:10.1016/j.acha.2023.06.001; arXiv:1712.10163v4.

\bibitem{CahillIversonMixon2024Bilipschitz}
J.~Cahill, J.~W.~Iverson and D.~G.~Mixon, \emph{Towards a bilipschitz invariant theory}, Appl. Comput. Harmon. Anal. 72 (2024), 101669, doi:10.1016/j.acha.2024.101669; arXiv:2305.17241v3.
"""
 assert original.count(r'\end{thebibliography}')==1
 edit(p,original.replace(r'\end{thebibliography}',texadd+r'\end{thebibliography}'))
 p='literature/bibliography.md';original=Path(p).read_text()
 add='\n## Elementary abelian deck sign circuit inverse: prior context\n\nDomokos (2017), [arXiv:1602.06597v1](https://arxiv.org/abs/1602.06597v1), doi:10.1090/proc/13534, Thms 2.1, 3.10; Domokos (2023), [arXiv:2202.07002v3](https://arxiv.org/abs/2202.07002v3), doi:10.1112/blms.12722, Thm 1.3, Cor 9.2; Bandeira et al. (2023), [arXiv:1712.10163v4](https://arxiv.org/abs/1712.10163v4), doi:10.1016/j.acha.2023.06.001, Thm 4.1 and §4.3.3; Cahill, Iverson and Mixon (2024), [arXiv:2305.17241v3](https://arxiv.org/abs/2305.17241v3), doi:10.1016/j.acha.2024.101669, Thm 21. These prior results contextualize separating monomials, generic bispectrum/list recovery and the stabilizer obstruction, not load-bearing new imported proof identities. See [exact source qualification](elementary_abelian_deck_sources_20261227.md).\n'
 edit(p,original.rstrip()+'\n'+add)

 p='formalization/Bgs.lean';s=Path(p).read_text()
 if any('import Bgs.'+x in s for x in LEAN):raise RuntimeError('Duplicate Lean root import')
 edit(p,s.rstrip()+'\n\n'+''.join('import Bgs.'+x+'\n' for x in LEAN))
 evtext=['# Independent elementary abelian deck relation circuit and physical quantum response inverse, 27 December 2026','',
 'Scoped independent analytic receipts are preserved here, including explicit actual/non-native distinction, exact inequalities and falsification attempts. Finite shared Lean and replay checks precede this integration; exact target-head repository CI, full Lean build and canonical manuscript publication are separate mandatory gates. No external refereeing or claim of literal BGS resolution.','',
 '## Registered proof packages']
 for x in rows:evtext.append(f'- [{x["title"]}](../../../{x["source"]}) — {x["boundary"]}')
 evtext+=['','## Companion full proofs (no duplicate claim)']+[f'- [{x}](../../../{M/x})' for _,_,x,_ in COMPANIONS]
 evtext+=['','## Audited original immutable input hashes']+[f'- {name}: SHA-256 {sha}' for name,sha in PRIMARY_SHAS.items()]
 evtext+=['','## Replay commands (from the integrated repository root)']+[f'- OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python computations/verification/{v}' for _,v in VERIFIERS]
 evtext+=['','Finite kernels: cd formalization && lake build (mandatory final build, not a fully formalized analytic proof). No inference of actual pinned Sine2 or canonical 8/3.']
 addnew(E/'README.md','\n'.join(evtext)+'\n')
 # Full proof text, including corroborating companions, appended once to the
 # hand-edited canonical TeX source. Never regenerate earlier TeX chapters.
 s=Path(TEX).read_text()
 for key,text in append_tex:s+=latex(text,key,a.pandoc)
 edit(TEX,s)
 # Preserve all claim records and historic amendments, append only reviewed rows.
 r['updated']=D;r['claims'].extend(rows);edit('record/claims.json',dump(r))
 epoch=load('record/claim_integration_epochs.json')
 for x in rows:
  h=digest_bytes(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
  epoch['after_wave3'].append(dict(id=x['id'],state=x['state'],source=x['source'],
   disposition=f'{D}: explicitly reviewed follow-on claim; registry ledger status: {x["ledger_status"]}. Exact scope/boundary: {x["boundary"]} Dependency scope: {x["dependency_scope"]} Active claim row SHA-256 at admission: {h}. Mandatory exact-head checks remain separate.',
   review=str(E/'README.md')))
 edit('record/claim_integration_epochs.json',dump(epoch))
 inv=load('record/claim_verification_inventory.json')
 raw=writes['record/claims.json'].encode()
 inv['source_blob_sha']=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
 inv['last_reconciled']=D
 for x in rows:
  y={k:x[k] for k in ['id','title','state','ledger_status','boundary','evidence','verifiers','formalization']}
  y.update(receipt_counts={k:len(x[k]) for k in ['evidence','verifiers','formalization']},
   methods=['analytic_proof','exact_identity','independent_review','lean_formalization','finite_control','float_numerics'],
   unevidenced=False,spof='unformalized_analytic_chain',
   other_weaknesses=['scoped_not_full_bgs','partial_lean_finite_steps_only'],
   risk_reassessment='SCOPED_DECEMBER_REVIEW')
  inv['claims'].append(y)
 edit('record/claim_verification_inventory.json',dump(inv))
 topics=load('record/mathematics_topics.json');topics['updated']=D
 if set(ct)&set(topics['topics']['fixed-map']):raise RuntimeError('Duplicate topical source')
 topics['topics']['fixed-map'].extend(ct);edit('record/mathematics_topics.json',dump(topics))
 p='record/claim_ledger.md';s=Path(p).read_text()
 assert s.startswith('# Claim ledger\n')
 addition='\n## 27 December 2026 — elementary abelian deck relation circuit and physical quantum response inverse\n\n'+''.join(f'- **{x["id"]} (proved within the stated scope):** [{x["title"]}](../{x["source"]}). {x["boundary"]}\n' for x in rows)+f'\n[Independent reviews and exact finite kernels](../{E}/README.md). BGS-TRACE-005 and BGS-BGS-001 remain OPEN.\n'
 edit(p,s.replace('# Claim ledger\n','# Claim ledger\n'+addition,1))
 snippets={'RESEARCH.md': '**Elementary abelian deck circuit inverse:** TRACE-1781 gives exact ideal orbit fibre count and '
                'a sharp anchored linear criterion, with a true uniform physical-time complete quantum moment '
                'response inverse in a specified abstract sign mixture. Known invariant theory is credited; no '
                'new native deck or pinned limit inferred.',
 'mathematics/results.md': '[TRACE-1781](fixed-map/elementary-abelian-deck-circuit-inverse.md) gives exact binary '
                           'relation orbit fibre count, sharp support-dependent ideal separation/anchored '
                           'Lipschitz criterion, and dimension-uniform small fixed physical complete operator '
                           'moment inversion conditional on the actual sign mixture. No literal BGS law.',
 'mathematics/open_questions.md': '**Abstract sign mixture versus native dynamics:** TRACE-1781 requires supplied '
                                  'complete one-step data, not inferred from Heisenberg conditional estimates. '
                                  'The actual native rank-two cover already has its stronger specific '
                                  'cubic/singleton witnesses; no additional native d>2 deck structure is '
                                  'asserted.',
 'formalization/README.md': '[ElementaryAbelianDeckCircuitFinite](Bgs/ElementaryAbelianDeckCircuitFinite.lean) '
                            'checks exact finite relation/sign/orbit-type arithmetic controls in ranks 2–4; no '
                            'full formalization of the general analytic proof.'}
 for p,snip in snippets.items():
  s=Path(p).read_text();n=s.find('\n');edit(p,s[:n+1]+'\n'+snip+'\n\n'+s[n+1:])

 # No new external source identity, edition, theorem, or changed historical
 # contract. Existing Popescu LW Theorem 3.2 and Corollary 3.2,  are used directly with the narrowly scoped
 # independent application review. Existing mapping fields and exemptions
 # untouched; follow the already reviewed graph-only admission convention.
 ex=load('literature/external_dependencies.json')
 pointer=load('literature/metadata_audit.json');prior=pointer['cache'];cache=load(prior)
 if not prior.endswith('registry_metadata_20261227_trace1780.json'):raise RuntimeError('Expected exact TRACE1780 metadata base; rebase/review this script if later metadata changed')
 records={z['id']:z for z in cache['records']};active={z['id']:z for z in ex['dependencies']}
 assert set(records)==set(active)
 fields=('title','authors','identifier','pinned_version','locator','dependency_role','mapping','project_sources','additional_uses')
 for k in active:
  for field in fields:assert active[k].get(field)==records[k]['accepted_registry_fields'].get(field),(k,field)
 populations={'EXT-POPESCU-2023':{'BGS-TRACE-1781'}}
 assert 'Theorem 3.2' in active['EXT-POPESCU-2023']['locator'] and 'Corollary 3.2' in active['EXT-POPESCU-2023']['locator']
 scopes={'EXT-POPESCU-2023':'Already pinned v2 Theorem 3.2 and Corollary 3.2: equality of complete finite algebraic-frequency adjoint moment families for a general elementary abelian finite signed input mixture at common nonzero algebraic dimensionless coupling implies entire analytic identity after collecting frequencies; ideal tensors follow by centered commutator injection. No numerical differentiation or quantitative transcendence. Reviews: audit-elementary-abelian-deck-circuit-inverse.md, audit-elementary-abelian-deck-circuit-inverse-gibbs.md.'}
 for k,description in scopes.items():
  field='application_review' if 'application_review' in records[k] else 'applicability_boundary'
  assert isinstance(records[k].get(field),str),(k,field)
  records[k][field]+=' 2026-12-27 scoped follow-on reviewed application: '+description
 allowed={x['id'] for x in rows};lines=['# Explicit reviewed graph/application impact, TRACE-1781','',
  f'Prior immutable cache: {prior}. No new external identity or historical source contract edited. Exact direct applications:']+[f'- {k}: {v}' for k,v in scopes.items()]+['','## Exact scoped new claims']+[f'- {x["id"]}: {x["source"]}; prerequisites {", ".join(x["dependencies"])}. {x["boundary"]}' for x in rows]+['','## Exact graph impact']
 changed=0
 for rec in cache['records']:
  direct={c['id'] for c in r['claims'] if rec['id'] in c.get('external_dependencies',[])}
  closure=set(direct)
  while True:
   new={c['id'] for c in r['claims'] if closure.intersection(c.get('dependencies',[]))}-closure
   if not new:break
   closure.update(new)
  tr=closure-direct;od=set(rec['direct_claim_dependencies']);ot=set(rec['transitive_claim_dependencies'])
  expected_direct=populations.get(rec['id'],set())
  assert direct-od==expected_direct and not od-direct,(rec['id'],direct-od,od-direct)
  assert not ot-tr and tr-ot<=allowed,(rec['id'],tr-ot,ot-tr)
  if direct!=od or tr!=ot:
   changed+=1;lines.append(f'- {rec["id"]}: direct additions {", ".join(sorted(direct-od)) or "none"}; transitive additions {", ".join(sorted(tr-ot)) or "none"}; no removals.')
   rec['direct_claim_dependencies']=sorted(direct);rec['transitive_claim_dependencies']=sorted(tr)
 lines+=['',f'Exact changed attachment entries: {changed}. Prior cache and source observations preserved. No new epoch identity, source contract or blanket admission changed.']
 report=Path('record/audits/metadata_cache_refresh_20261227_trace1781/report.md')
 cacheout=Path('evidence/source_metadata/registry_metadata_20261227_trace1781.json')
 cache['previous_review']=cache.get('current_review');cache['current_review']=str(report);cache['checked_on']=D
 cache['scope']='Reviewed TRACE-1781 graph/application update to already pinned Popescu; no new identity, immutable source observations/contract retained.'
 cachetext=dump(cache);addnew(report,'\n'.join(lines)+'\n');addnew(cacheout,cachetext)
 digest=cacheout.with_suffix('.sha256');addnew(digest,digest_bytes(cachetext.encode())+'  '+cacheout.name+'\n')
 pointer.update(cache=str(cacheout),digest=str(digest),review=str(report));edit('literature/metadata_audit.json',dump(pointer))

 # Commit nothing. Local operator controls final application; check renderer
 # outputs and mandatory CI separately.
 for p,s in writes.items():
  q=Path(p);q.parent.mkdir(parents=True,exist_ok=True);q.write_text(s,encoding='utf-8')
 if not a.no_render:
  for script in ('render_bibliography.py','render_claim_registry.py','render_errata.py','render_research_views.py','render_status.py','render_results.py','render_manuscript_scope.py','render_appendix_a.py'):
   subprocess.run(['python3',str(Path('computations/maintenance')/script)],check=True)
 print(f'Integrated exactly {len(rows)} scoped rows, {len(writes)} directly edited files, {changed} metadata impact entries. No commit/push/merge.')
 print('Run registry, metadata --self-test, historic Wave2/Wave3/negative controls, finite replay, full Lean, strict manuscript build and independent exact CI.')

if __name__=='__main__':
 main()
