#!/usr/bin/env python3
"""Exact local-only integration of scoped independently reviewed research packet.
NEW LOCAL PROTOCOL V2: original remains immutable; a new pinned literal renderer
must reproduce the released #558 TeX exactly. Requires a separate frozen manifest
and exact approved 1814 base ancestry. No git
commit, merge, push or artifact publication. --apply is explicit and opt-in."""
from __future__ import annotations
import argparse, importlib.util, hashlib, json, os, re, subprocess, sys, tempfile
sys.dont_write_bytecode=True
from pathlib import Path
if not __debug__: raise RuntimeError('Integration requires assertions; do not use -O/-OO.')
D='2026-12-27'; TEX='manuscript/unified_sections/fixed_map_frontier.tex'; M=Path('mathematics/fixed-map'); E=Path('evidence/research/neumann_fixed_physical_monitor_and_gibbs_20261227')
RENDERER='neumann_integrate_native_followup_1778_1781_a359_base.py'; RENDERER_SHA='0119fa0feaadf68138363bb0b2c838cb37cef21fa9ee76cbc310a9be1d9a91c3'
def sha(x):return hashlib.sha256(x).hexdigest()
def dump(x):return json.dumps(x,ensure_ascii=False,indent=2)+'\n'
def load(p):return json.loads(Path(p).read_text())
def dep(i):return i if i.startswith('BGS-') else 'BGS-TRACE-'+i
def render_latex(old,raw,key,pandoc):
 # Display-only: raw source's math delimiters are respected. Disable optional
 # Pandoc superscript/subscript/footnote syntax via pinned local wrapper.
 raw=raw.replace('$ (1-r)^2+4r\\sin^2(\\pi x/N)$',r'\((1-r)^2+4r\sin^2(\pi x/N)\)')
 # Exact render-only line break for the long independent endpoint-clock formula.
 raw=raw.replace('quantum analog S_{a,b}=U_N^{a_1}⊗U_N^{a_2}⊗overline{U_N^{b_1}}⊗overline{U_N^{b_2}}.',
      'quantum analog\n\n\\[S_{a,b}=U_N^{a_1}\\otimes U_N^{a_2}\\otimes\\overline{U_N^{b_1}}\\otimes\\overline{U_N^{b_2}}.\\]\n\n')
 # Exact line break and combining-hat repair for new companions.
 raw=raw.replace('≤C_D δ,\n  ||(R_l−I)M_j||','≤C_D δ,\n\n  ||(R_l−I)M_j||')
 raw=raw.replace('Ŷ',r'\(\widehat Y\)')
 # Exact rendering repairs for this batch's plain-text formula syntax.
 # Delimit mathematical interval-evaluation strings before Markdown can read
 # them as hyperlinks; preserve every symbol of the independently audited proof.
 raw=raw.replace(r'f_j(y)=−log m(C|\mathcal F∨P_{past,j})(y)',r'\(f_j(y)=-\log m(C\mid\mathcal F\vee P_{past,j})(y)\)')
 raw=raw.replace(r'H_m(P^[0,n−1]|\mathcal F)',r'\(H_m(P^{[0,n-1]}\mid\mathcal F)\)')
 raw=raw.replace(r'P_{past,∞}∨\mathcal F',r'\(P_{past,\infty}\vee\mathcal F\)')
 raw=raw.replace('−log κ_{s(y)}(P^[-n,n](y))',r'\(-\log\kappa_{s(y)}(P^{[-n,n]}(y))\)')
 raw=raw.replace('κ_{s(y)}(P^[-n_N,n_N](y))≤exp[−(2n_N+1)(h_rel−η)]',r'\(\kappa_{s(y)}(P^{[-n_N,n_N]}(y))\le\exp[-(2n_N+1)(h_{rel}-\eta)]\)')
 raw=raw.replace('J_good=1_[0,1](B)',r'\(J_{good}=1_{[0,1]}(B)\)')
 raw=raw.replace('G=1_[0,N^-γ_*](L_{2h})',r'\(G=1_{[0,N^{-\gamma_*}]}(L_{2h})\)')
 raw=raw.replace('  V_{h\'}(x+a/N)=e_N(P_{m,h}(a)) W_Ja V_h(x) W_Ja*,\n  P_{m,h}(a)=[σ((R^m+I)a,h)−σ(R^m a,a)]/2.                        (4)',r'''\[\begin{aligned}
 V_{h'}(x+a/N)&=e_N(P_{m,h}(a)) W_{Ja} V_h(x) W_{Ja}^*,\\
 P_{m,h}(a)&=[\sigma((R^m+I)a,h)-\sigma(R^ma,a)]/2.
\end{aligned}\tag{4}\]''')
 raw=raw.replace('S_{a,b}=U_N^{a1}⊗U_N^{a2}⊗overline{U_N^{b1}}⊗overline{U_N^{b2}},', '\n\n'+r'\[S_{a,b}=U_N^{a_1}\otimes U_N^{a_2}\otimes\overline{U_N^{b_1}}\otimes\overline{U_N^{b_2}}.\]'+'\n\n')
 raw=raw.replace('hence tr((I_E−(A^{2H})*A^{2H}) Ω^c) ≤2 (E||x||²)^{1/2}(E||A^{2H}x−Q^{2H}x||²)^{1/2}, inverse-power small.',r'''hence

\[\begin{aligned}
\operatorname{tr}((I_E-(A^{2H})^*A^{2H})\Omega^c)
 &\le 2(\mathbb E\|x\|^2)^{1/2}\\
 &\qquad\cdot(\mathbb E\|A^{2H}x-Q^{2H}x\|^2)^{1/2},
\end{aligned}\]

inverse-power small.''')
 raw=raw.replace('signed nonlinear total u(Z)=h_map(Z_1)+h_map(Z_2)−h_map(Z_3)−h_map(Z_4) in consistent endpoint order,', 'signed nonlinear total\n\n'+r'\[u(Z)=h_{map}(Z_1)+h_{map}(Z_2)-h_{map}(Z_3)-h_{map}(Z_4)\]'+'\n\nin consistent endpoint order,')
 # Shield plain mathematical underscores and star superscript/subscript in
 # prose from Markdown emphasis parsing; keep true inline/display TeX and
 # backtick code spans untouched. Original raw source remains identical.
 toks=re.split(r'(\\\[.*?\\\]|\\\(.*?\\\)|\$\$.*?\$\$|\$[^$\n]+?\$|`[^`]*`)',raw,flags=re.S)
 for i in range(0,len(toks),2):
  toks[i]=re.sub(r'(?<!\\)_',r'\\_',toks[i])
  # Preserve only actual Markdown emphasis spans with an opening word boundary;
  # plain adjacent adjoint stars (J*U, T* T, q*) are literal, not emphasis.
  pieces=re.split(r'(\*\*[^*\n]+\*\*|(?<![\w*])\*(?![\s*])[^*\n]+?\*(?![\w*]))',toks[i])
  for j in range(0,len(pieces),2):pieces[j]=re.sub(r'(?<!\\)\*',r'\\*',pieces[j])
  toks[i]=''.join(pieces)
  # The only bare TeX accent in new sharp-log proof is inside a plain equation.
  toks[i]=toks[i].replace(r'\widetilde U',r'\(\widetilde U\)')
 raw=''.join(toks)
 s=old.latex(raw,key,pandoc)
 # Plain audited prose uses a bare accent on a Unicode density. Protect the
 # accent-plus-symbol as one math group (outside literal code blocks below).
 s=s.replace(r'\bar\ensuremath{\rho}', r'\ensuremath{\bar\rho}')
 extras={'↓':r'\ensuremath{\downarrow}','⇒':r'\ensuremath{\Rightarrow}','Ψ':r'\ensuremath{\Psi}','Π':r'\ensuremath{\Pi}','∘':r'\ensuremath{\circ}','⟂':r'\ensuremath{\perp}','⋃':r'\ensuremath{\bigcup}','γ':r'\ensuremath{\gamma}','Ω':r'\ensuremath{\Omega}','∫':r'\ensuremath{\int}','ι':r'\ensuremath{\iota}','ℓ':r'\ensuremath{\ell}','⋮':r'\ensuremath{\vdots}','⋆':r'\ensuremath{\star}','ℝ':r'\ensuremath{\mathbb R}','ℂ':r'\ensuremath{\mathbb C}','ℤ':r'\ensuremath{\mathbb Z}','∥':r'\ensuremath{\|}','≍':r'\ensuremath{\asymp}','⊕':r'\ensuremath{\oplus}','ℋ':r'\ensuremath{\mathcal H}','ℒ':r'\ensuremath{\mathcal L}','Θ':r'\ensuremath{\Theta}','∂':r'\ensuremath{\partial}','∨':r'\ensuremath{\vee}','↔':r'\ensuremath{\leftrightarrow}','│':r'\ensuremath{|}','Ξ':r'\ensuremath{\Xi}','⟨':r'\ensuremath{\langle}','⟩':r'\ensuremath{\rangle}'}
 ascii_extra={'⇒':'=>','γ':'gamma','Ψ':'Psi','Π':'Pi','∘':' o ','⟂':'perp','⋃':'union','∫':'int','ι':'iota','⋮':'...','⋆':'*','ℝ':'R','ℂ':'C','ℤ':'Z','∥':'||','≍':'asymp','⊕':'plus','ℋ':'H','ℒ':'L','Θ':'Theta','∂':'partial','∨':'or','↔':'<->','│':'|','Ξ':'Xi','⟨':'<','⟩':'>','Ω':'Omega','ℓ':'ell','↓':'down' }
 parts=re.split(r'(\\begin\{verbatim\}.*?\\end\{verbatim\})',s,flags=re.S)
 for i,chunk in enumerate(parts):
  if i%2:
   for u,t in ascii_extra.items():chunk=chunk.replace(u,t)
   chunk=chunk.replace(r'\_','_').replace(r'\*','*')
  else:
   for u,tex in extras.items():chunk=chunk.replace(u,tex)
   chunk=re.sub(r'([a-f0-9]{64})',r'\\nolinkurl{\1}',chunk)
   chunk=re.sub(r'\\texttt\{([A-Za-z0-9_\\/.-]+\.md)\}',lambda q:'\\nolinkurl{'+q.group(1).replace(r'\_','_')+'}',chunk)
  parts[i]=chunk
 s=''.join(parts)
 return s
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--root',required=True,type=Path);ap.add_argument('--inputs',required=True,type=Path);ap.add_argument('--scratch',required=True,type=Path);ap.add_argument('--manifest',required=True,type=Path);ap.add_argument('--pandoc',required=True);ap.add_argument('--apply',action='store_true');a=ap.parse_args()
 manifest=a.manifest.resolve();w=a.inputs.resolve();v=load(manifest);spec=v['claims'];ids={dep(x['id']) for x in spec};assert len(ids)==len(spec) and sorted(int(x['id']) for x in spec)==list(range(1815,1822))
 BASE=v['base_commit'];TREE=v['base_tree'];OLD_CACHE=v['old_cache'];assert re.fullmatch(r'[0-9a-f]{40}',BASE) and re.fullmatch(r'[0-9a-f]{40}',TREE)
 assert v['base_last_claim']=='BGS-TRACE-1814'
 # Exact source evidence freeze, incl companion as audited original and revised.
 for f,h in v['sha256'].items():assert Path(f).name==f and sha((w/f).read_bytes())==h,f
 for f,h in v['source_fragment_sha256'].items():assert Path(f).name==f and sha((w/f).read_bytes())==h,f
 # Re-defined and independently replayed protocol, NOT the historical wrapper.
 assert sha(manifest.read_bytes()) in ('239ba78fba6bded2d90e240d3f7757a8c50d8bf88c8a4689c4d1d4c4f263a108','d41b9a75f67c5a04ba8b395132c5815ad5e4c7dcb2ac111a4d54f819d030363f'), 'Unexpected manifest bytes'
 assert BASE=='74381ba36121129df0f249ac555951a9ff0726d2' and TREE=='8f4bf1d6f044466ab678170e628d40a0bd079b8c'
 assert sha((w/'fixed-physical-1815-1821-unfrozen-inputs-v2.json').read_bytes())=='38e1ced718384bfc6aa906aab95060fcecef01bdd534dc26772e5451decd1b88'
 assert sha((w/'neumann_integrate_fixed_physical_1815_1821.py').read_bytes())=='1b5f3e841c1d33adc3fbb58f2a55fe0bd8ffcc7f65990f0d67ca660e48668751'
 new_wrapper=Path(a.pandoc).resolve();assert sha(new_wrapper.read_bytes())=='e7f8cadb22aa7fd80e54044d473b72f5a9a3ebfc43f59d8dd6bb04c62e2983b1'
 replay=Path(__file__).resolve().parent/'replay_renderer_profile_v2.py';assert sha(replay.read_bytes())=='e1bfa69dfd1fd1e9f01d89156404269154ed5e11101ef97edad4649558076f50'
 scratch=a.scratch.resolve();assert not scratch.is_relative_to(a.root.resolve());scratch.mkdir(parents=True,exist_ok=True)
 with tempfile.TemporaryDirectory(dir=scratch) as out:
  subprocess.run([sys.executable,'-B',str(replay),'--repo',str(a.root.resolve()),'--inputs',str(w),'--wrapper',str(new_wrapper),'--out',out],check=True)
  assert sha((Path(out)/'renderer-replay.json').read_bytes())=='ef09c52f61fb7572a5da2cac7fdb5da89d555d5007613d74dcb58bfa6cc531ba', 'Historical/candidate proof renderer required'
 a.pandoc=str(new_wrapper)
 rp=w/RENDERER;assert sha(rp.read_bytes())==RENDERER_SHA
 modspec=importlib.util.spec_from_file_location('preserved_integration_renderer',rp);old=importlib.util.module_from_spec(modspec);modspec.loader.exec_module(old)
 assert all(f in v['sha256'] for x in spec for f in [x.get('source_file',x['proof']),*(q['file'] for q in x.get('companions',[])),*x['evidence'],*(q['file'] for q in x['verifiers']),*(q+'.lean' for q in x['lean'])])
 root=a.root.resolve();os.chdir(root)
 def git(*args):return subprocess.check_output(['git',*args]).decode().strip()
 assert git('rev-parse','HEAD')==BASE and git('rev-parse','HEAD^{tree}')==TREE
 assert not git('status','--porcelain=v1'), 'Expected clean isolated worktree'
 assert Path.cwd().name not in {'main','BGS'} or not a.apply, 'Use an explicitly isolated integration checkout'
 assert subprocess.check_output([a.pandoc,'--version'],text=True).splitlines()[0].split()[:2]==['pandoc','3.12.1']
 r=load('record/claims.json'); by={x['id']:x for x in r['claims']};assert len(by)==len(r['claims'])==v['base_claim_count'] and not ids&by.keys() and v['base_last_claim'] in by
 rows=[];writes={};newpaths=set();ct=[];append_tex=[];audits=set();verifiers={};leans=set()
 def edit(p,s):assert str(p) not in writes;writes[str(p)]=s
 def addnew(p,s):assert not Path(p).exists(),p;edit(p,s);newpaths.add(str(p))
 for x in spec:
  cid=x['id'];f=x['proof'];p=M/f;raw=(w/x.get('source_file',f)).read_text();text=old.header(raw,cid);addnew(p,text);ct.append(str(p));append_tex.append((cid,text))
  for z in x.get('companions',[]):
   p2=M/z['dest'];text2=old.header((w/z['file']).read_text(),cid,z['scope']);addnew(p2,text2);ct.append(str(p2));append_tex.append((cid+'-companion-'+Path(z['dest']).stem,text2))
  ds=list(map(dep,x['dependencies']));assert set(ds)<=set(by)|ids
  audits.update(x['evidence']);leans.update(x['lean']);
  for q in x['verifiers']:assert verifiers.setdefault(q['dest'],q['file'])==q['file']
  rows.append(dict(id=dep(cid),title=x['title'],ledger_status='PROVED SCOPED ANALYTIC RESULT',source=str(p),dependencies=ds,dependency_scope='Independent mathematical review of exact scoped analytic result. Finite replays and Lean verify stated constituent finite identities and numerical gates only; mandatory exact-head checks separate. No literal BGS resolution.',evidence=[str(E/'README.md')]+[str(E/f) for f in x['evidence']],verifiers=['computations/verification/'+q['dest'] for q in x['verifiers']],boundary=x['boundary'],state='proved',external_dependencies=x.get('external_dependencies',[]),formalization=['formalization/Bgs/'+q+'.lean' for q in x['lean']],manuscript=[TEX]))
 for f in sorted(audits):addnew(E/f,(w/f).read_text())
 for dest,f in sorted(verifiers.items()):
  q=Path('computations/verification')/dest; content=old.canonical_guard((w/f).read_text())
  if q.exists():assert q.read_text()==content,(q,'preexisting verifier content differs')
  else:addnew(q,content)
 for f in sorted(leans):
  q=Path('formalization/Bgs')/(f+'.lean');content=(w/(f+'.lean')).read_text()
  if q.exists():assert q.read_text()==content,(q,'preexisting Lean content differs')
  else:addnew(q,content)
 for src,dest in v.get('archival_evidence',{}).items():assert src in v['sha256'];addnew(E/dest,(w/src).read_text())
 # Exact existing-source metadata closure. No new external identity or
 # contract modifications; any direct-use addition requires a reviewed entry.
 pointer=load('literature/metadata_audit.json');assert pointer['cache']==OLD_CACHE
 cache=load(OLD_CACHE);ex=load('literature/external_dependencies.json');records={z['id']:z for z in cache['records']};active={z['id']:z for z in ex['dependencies']};assert set(records)==set(active) and len(active)==v['base_external_count']
 fields=('title','authors','identifier','pinned_version','locator','dependency_role','mapping','project_sources','additional_uses');impact=[]
 expected_direct={key:{x['id'] for x in rows if key in x['external_dependencies']} for key in records}
 added={key for key,vals in expected_direct.items() if vals}
 assert added==set(v.get('direct_application_reviews',{})), (added, v.get('direct_application_reviews',{}))
 assert all(set(x['external_dependencies'])<=active.keys() for x in rows)
 for key,description in v.get('direct_application_reviews',{}).items():
  assert isinstance(description,str) and description.strip() and isinstance(records[key].get('application_review'),str)
  records[key]['application_review']+=' 2026-12-27 scoped following applications (no historical contract change): '+description
 for key,rec in records.items():
  for f in fields:assert rec['accepted_registry_fields'].get(f)==active[key].get(f),(key,f)
  direct={q['id'] for q in r['claims']+rows if key in q.get('external_dependencies',[])};closure=set(direct)
  while True:
   delta={q['id'] for q in r['claims']+rows if closure.intersection(q.get('dependencies',[]))}-closure
   if not delta:break
   closure.update(delta)
  tr=closure-direct;od=set(rec['direct_claim_dependencies']);ot=set(rec['transitive_claim_dependencies']);assert direct-od==expected_direct[key] and not od-direct and not ot-tr and tr-ot<=ids,(key,direct-od,ot-tr,tr-ot)
  if direct!=od or tr!=ot:
   impact.append((key,sorted(direct-od),sorted(tr-ot)))
   rec['direct_claim_dependencies']=sorted(direct);rec['transitive_claim_dependencies']=sorted(tr)
 for x in rows:
  q=list(x['dependencies']);seen=set();allrows={**by,**{z['id']:z for z in rows}}
  while q:
   k=q.pop()
   if k not in seen:seen.add(k);q.extend(allrows[k]['dependencies'])
  assert not seen.intersection({'BGS-TRACE-639','BGS-TRACE-641','BGS-TRACE-658'}),(x['id'],seen)
 print('Exact reviewed 1814 base',BASE,'new claims:',len(rows),'metadata attachment deltas:',len(impact),'no contract, unpublished bypass or withdrawn input changes.');print(json.dumps(impact,ensure_ascii=False))
 if not a.apply:return
 assert v.get('freeze_approved') is True, 'Cannot apply unfrozen reviewed manifest'
 # Preserve every previous row, prior proof, erratum and epoch. All proof text
 # included as canonical TeX with only formatter/delimiter repairs afterward.
 p='formalization/Bgs.lean';s=Path(p).read_text();fresh=[q for q in sorted(leans) if 'import Bgs.'+q+'\n' not in s];edit(p,s.rstrip()+'\n\n'+''.join('import Bgs.'+q+'\n' for q in fresh))
 ev=['# Independent scoped scalar-compatible deck, actual hard monitor and conditional Gibbs regularity — 27 December 2026','','Exact audited sources, separate finite replays and partial Lean kernels. No new external theorem identity, no literal fixed-strength Heisenberg pin universality, no BGS-TRACE-005/BGS-BGS-001 resolution. Mandatory target-head repository CI, full Lean build, canonical manuscript publication and source review remain separate.','', '## Registered proof packages']
 for x in rows:ev.append(f'- **{x["id"]}:** [{x["title"]}](../../../{x["source"]}). {x["boundary"]}')
 ev+=['','## Exact source review and finite-gate metadata']+[f'- TRACE-{x["id"]}: '+x.get('gate_scope','See exact independent receipts and reproducible finite/Lean commands below.') for x in spec]
 ev+=['','## Approved author fragment hashes']+[f'- {name}: `{h}`' for name,h in sorted(v['source_fragment_sha256'].items())]
 ev+=['','## Full companions (not duplicate claims)']+[f'- [{z["dest"]}](../../../{M/z["dest"]}): {z["scope"]}' for x in spec for z in x.get('companions',[])]
 ev+=['','## Exact original audited SHA-256 manifest']+[f'- {name}: `{h}`' for name,h in sorted(v['sha256'].items())]
 ev+=['','## Replay commands (repository root)']+[f'- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/{dest}`' for dest in sorted(verifiers)]
 ev+=['','## Scope of formalization','Lean modules below are finite arithmetic/exact identity gates, not full formalizations of analytic homoclinic disintegration, conditional entropy, packet propagation, matrix concentration, pressure-rank law, or spectral laws.','',*['- `'+f+'`' for f in sorted(leans)],'', 'Every source hash is an independently scoped reviewed proof. Main broad two-copy quantitative monitored gap and native zero-twist BGS remain open; these sub-Ehrenfest singular-rank bounds do not extend to polylogarithmic clocks or imply a near-cluster gap.']
 addnew(E/'README.md','\n'.join(ev)+'\n')
 s=Path(TEX).read_text()
 for key,text in append_tex:s+=render_latex(old,text,key,a.pandoc)
 edit(TEX,s)
 r['updated']=D;r['claims'].extend(rows);edit('record/claims.json',dump(r))
 epoch=load('record/claim_integration_epochs.json')
 for x in rows:
  h=sha(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode());epoch['after_wave3'].append(dict(id=x['id'],state=x['state'],source=x['source'],disposition=f'{D}: explicitly reviewed follow-on claim; registry ledger status: {x["ledger_status"]}. Exact scope/boundary: {x["boundary"]} Dependency scope: {x["dependency_scope"]} Active claim row SHA-256 at admission: {h}. Mandatory exact-head checks remain separate.',review=str(E/'README.md')))
 edit('record/claim_integration_epochs.json',dump(epoch))
 inv=load('record/claim_verification_inventory.json');raw=writes['record/claims.json'].encode();inv['source_blob_sha']=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest();inv['last_reconciled']=D
 for x in rows:
  y={k:x[k] for k in ('id','title','state','ledger_status','boundary','evidence','verifiers','formalization')};y.update(receipt_counts={k:len(x[k]) for k in ('evidence','verifiers','formalization')},methods=['analytic_proof','exact_identity','independent_review','lean_formalization','finite_control']+(['float_numerics'] if x['id'] in {'BGS-TRACE-1815','BGS-TRACE-1819','BGS-TRACE-1820'} else []),unevidenced=False,spof='unformalized_analytic_chain',other_weaknesses=['scoped_not_full_bgs','partial_lean_finite_steps_only'],risk_reassessment='SCOPED_DECEMBER_REVIEW');inv['claims'].append(y)
 edit('record/claim_verification_inventory.json',dump(inv))
 topics=load('record/mathematics_topics.json');topics['updated']=D;assert not set(ct)&set(topics['topics']['fixed-map']);topics['topics']['fixed-map'].extend(ct);edit('record/mathematics_topics.json',dump(topics))
 p='record/claim_ledger.md';s=Path(p).read_text();assert s.startswith('# Claim ledger\n');addition='\n## 27 December 2026 — reviewed native fixed-physical hard monitor and Gibbs conditional laws\n\n'+''.join(f'- **{x["id"]} (proved within the stated scope):** [{x["title"]}](../{x["source"]}). {x["boundary"]}\n' for x in rows)+f'\n[Independent reviews and exact finite kernels](../{E}/README.md). BGS-TRACE-005 and BGS-BGS-001 remain OPEN.\n';edit(p,s.replace('# Claim ledger\n','# Claim ledger\n'+addition,1))
 snippets={'RESEARCH.md':'**Fixed-strength scalar symmetries, logarithmic monitor rank and conditional Gibbs regularity:** '+', '.join(x['id'].removeprefix('BGS-') for x in rows)+' establish compatible scalar symmetries, actual logarithmic diffuse quasimodes and near-unit singular-rank law, and uniform conditional Gibbs regularity. No unconditional higher-copy Heisenberg Haar or pinned scalar asymptotic.', 'mathematics/results.md':'; '.join(f'[{x["id"].removeprefix("BGS-")}]({x["source"].removeprefix("mathematics/")}) {x["title"]}' for x in rows)+'. All within stated scopes.', 'mathematics/open_questions.md':'**Still open actual pin:** compatible scalar angular laws and logarithmic monitor singular ranks, even sharp at centered sub-Ehrenfest clocks, together with conditional Gibbs regularity do not furnish the broad two-copy polylog monitored half-gap or evaluate native microscopic law/canonical energy. No transfer from conditional to pinned scalar.', 'formalization/README.md':', '.join(f'[{q}](Bgs/{q}.lean)' for q in sorted(leans))+' are finite arithmetic and exact identity gates only, not full formalizations of analytic results.'}
 for p,snip in snippets.items():s=Path(p).read_text();n=s.find('\n');edit(p,s[:n+1]+'\n'+snip+'\n\n'+s[n+1:])
 last=spec[-1]['id'];report=Path(f'record/audits/metadata_cache_refresh_20261227_trace{last}/report.md');cacheout=Path(f'evidence/source_metadata/registry_metadata_20261227_trace{last}.json')
 lines=['# Explicit reviewed graph impact, TRACE-1815–'+last,'',f'Prior immutable cache: {OLD_CACHE}. No new external identity or source contract changed. Any new direct use is explicitly reviewed; all old attachments and observations preserved.','', '## Exact scoped new claims']+[f'- {x["id"]}: {x["source"]}; prerequisites {", ".join(x["dependencies"])}. {x["boundary"]}' for x in rows]+['','## Exact graph impact']+[f'- {key}: direct additions {", ".join(direct) or "none"}; transitive additions {", ".join(new) or "none"}; no removals.' for key,direct,new in impact]+['',f'Exact changed attachment entries: {len(impact)}. Prior cache and source observations preserved.']
 cache['previous_review']=cache.get('current_review');cache['current_review']=str(report);cache['checked_on']=D;cache['scope']='Reviewed TRACE-1815–'+last+' graph/application update; no new identity, immutable source observations/contract retained.';cachetext=dump(cache);addnew(report,'\n'.join(lines)+'\n');addnew(cacheout,cachetext);digest=cacheout.with_suffix('.sha256');addnew(digest,sha(cachetext.encode())+'  '+cacheout.name+'\n');pointer.update(cache=str(cacheout),digest=str(digest),review=str(report));edit('literature/metadata_audit.json',dump(pointer))
 for p,s in writes.items():q=Path(p);q.parent.mkdir(parents=True,exist_ok=True);q.write_text(s)
 for script in ('render_bibliography.py','render_claim_registry.py','render_errata.py','render_research_views.py','render_status.py','render_results.py','render_manuscript_scope.py','render_appendix_a.py'):subprocess.run(['python3',str(Path('computations/maintenance')/script)],check=True)
 print('Integrated',len(rows),'claims,',len(writes),'direct paths; no commit/merge/push. Strict gates and independent exact head review required.')
if __name__=='__main__':main()
