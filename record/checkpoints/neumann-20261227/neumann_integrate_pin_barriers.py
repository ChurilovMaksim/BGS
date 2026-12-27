#!/usr/bin/env python3
"""Standalone, explicit local integration of reviewed TRACE-1760--1765.

No git commit, push, merge, or artifact publication is performed. Requires an
operator-supplied working tree with TRACE-1750--1753 already integrated.
"""
from __future__ import annotations
import argparse, ast, copy, hashlib, json, os, re, subprocess
from pathlib import Path

D = '2026-12-27'
TEX = 'manuscript/unified_sections/fixed_map_frontier.tex'
E = Path('evidence/research/neumann_actual_pin_barriers_20261227')
M = Path('mathematics/fixed-map')
ROY = 'EXT-ROY-2016'

PRIMARY_SHAS = {
 'F11_actual_pin_locking_and_covariant_obstruction.md':'e41dc3413761b63a8803b02e1edea6ea9932df003d71ff9a1f6484f70f06f5e7',
 'native-nearby-analytic-pinned-surgery.md':'6175f89aa018d580e5ddf7e7e0eb6726964cc50a28b85e4d7b582140d4d2df85',
 'native-nearby-surgery-canonical-spike.md':'dee32424605452e9c506df40d3db89506bdb793c74c9e347d1f096694fb0cb33',
 'native-unmeasured-marginal-escape-and-surgery-bandwidth.md':'9685b279e4ac29459c63cd1767c582bb0945d21273e2a07900048b0e72709601',
 'arbitrary-mask-twist-gauge.md':'5cc6f6e0f4d3c1c5a5026e91dbc63196b03a2289544a215013f017cb3553c7a9',
 'conditional-pin-transfer-obstructions.md':'e96e40c1a2566c94b35061644c4e924c24559d5c54fe76d3622ed449393628b7',
 'native-effective-profile-clock-floor.md':'ba02714e1f9b2f5abda06917ea99e1352291728638207ed87c3bbdf8a6de1f5d',
 'audit-native-effective-profile-arithmetic.md':'2a36a6a262858ea9fa3cefd4b6d502ed7bce4d886ce90179ccd18eeb49f06040',
 'audit-pin-analytic-exceptional-dense.md':'28b34711ea3c948b5ce3bcc383d7a05802af735d3993605766d8bdacbf607b69',
 'audit-arbitrary-mask-dense.md':'b8db058ed0e7b64a54930c0ce15d719fbb90b92f536b9b3d5bc2b195fedec670',
}
SPEC = [
 ('1760','F11_actual_pin_locking_and_covariant_obstruction.md','native-compatible-pin-locking-and-frame-obstruction.md',
  'Actual two-ended compatible pin locking, central-word reduction and complete-channel sample-count obstruction',
  ['522','504','568','571','1710','1722'],
  'Any actual affine closing deck and common reference at distance κ λ^(-m/2) on the x-cover: exact periodic difference yields O(|β|(1+logκ)) pin locking and O(|β|κ λ^(-b)) outer-word replacement; positive balanced degree r local mixture stays ≥1−Cr|β|(1+logκ) from Haar in operator norm. The general nonnegative frame-potential bound N^(2r)Σp_i²−r! enforces effective sample count and κ≳N^r for strong local comparison. At fixed r on weak polynomial β and polynomial κ this obstructs complete-channel mixing at every clock, without recurrence. The separate finite-band real-analytic interpolation comparator is NONNATIVE, has no uniform analytic strip and is coordinated with TRACE-1761; no literal pin law.',
  ['verify_neumann_pin_locking_and_surgery_independent.py'],['PinLockingFinite'],['audit-pin-analytic-exceptional-dense.md'],[]),
 ('1761','native-nearby-analytic-pinned-surgery.md','native-nearby-analytic-pinned-surgery.md',
  'Deck-covariant nearby analytic surgery defeats pinned Sine2 and canonical plateau inference from absolute conditional channels',
  ['504','522','567','796','1525','1710','1712','1722','1751','1760'],
  'NONNATIVE additional N-dependent pulse on the actual literal starting cocycle: exact Weyl covariance, fixed physical-twist-strip N^(−1+o(1)) difference and every-deck subexponential-window absolute op-norm degree-r error O(r/L+r log(N/w)/N), L→∞ and L=o(log N), at m comparable to N. Rounding modified pin to M=⌊3N/2⌋ roots forces canonical liminf V#≥16>8/3 and weak Sine2 failure; growing root order N/s with s→∞, s=o(L), product condition r s (L^(-1)+log(N/w)/N)→0 permits canonical divergence and weak vacuum. Distinct corroborating finite-band bounded-real-axis analytic comparison retains complete unnormalized conditional trace norms exponentially well but lacks uniform strip, and yields bare pin; dyadic exact fibre-law identity already TRACE-1740 and not registered again. Neither comparison is the original fixed score; absolute channels do not control relative entry or unnormalized high trace moments.',
  ['verify_neumann_nearby_surgery.py','verify_neumann_conditional_pin_transfer.py','verify_neumann_pin_locking_and_surgery_independent.py'],['NearbySurgeryFinite','NearbySurgerySpikeFinite'],['audit-pin-analytic-exceptional-dense.md'],[]),
 ('1762','native-unmeasured-marginal-escape-and-surgery-bandwidth.md','native-unmeasured-marginal-escape-and-surgery-bandwidth.md',
  'Actual unmeasured marginal escape and macroscopic Weyl bandwidth of commuting pin surgery',
  ['522','1551','1700','1703','1761'],
  'Literal fixed τ, N=41^n, actual traceless Ad U and arbitrary narrow ordinary Weyl-ball-supported masks commuting with scalar. Measured contraction at m~(log N)^2 implies sum of genuine unmeasured outside-mask marginal masses ≥1/3; static mask gives squared outside mass ≥c/log²N on every traceless eigenoperator and analogous arc radius O(log^(-3)N). Exact deck covariance then forces a commuting Hermitian pin generator to have high x-Fourier Wiener/HS tail ≥c/log N times its traceless pin norm. A genuinely fixed/o(N) x-degree covariant commuting pulse has scalar pin; no coherent union or microscopic pair-count/pinned law. This actual-native corollary distinguishes the nonnative surgery of TRACE-1761.',
  ['verify_neumann_marginal_escape.py'],['MarginalEscapeFinite'],['audit-projective-marginal-alt.md'],[]),
 ('1763','arbitrary-mask-twist-gauge.md','native-arbitrary-mask-twist-gauge.md',
  'Exact arbitrary narrow-mask residual gauges and missing coherent winding signs in native all-twist singular data',
  ['522','1613','1700','1701','1702','1703','1740'],
  'Literal τ and arbitrary ordinary narrow coordinate Weyl masks, all real translated twist characteristics: one unique common raw center residual per feasible Taylor-cut edge, exact endpoint diagonal and scalar gauge telescope; all cut singular values coincide and true singular values differ only by 2m ε_N(1+ε_N)^m. Closed R-fixed half translations attach exact integer winding parity, and whole cut trace difference is −2 times coherently signed odd-winding subtotal, with full uncut trace error ≤2N²m ε_N(1+ε_N)^m. Not arbitrary subspaces, no quantitative lower signed gap or equality of infinite-precision uncut singular spectra; no pin universality or nonuniversality limit.',
  ['verify_neumann_arbitrary_mask_twist_gauge.py','verify_neumann_arbitrary_mask_twist_gauge_independent.py'],['ArbitraryMaskTwistGaugeFinite'],['audit-arbitrary-mask-dense.md'],[]),
 ('1764','native-effective-profile-clock-floor.md','native-effective-profile-clock-floor.md',
  'Effective literal native signed-charge phase separation and arbitrary relative-profile finite-clock Cesaro floor',
  ['BGS-FM-011','826','1005','1740','1744','1745'],
  'At literal τ and native certificate scope N=41^n, every nonconstant signed integer charge profile with ℓ¹≤R and any nonoriginal combined Galois/dyadic alternative: explicit symmetric integer polynomial coefficient-field/degree/height bound plus pinned Roy effective Lindemann-Weierstrass Theorem 1.1 gives phase gap ≥exp(−B_{N,R}), with the audited differing-profile extension to arbitrary alternate profiles of bounded charge. Uniform finite-clock character Cesaro bound 2/(B δ), effective but only triple-exponential sufficient clock for fixed R. No useful Heisenberg decay or microscopic spacing. Full mathematical proof not formalized.',
  ['verify_neumann_native_effective_profile.py'],['NativeEffectiveProfileArithmetic'],['audit-native-effective-profile-arithmetic.md'],[ROY]),
 ('1765',None,'native-projective-character-heisenberg-rank-obstruction.md',
  'Actual native projective bounded-charge Heisenberg time Gram and uniform dephasing obstruction',
  ['1005','1745','1764'],
  'Literal fixed τ, actual native eigenvalues with exact projective independence, all square-free k-products distinct for 1≤k<N. D=binom(N,k) points force a nonzero zero-sum charge of ℓ¹≤2k with phase distance ≤2π/D; uniform over clock starts, discrepancy sup over these characters ≥1−π²(B²−1)/(6D²). Time-snapshot PSD Gram diagonal one rank≤B gives Tr G²≥D²/B and ||G−I||op≥D/B−1. For fixed k≥2, B=O(N), uniform character decay impossible and Gram operator distance diverges; no lower bound for a particular scalar trace filter or canonical metric. Distinct from TRACE-1760 twist-sampling count.',
  ['verify_neumann_projective_clock_rank.py'],['ProjectiveCharacterClockFinite'],['audit-native-effective-profile-arithmetic.md'],[]),
]
COMPANIONS = [
 ('1761','native-nearby-surgery-canonical-spike.md','native-nearby-surgery-canonical-spike.md',
  'Canonical resonance strengthening; nonnative comparison, not another claim.'),
 ('1761','conditional-pin-transfer-obstructions.md','conditional-pin-transfer-obstructions.md',
  'Corroborating exact deck-law and finite-band bounded-real-axis weak-cocycle proof; section 1 is already stronger in TRACE-1740; section 2 complements TRACE-1761, no duplicate registration.'),
 ('1764',None,'native-effective-arbitrary-cross-profile-extension.md',
  'Independent differing-profile extension and Cesaro check, same claim TRACE-1764.'),
]
VERIFIERS = [
 ('audit-pin-analytic-exceptional-replay.py','verify_neumann_pin_locking_and_surgery_independent.py'),
 ('native-nearby-surgery-replay.py','verify_neumann_nearby_surgery.py'),
 ('conditional-pin-transfer-guard.py','verify_neumann_conditional_pin_transfer.py'),
 ('native-marginal-escape-replay.py','verify_neumann_marginal_escape.py'),
 ('arbitrary-mask-twist-gauge-replay.py','verify_neumann_arbitrary_mask_twist_gauge.py'),
 ('audit-arbitrary-mask-dense-replay.py','verify_neumann_arbitrary_mask_twist_gauge_independent.py'),
 ('native-effective-profile-replay.py','verify_neumann_native_effective_profile.py'),
 ('native-projective-clock-rank-replay.py','verify_neumann_projective_clock_rank.py'),
]
AUDITS = ['audit-pin-analytic-exceptional-dense.md','audit-projective-marginal-alt.md',
          'audit-arbitrary-mask-dense.md','audit-native-effective-profile-arithmetic.md']
LEAN = sorted({z for s in SPEC for z in s[7]})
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

def extract_sections(audit):
 five=audit.split('## 5. Safe stronger relative certificate and Cesàro consequence',1)[1]
 five,six=five.split('## 6. A realistic Heisenberg obstruction: uniform projective Fourier Cesàro estimates cannot be small',1)
 six=six.split('## 7. Verification summary',1)[0]
 ext=('# Arbitrary differing-profile effective relative certificate\n\n'
      'The proof below is the independently audited extension of the effective floor in '
      '[native-effective-profile-clock-floor.md](native-effective-profile-clock-floor.md), '
      'using exact complete-relative nonrelation TRACE-1745. References to formulas (7), (9), (10) '
      'are to that primary floor proof. All constants and its weak quantitative scale are unchanged.\n\n'+five.strip()+'\n')
 rank=('# Actual native projective phase-character finite-clock rank and packing obstruction\n\n'
       'This is a deterministic application of actual literal native projective independence '
       'TRACE-1005/1745, contrasting the effective late-clock floor TRACE-1764. '
       'Here discrepancy (9) denotes the bounded-character Cesàro discrepancy in that companion floor paper; '
       'the lower bound concerns the supremum of all such tests, not one specified trace functional.\n\n'+six.strip()+'\n')
 return ext,rank

def latex(text,key,pandoc):
 raw=subprocess.check_output([pandoc,'-f','markdown+tex_math_single_backslash','-t','latex','--wrap=none'],input=text,text=True)
 # Namespace all internal generated headings/anchors, not external URLs.
 anchors=set(re.findall(r'\\(?:label|hypertarget)\{([^}]+)\}',raw))
 pref='bgs-'+key+'-'
 raw=re.sub(r'\\(label|hypertarget|hyperlink|ref|eqref|autoref)\{([^}]+)\}',lambda m:'\\'+m.group(1)+'{'+(pref+m.group(2) if m.group(2) in anchors else m.group(2))+'}',raw)
 mapping={'≤':r'\ensuremath{\le}','≥':r'\ensuremath{\ge}','→':r'\ensuremath{\to}','∞':r'\ensuremath{\infty}','−':r'\ensuremath{-}','β':r'\ensuremath{\beta}','τ':r'\ensuremath{\tau}','⊗':r'\ensuremath{\otimes}','≪':r'\ensuremath{\ll}','≈':r'\ensuremath{\approx}','∼':r'\ensuremath{\sim}','∑':r'\ensuremath{\sum}','∈':r'\ensuremath{\in}','≠':r'\ensuremath{\ne}','σ':r'\ensuremath{\sigma}','λ':r'\ensuremath{\lambda}','ρ':r'\ensuremath{\rho}','∎':r'\ensuremath{\square}','±':r'\ensuremath{\pm}','×':r'\ensuremath{\times}','η':r'\ensuremath{\eta}','μ':r'\ensuremath{\mu}','π':r'\ensuremath{\pi}','φ':r'\ensuremath{\phi}','ζ':r'\ensuremath{\zeta}','ω':r'\ensuremath{\omega}','ε':r'\ensuremath{\varepsilon}','₂':r'\ensuremath{{}_2}','²':r'\ensuremath{{}^2}','κ':r'\ensuremath{\kappa}','ℓ':r'\ensuremath{\ell}','δ':r'\ensuremath{\delta}','θ':r'\ensuremath{\theta}','α':r'\ensuremath{\alpha}','≳':r'\ensuremath{\gtrsim}','≲':r'\ensuremath{\lesssim}'}
 for u,t in mapping.items():raw=raw.replace(u,t)
 return '\n\\begingroup\n\\setlength{\\emergencystretch}{6em}\n'+raw.rstrip()+'\n\\endgroup\n'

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
  return
 if a.root is None:raise RuntimeError('--apply requires an explicit --root')
 root=a.root.resolve();os.chdir(root)
 if not Path('record/claims.json').is_file():raise RuntimeError('Not a BGS worktree')
 first=subprocess.check_output([a.pandoc,'--version'],text=True).splitlines()[0]
 if first.split()[:2]!=['pandoc','3.12.1']:raise RuntimeError('Use pinned pandoc 3.12.1, found '+first)
 def load(p):return json.loads(Path(p).read_text())
 r=load('record/claims.json');by={x['id']:x for x in r['claims']}
 assert len(by)==len(r['claims'])
 required={f'BGS-TRACE-{k}' for k in range(1750,1754)}
 if not required<=by.keys():raise RuntimeError('Expected TRACE1750–1753 base absent')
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
 ext,rank=extract_sections((w/'audit-native-effective-profile-arithmetic.md').read_text())
 ct=[]
 for cid,f,filename,title,deps,bound,vs,ls,auds,extern in SPEC:
  raw=rank if f is None else (w/f).read_text()
  if cid=='1764':raw=raw.replace('**Proposed quantitative extension, very far below the microscopic scale.**','**Independently reviewed quantitative extension, very far below the microscopic scale.**',1)
  text=header(raw,cid)
  p=M/filename;addnew(p,text);ct.append(str(p));append_tex.append((cid,text))
  rows.append(dict(id='BGS-TRACE-'+cid,title=title,ledger_status='PROVED SCOPED ANALYTIC RESULT',source=str(p),
    dependencies=list(map(dep,deps)),dependency_scope='Independent mathematical review of precisely scoped analytic proof; finite replay and Lean kernels check only stated constituent identities and arithmetic. Actual-native and nonnative comparisons are separately identified; no BGS conclusion.',
    evidence=[str(E/'README.md')]+[str(E/f) for f in auds],verifiers=['computations/verification/'+v for v in vs],
    boundary=bound,state='proved',external_dependencies=extern,formalization=['formalization/Bgs/'+v+'.lean' for v in ls],manuscript=[TEX]))
 for cid,f,filename,comp in COMPANIONS:
  raw=ext if f is None else (w/f).read_text()
  text=header(raw,cid,comp)
  p=M/filename;addnew(p,text);ct.append(str(p));append_tex.append((cid+'-companion-'+filename.removesuffix('.md'),text))
 for f in AUDITS:addnew(E/f,(w/f).read_text())
 for f,new in VERIFIERS:addnew(Path('computations/verification')/new,canonical_guard((w/f).read_text()))
 for f in LEAN:addnew(Path('formalization/Bgs')/(f+'.lean'),(w/(f+'.lean')).read_text().rstrip()+'\n')
 p='formalization/Bgs.lean';s=Path(p).read_text()
 if any('import Bgs.'+x in s for x in LEAN):raise RuntimeError('Duplicate Lean root import')
 edit(p,s.rstrip()+'\n\n'+''.join('import Bgs.'+x+'\n' for x in LEAN))
 evtext=['# Independent actual-pin obstructions and positive operator barriers, 27 December 2026','',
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
 addition='\n## 27 December 2026 — native pin locking, signed gauges and effective phase obstructions\n\n'+''.join(f'- **{x["id"]} (proved within the stated scope):** [{x["title"]}](../{x["source"]}). {x["boundary"]}\n' for x in rows)+f'\n[Independent reviews and exact finite kernels](../{E}/README.md). BGS-TRACE-005 and BGS-BGS-001 remain OPEN.\n'
 edit(p,s.replace('# Claim ledger\n','# Claim ledger\n'+addition,1))
 snippets={
  'RESEARCH.md':'**Actual pin barriers and positive operator control:** TRACE-1760–1765 give exact local pin locking, explicit covariant nonnative comparisons (including fixed-strip absolute-channel preservation), actual unmeasured marginal escape and necessary commuting-generator bandwidth, exact narrow-mask missing winding signs, effective native signed-charge late floors and an actual Heisenberg uniform-character rank obstruction. None is a fixed literal BGS proof or counterexample.',
  'mathematics/results.md':', '.join(f'[TRACE-{x["id"].split("-")[-1]}](fixed-map/{Path(x["source"]).name})' for x in rows)+' document exact local pin locking, nonnative comparative surgery, actual native marginal/phase-gauge constraints, effective signed-charge nonresonance, and the actual projective finite-clock rank obstruction. Scope and countermodels are distinguished; no literal BGS conclusion.',
  'mathematics/open_questions.md':'**Pin-transfer boundary:** fixed literal pinned BGS remains open. Complete conditional Haar channels, narrow history singular spectra and uniform bounded-character dephasing cannot substitute for pointwise phase-sensitive signed spectral cancellation; TRACE-1760–1765 give scoped obstructions and actual operator consequences.',
  'formalization/README.md':', '.join(f'[{x}](Bgs/{x}.lean)' for x in LEAN)+' verify elementary finite geometric, Weyl gauge, arithmetic, projection-loss, Cartesian interpolation and clock identities. They are narrow finite kernels, not formal proofs of the analytic cocycle estimates, external effective theorem, or BGS.'}
 for p,snip in snippets.items():
  s=Path(p).read_text();n=s.find('\n');edit(p,s[:n+1]+'\n'+snip+'\n\n'+s[n+1:])

 # One existing external theorem gets exactly one reviewed extra use. It is
 # historically sealed: amend only the exact additional_uses field, preserving
 # its old value, historical hash and all other clauses.
 ex=load('literature/external_dependencies.json');roy=next(z for z in ex['dependencies'] if z['id']==ROY)
 use=dict(claim='BGS-TRACE-1764',source=str(M/'native-effective-profile-clock-floor.md'),
          scope='Roy v1 Theorem 1.1, printed p.2, applies to the integral Q-independent exponent basis and explicit integer norm of the symmetric native signed-charge/relative-profile certificate; yields only an astronomically small fixed-dimension phase separation and effective extremely late Cesaro cutoff, not microscopic separation, physical Heisenberg transfer or BGS. Independent source/application audit is recorded.')
 assert not any(z.get('claim')==use['claim'] for z in roy.get('additional_uses',[]))
 am=load('record/external_epoch_amendments.json')
 matches=[z for z in am['amendments'] if z['id']==ROY and z['field']=='additional_uses']
 assert len(matches)==1
 amrow=matches[0]
 if roy.get('additional_uses')!=amrow['new_value']:raise RuntimeError('Existing Roy contract differs from reviewed amendment')
 baseline=load(epoch['external_dependency_extension']['historical_registry'])
 sealed=next(z for z in baseline['dependencies'] if z['id']==ROY)
 sealedhash=digest_bytes(json.dumps(sealed,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode())
 assert sealedhash==amrow['historical_contract_sha256'] and sealed['additional_uses']==amrow['old_value']
 roy['additional_uses'].append(use)
 amrow['new_value']=copy.deepcopy(roy['additional_uses'])
 amrow['wave']+='; TRACE-1764 follow-on reviewed application'
 amrow['disposition']+=' 2026-12-27: append only the exact reviewed TRACE-1764 additional_uses for the already pinned v1 Theorem 1.1; no other field, historical hash, original application, or sealed contract change.'
 amrow['review']+='; '+str(E/'audit-native-effective-profile-arithmetic.md')
 edit('literature/external_dependencies.json',dump(ex))
 edit('record/external_epoch_amendments.json',dump(am))

 # Explicit graph/cache reconciliation (no new external identity, no online
 # metadata refresh). Only Roy gets a direct new use; all other changed graph
 # attachments must be additions from these six independently scoped rows.
 pointer=load('literature/metadata_audit.json');prior=pointer['cache'];cache=load(prior)
 records={z['id']:z for z in cache['records']};active={z['id']:z for z in ex['dependencies']}
 assert set(records)==set(active)
 roycache=records[ROY];assert roycache['accepted_registry_fields']['additional_uses']==amrow['new_value'][:-1]
 roycache['accepted_registry_fields']['additional_uses']=copy.deepcopy(roy['additional_uses'])
 roycache['application_review']+=' 2026-12-27 independently reviewed TRACE-1764 extension: '+use['scope']+' See '+str(E/'audit-native-effective-profile-arithmetic.md')+'. Existing source observations/application status retained.'
 fields=('title','authors','identifier','pinned_version','locator','dependency_role','mapping','project_sources','additional_uses')
 for k in active:
  for field in fields:assert active[k].get(field)==records[k]['accepted_registry_fields'].get(field),(k,field)
 allowed={x['id'] for x in rows}; lines=['# Explicit reviewed graph impact and existing Roy source use, TRACE-1760--1765','',
  f'Prior immutable cache: {prior}. No new external identity. The sole direct source-use addition is the independently audited TRACE-1764 extension to already pinned Roy v1 Theorem 1.1; historical amendment retains the exact sealed hash and previous scope. All source observations unchanged. This is scoped graph/usage review, not a new verification of Roy or of BGS.','',
  '## Exact scoped new claims']+[f'- {x["id"]}: {x["source"]}; prerequisites {", ".join(x["dependencies"])}. {x["boundary"]}' for x in rows]+['','## Exact graph impact']
 changed=0
 for rec in cache['records']:
  direct={c['id'] for c in r['claims'] if rec['id'] in c.get('external_dependencies',[])}
  closure=set(direct)
  while True:
   new={c['id'] for c in r['claims'] if closure.intersection(c.get('dependencies',[]))}-closure
   if not new:break
   closure.update(new)
  tr=closure-direct;od=set(rec['direct_claim_dependencies']);ot=set(rec['transitive_claim_dependencies'])
  expected_direct={'BGS-TRACE-1764'} if rec['id']==ROY else set()
  assert direct-od==expected_direct and not od-direct,(rec['id'],direct-od,od-direct)
  # Adding a direct edge can move one *new* claim from inherited to direct,
  # but historical transitive entries must not disappear as no old edge changed.
  assert not ot-tr and tr-ot<=allowed,(rec['id'],tr-ot,ot-tr)
  if direct!=od or tr!=ot:
   changed+=1;lines.append(f'- {rec["id"]}: direct additions {", ".join(sorted(direct-od)) or "none"}; transitive additions {", ".join(sorted(tr-ot)) or "none"}; no removals.')
   rec['direct_claim_dependencies']=sorted(direct);rec['transitive_claim_dependencies']=sorted(tr)
 lines+=['',f'Exact changed attachment entries: {changed}. Prior cache and source observations are preserved. No new or blanket epoch allow-list entry.']
 report=Path('record/audits/metadata_cache_refresh_20261227_trace1765/report.md')
 cacheout=Path('evidence/source_metadata/registry_metadata_20261227_trace1765.json')
 cache['previous_review']=cache.get('current_review');cache['current_review']=str(report);cache['checked_on']=D
 cache['scope']='Reviewed TRACE-1760--1765 graph/source-use update; only exact existing Roy v1 additional use, no new identity, immutable source observations retained.'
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
