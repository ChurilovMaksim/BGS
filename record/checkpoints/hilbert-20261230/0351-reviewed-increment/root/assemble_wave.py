"""Append Hilbert 30 December research packet to an exact checked predecessor.
Usage: python assemble_wave.py /path/to/clean-worktree PREV_TEX_CONST PREV_RANGE_CONST
No remote writes. All proofs copied exact. Generated TeX compilation review required."""
import copy,json,hashlib,subprocess,re,sys,os
from pathlib import Path
H=Path('/workspace/shared/hilbert/dec30')
R=Path(sys.argv[1]).resolve(); LAST_TEX=sys.argv[2];LAST_RANGE=sys.argv[3]
def git(*a):return subprocess.check_output(['git',*a],cwd=R,text=True).strip()
BASE=git('rev-parse','HEAD');assert not git('status','--porcelain')
def read(p):return (R/p).read_text()
def J(p):return json.loads(read(p))
def write(p,x):
 t=R/p;t.parent.mkdir(parents=True,exist_ok=True)
 if isinstance(x,bytes):t.write_bytes(x)
 else:t.write_text(x)
def dump(p,x):write(p,json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def hash_(p):return hashlib.sha256((R/p).read_bytes()).hexdigest()
M='mathematics/fixed-map/';V='computations/verification/';L='formalization/Bgs/'
E='evidence/research/hilbert_unmeasured_secular_signed_2348_2354_20261230'
CH='manuscript/unified_sections/hilbert_unmeasured_secular_signed_2348_2354.tex'
C=J('record/claims.json'); EP=J('record/claim_integration_epochs.json'); T=J('record/mathematics_topics.json'); I=J('record/claim_verification_inventory.json')
assert C['claims'][-1]['id']=='BGS-TRACE-2347',C['claims'][-1]['id']
def path(s):return H/s
AW='EXT-AIZENMAN-WARZEL-2015-STATIONARY-CAUCHY'
CNN='EXT-CHHAIBI-NAJNUDEL-NIKEGHBALI-2014-MICROSCOPIC-CUE-ENTIRE'
rows=[
(2348,'True unmeasured adaptive bare-register escape over moving polynomial and Heisenberg clocks',
 'Literal fixed strength and N=41^n: the entire bare phase-register collision measure of every fixed order k≥2 tends to c_k Haar, as opposed to a bare atom. All adaptive CN cells and bounded-contraction block-trace channels escape on every growing moving window, including physical Heisenberg; canonical diagonal mass o(1) vs bare 112/5. No bound on growing-norm coherent all-label interference or the unrestricted statistic.',
 [993,1458,1998],[], 'coherent/native_unmeasured_adaptive_bare_register_escape.md','coherent/native_unmeasured_adaptive_bare_register_escape.tex',
 ['coherent/verify_unmeasured_adaptive_bare_register_escape.py','fundamental/audits/independent_bare_register_escape.py'],['coherent/NativeUnmeasuredAdaptiveBareRegisterFinite.lean'],
 ['fundamental/audits/independent_bare_register_escape.md'],['coherent/unmeasured_adaptive_bare_register_checks.json','fundamental/audits/independent_bare_register_escape.json','fundamental/audits/coherent_author_lean_replay.txt']),
(2349,'Exact native colored Euler switch heat profile and extensive negative interference',
 'For every fixed k≥2 and true m=kH comparable to N, actual per-column directed-edge equality yields once-counted m sinh(ks/2)/(k sinh(s/2))+o(m); complete vertex-multiset-minus-edge sector is m times one minus the normalized hyperbolic factor. Single-offset Poisson switch heat and exponential UI, explicit divisible-clock integral. Same sector exists at bare strength; not unrestricted W6 cancellation.',
 [1370,1371,1391],[], 'signed/native_cyclic_colored_euler_switch_heat_and_exact_signed_sector.md',None,
 ['signed/verify_native_cyclic_colored_euler_switch_heat.py','root/audits/verify_independent_colored_euler_switch.py'],['signed/NativeCyclicColoredEulerSwitchFinite.lean'],
 ['root/audits/independent_colored_euler_switch_heat.md'],['signed/cyclic_heat_finite.json','signed/cyclic_heat_lean.log','root/audits/independent_colored_euler_switch.json']),
(2350,'Distinguished-seam exact signed Euler profile throughout all Heisenberg clocks',
 'For arbitrary m=kH+r at fixed k≥2, true stored ordered long segment supplies one root when r>0 and all m offsets. Free coherent vertex-only seam has one asymptotically surviving permutation. Same extensive negative profile across every clock, with no density factor in integral (k=2 approximately −1.18963826924723). Distinct physical state-word sectors need not be additive and do not determine the unrestricted W6 or BGS target.',
 [2349,1371,632],[], 'signed/native_all_clock_single_seam_cyclic_euler_switch_law.md',None,
 ['signed/verify_native_all_clock_single_seam_cyclic_euler_switch.py','root/audits/verify_independent_all_clock_single_seam.py'],['signed/NativeAllClockSingleSeamFinite.lean'],
 ['root/audits/independent_all_clock_single_seam.md'],['signed/single_seam_finite.json','signed/single_seam_lean.log','root/audits/independent_all_clock_single_seam.json']),
(2351,'Universal microscopic secular lift and exact independent Cauchy escaped intensity',
 'For arbitrary deterministic circular spectra with one uniform origin, ergodic vague limit of intensity rho yields joint convergence of the unchanged normalized entire characteristic polynomial with exactly independent Cauchy drift width pi(1-rho). At full component intensity even without ergodicity no drift survives. Weak Sine2 iff compact-open convergence to CUE stochastic zeta, no variance or count-square UI premise; does not establish physical convergence.',
 [105,2025,2036],[AW,CNN], 'fundamental/common_origin_secular_lift_and_cauchy_escape.md','fundamental/common_origin_secular_lift_and_cauchy_escape.tex',
 ['fundamental/verify_common_origin_secular_lift.py','spectral/review_secular/verify_independent_secular_lift.py'],['fundamental/NativeCommonOriginSecularLiftFinite.lean'],
 ['spectral/review_secular/independent_common_origin_secular_lift_and_cauchy_escape.md'],['fundamental/common_origin_secular_lift_checks.json','fundamental/common_origin_secular_lift_lean.txt','spectral/review_secular/independent_controls.json']),
(2352,'Macroscopic disintegration of secular drift and nonergodic lossless obstruction',
 'For an arbitrary deterministic limiting macroscopic spectral measure, joint one-origin limits satisfy the conditional Cauchy characteristic identity for invariant drift and component intensity, conditional intensity dominated by macroscopic density, and exact conditional drift at component saturation. An explicit K-fold quantile lift with uniform macro law and mean microscopic intensity one has nonzero drift; mere mean intensity saturation is insufficient. No physical law inferred.',
 [2351],[AW], 'root/macroscopic_conditional_cauchy_drift.md','root/macroscopic_conditional_cauchy_drift.tex',
 ['root/verify_macroscopic_conditional_cauchy_drift.py','fundamental/audits/independent_macro_disintegration.py'],['root/MacroscopicConditionalCauchyDriftFinite.lean'],
 ['fundamental/audits/independent_macro_disintegration.md'],['root/macroscopic_conditional_cauchy_drift_check.json','fundamental/audits/independent_macro_disintegration.json']),
(2353,'Full native unmarked intensity tangent code for arbitrary dates and multilevel algebraic filters',
 'At literal 41-power pin all independent projective tangent planes and distinct nonconstant algebraic raw intensity filters of echelon degree have nonvanishing full derivative determinant under the stated rank conditions; includes N−1 arbitrary positive dates and simultaneous multilevel aggregate. Local exact coordinate and finite algebraic field extension, not quantitative conditioning or global competitor uniqueness.',
 ['FM-008',1354,1474,826],[], 'spectral/native_unmarked_intensity_tangent_code.md',None,
 ['spectral/verify_native_intensity_tangent_and_unsigned_shadow.py','coherent/audits/independent_tangent_shadow_controls.py'],['spectral/NativeIntensityTangentAndShadowFinite.lean'],
 ['coherent/audits/independent_tangent_shadow_review.md'],['spectral/finite.json','spectral/lean.txt','coherent/audits/independent_tangent_shadow_controls.json']),
(2354,'Exact two-date unsigned projector-response inverse of the native spectrum',
 'At every positive actual date, one trace intensity and O(N) even raw moments of its infinitesimal absolute rank-one Haar response identify the powered physical spectrum against arbitrary competitors modulo rotation/reflection. Two coprime dates, including consecutive Heisenberg dates, remove lifting ambiguity modulo dihedral symmetry. No eigenstate address, no rate, no replacement of the physical fixed map by the probe law.',
 [2353,1354,1387,386],[], 'spectral/native_two_clock_unsigned_projector_shadow_spectral_inverse.md',None,
 ['spectral/verify_native_intensity_tangent_and_unsigned_shadow.py','coherent/audits/independent_tangent_shadow_controls.py'],['spectral/NativeIntensityTangentAndShadowFinite.lean'],
 ['coherent/audits/independent_tangent_shadow_review.md'],['spectral/finite.json','spectral/lean.txt','coherent/audits/independent_tangent_shadow_controls.json'])
]
def depid(d):return f'BGS-TRACE-{d:03}' if isinstance(d,int) else 'BGS-'+d
def cp(src,dst):write(dst,path(src).read_bytes());return dst
section=[r'\begingroup\sloppy\setlength{\emergencystretch}{5em}'];imports=set();newvs=set();assets={};source_map={}
for n,title,boundary,deps,exts,md,tx,py,lean,auds,logs in rows:
 cid=f'BGS-TRACE-{n}'; proof=cp(md,M+path(md).name)
 reg=M+f'registration_trace_{n}.md'
 vs=[cp(f,V+path(f).name) for f in py]
 ls=[cp(f,L+path(f).name) for f in lean]
 aa=[cp(f,E+f'/audits/{n}/'+path(f).name) for f in auds]
 ll=[cp(f,E+f'/finite/{n}/'+path(f).name) for f in logs]
 source_map[cid]=proof
 ev=[E+'/MANIFEST.json',E+'/README.md']+aa+ll
 write(reg,f'# {cid}: {title}\n\n{boundary}\n\n## Exact proof source\n\n- [{Path(proof).name}]({Path(proof).name}) (SHA-256 {hash_(proof)}).\n\nFinite verification and Lean certify their explicitly delimited constituents; independent review and hosted checks are separate.\n')
 row=dict(id=cid,title=title,state='proved',ledger_status='PROVED AT STATED SCOPE; FINITE KERNELS ONLY IN LEAN',source=reg,dependencies=[depid(d) for d in deps],dependency_scope=boundary,external_dependencies=exts,evidence=ev,verifiers=vs,formalization=ls,manuscript=[CH],proof_dependencies=[proof],boundary=boundary)
 C['claims'].append(row)
 EP['after_wave3'].append(dict(id=cid,state='proved',source=reg,disposition='2026-12-30. '+boundary+' Hosted CI separate.',review=aa[0]))
 T['topics']['fixed-map'].extend([proof,reg])
 meta={k:copy.deepcopy(row[k]) for k in ('id','title','state','ledger_status','boundary','evidence','verifiers','formalization')}
 meta.update(receipt_counts={k:len(row[k]) for k in ('evidence','verifiers','formalization')},methods=['analytic_proof','finite_control','independent_review','lean_formalization'],unevidenced=False,spof='unformalized_analytic_chain',other_weaknesses=['scoped_not_full_bgs','partial_lean_finite_steps_only'],risk_reassessment='SCOPED_REVIEW_20261230')
 I['claims'].append(meta)
 section.append(r'\noindent\textbf{'+cid+r'.} \BgsSource{'+proof+r'}{Proof source.}\par')
 if tx: tex=path(tx).read_text()
 else: tex=subprocess.check_output(['pandoc','-f','markdown+tex_math_single_backslash','-t','latex',str(path(md))],text=True)
 # Preserve original generated bytes with isolated canonical arrangement.
 copied_tex=E+f'/original_tex/{n}.tex';write(copied_tex,tex)
 for lab in re.findall(r'\\label\{([^}]+)\}',tex):tex=tex.replace('{'+lab+'}','{hilbert30:'+str(n)+':'+lab+'}')
 section.append(tex.rstrip())
 imports.update('import Bgs.'+Path(x).stem for x in ls)
 newvs.update(vs)
 assets[cid]={p:hash_(p) for p in [proof,reg,copied_tex]+vs+ls+aa+ll}
section.append(r'\endgroup')
t=re.sub(r'(\\\))(?=[A-Za-z])',r'\1 ','\n'.join(section)+'\n');write(CH,t)
audit=read('computations/verification/scientific_registry_audit.py')
prev=re.search(r'^'+LAST_TEX+r'\s*=\s*"([^"]+)"',audit,re.M).group(1)
target=r'\input{'+prev.removeprefix('manuscript/')+'}'
main=read('manuscript/BGS_unified.tex');assert main.count(target)==1
write('manuscript/BGS_unified.tex',main.replace(target,target+'\n'+r'\input{'+CH.removeprefix('manuscript/')+'}'))
write('formalization/Bgs.lean',read('formalization/Bgs.lean').rstrip()+'\n'+'\n'.join(sorted(x for x in imports if x+'\n' not in read('formalization/Bgs.lean')))+'\n')
for a in (C,T):a['updated']='2026-12-30'
EP['reviewed_on']='2026-12-30';dump('record/claims.json',C);dump('record/claim_integration_epochs.json',EP);dump('record/mathematics_topics.json',T)
I['last_reconciled']='2026-12-30';I['source_blob_sha']=git('hash-object','record/claims.json');dump('record/claim_verification_inventory.json',I)
for p in ('mathematics/results.md','record/claim_ledger.md'):
 s=read(p);i=s.index('\n');block='\n\n## 2026-12-30: unmeasured register escape, full-clock negative Euler sector, secular and inverse results\n\n'
 for row in C['claims'][-len(rows):]:block+='- **'+row['id']+' (proved at stated scope):** ['+row['title']+'](../'+row['source']+'). '+row['boundary']+'\n'
 write(p,s[:i]+block+s[i:])
# New audit range, template copied from immediately preceding actual range.
prev_begin=audit.index('        if i in '+LAST_RANGE+':')
prev_end=audit.index('            continue',prev_begin)+len('            continue')
tmpl=audit[prev_begin:prev_end]
var=re.search(r'if ([a-z0-9_]+) is None:',tmpl).group(1)
tmpl=tmpl.replace(LAST_RANGE,'HILBERT_UNMEASURED_RANGE').replace(var,'hilbert_unmeasured_numbers')
tmpl=tmpl.replace(LAST_TEX+')',LAST_TEX+',HILBERT_UNMEASURED_TEX)').replace(LAST_TEX+' not','HILBERT_UNMEASURED_TEX not')
audit=audit[:prev_end]+'\n'+tmpl+audit[prev_end:]
audit=audit.replace('    '+var+' = None','    '+var+' = None\n    hilbert_unmeasured_numbers = None',1)
p0=audit.index('\n',audit.index(LAST_RANGE+' = '))
audit=audit[:p0]+f'\nHILBERT_UNMEASURED_TEX = "{CH}"\nHILBERT_UNMEASURED_RANGE = frozenset(range(2348,2355))'+audit[p0:]
write('computations/verification/scientific_registry_audit.py',audit)
p='computations/maintenance/verify_workspace.py';s=read(p);mark='REVIEWED_ROOT_STANDALONE_CHECKS = frozenset({\n'
assert s.count(mark)==1
write(p,s.replace(mark,mark+''.join("    '"+Path(v).stem+"',\n" for v in sorted(newvs) if "'"+Path(v).stem+"'" not in s)))
# Bibliographic external contract and independently reviewed original PDF metadata.
p='literature/external_dependencies.json';external=J(p);ptr=J('literature/metadata_audit.json');cache=J(ptr['cache'])
new=[(AW,['Michael Aizenman','Simone Warzel'],'On the ubiquity of the Cauchy distribution in spectral problems','arXiv:1312.7769v2; DOI:10.1007/s00440-014-0587-3','arXiv v2, 1 August 2014, primary PDF','Proposition 2.1 (PDF p.3–4), Theorem 5.5(2) (PDF p.17) and Remark 1; Lemma 5.4.','https://arxiv.org/pdf/1312.7769v2','e2f1374aba9362bca7d3bb00e129e711932d5f1621990f91cb6447c47af4cc3d',28,'Ergodic stationary Herglotz functions with real boundary have Cauchy marginal of width pi times the spectral intensity; center is undetermined. Boundary existence; these facts are used after proving exact stationary lift, then defining center and independent escaped slope internally.',[2351,2352]),
(CNN,['Reda Chhaibi','Joseph Najnudel','Ashkan Nikeghbali'],'A limiting random analytic function related to the CUE','arXiv:1403.7814v1','arXiv v1, 30 March 2014; primary PDF','Theorem 1.3, PDF pp. 3–4; compact-open Haar convergence to paired sine product.','https://arxiv.org/pdf/1403.7814','8be9eef5798b3d7dceee788b9fbbc5ef2624959eaa6d9d0d5045aa1b92f2d3af',19,'Haar reference compact-open limit only; the general deterministic one-origin lift and escaped drift are independently proved, no native Sine convergence imported.',[2351])]
review=E+'/metadata_reconciliation.md';cachepath='evidence/source_metadata/registry_metadata_20261230_hilbert_unmeasured_secular.json'
for eid,authors,title,ident,pin,locator,url,sha,page,mapping,nums in new:
 d=dict(id=eid,authors=authors,title=title,identifier=ident,pinned_version=pin,locator=locator,checked_on='2026-12-30',mapping=mapping,project_sources=[source_map[f'BGS-TRACE-{n}'] for n in nums]+[review],dependency_role='Scoped external theorem for the secular-limit mechanism or Haar reference only.',source_url=url,metadata_audit=cachepath+'#'+eid)
 assert not any(x['id']==eid for x in external['dependencies'])
 external['dependencies'].append(d)
 fields=['title','authors','identifier','pinned_version','locator','dependency_role','mapping','project_sources','additional_uses']
 cache['records'].append(dict(id=eid,checked_on='2026-12-30',accepted_registry_fields={f:d.get(f) for f in fields},identity_status='verified',field_coverage=dict(title='primary paper',authors='primary paper',identifier='primary arXiv identifier',version_date='primary version',theorem_locator='theorem read directly in primary PDF'),source_observations=dict(url=url,response_sha256=sha,page_count=page,locator=locator),application_status='scoped_application_checked',application_review=mapping,direct_claim_dependencies=[],transitive_claim_dependencies=[]))
external['updated']='2026-12-30';dump(p,external)
for rec in cache['records']:
 direct={r['id'] for r in C['claims'] if rec['id'] in r.get('external_dependencies',[])};closure=set(direct)
 while True:
  fresh={r['id'] for r in C['claims'] if closure.intersection(r.get('dependencies',[]))}-closure
  if not fresh:break
  closure.update(fresh)
 rec['direct_claim_dependencies']=sorted(direct);rec['transitive_claim_dependencies']=sorted(closure-direct)
ptr['cache']=cachepath;ptr['digest']=cachepath.replace('.json','.sha256');ptr['review']=review
dump(cachepath,cache);write(ptr['digest'],hash_(cachepath)+'  '+Path(cachepath).name+'\n');dump('literature/metadata_audit.json',ptr)
write(review,'# External identity and impact reconciliation\n\nAW primary v2 PDF and CNN short v1 PDF were directly downloaded, hashed and theorem-locators read. AW gives width (not the escaped slope center) and CNN identifies only the Haar reference. All existing metadata observations preserved; direct/transitive impacts recalculated. No external novelty or full native law claim.\n')
write(E+'/README.md','# Independent research packet\n\nActual unmeasured and signed sectors plus general secular lift, macroscopic disintegration and phase-insensitive spectroscopy. Each scope, author source, independent audit, exact finite controls and Lean kernel is tracked. No claim of fixed-strength Sine2 or unrestricted V=8/3. Hosted exact-head checks and approvals are separate.\n')
dump(E+'/MANIFEST.json',dict(schema='hilbert-exact-research-packet-v1',base=BASE,assets=assets,chapter_sha256=hash_(CH),note='Independent scoped exact inputs; no claim of hosted approval.'))
print('WROTE',len(C['claims']),len(external['dependencies']),CH,hash_(CH))
