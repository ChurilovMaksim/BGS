"""Exact historical #602 declaration/source/log receipt. Not a proof audit of all claims."""
import argparse, gzip, hashlib,json,re,subprocess
from pathlib import Path
P=Path(__file__).parent
arg=argparse.ArgumentParser()
arg.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[4])
arg.add_argument('--artifact',type=Path,default=P/'declaration_receipt.json')
arg.add_argument('--check',action='store_true')
args=arg.parse_args()
R=args.root
A=R/'record/audits/editorial_review_cycle3_20261228'
C=A/'lean_ci_source_receipt_602'
def ck(cond,msg):
 if not cond: raise ValueError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def git(*args):return subprocess.check_output(['git','-C',str(R),*args])
rbytes=(C/'receipt.json').read_bytes(); r=json.loads(rbytes)
HEAD=r['head']
def read(p):return git('show',HEAD+':'+p)
raw=gzip.decompress((C/'github_lean_job.log.gz').read_bytes())
ck(len(raw)==r['log_bytes'] and sha(raw)==r['log_utf8_sha256'],'raw log digest')
s=raw.decode()
ck(git('rev-parse',HEAD+'^{tree}').decode().strip()==r['tree'],'head tree')
merge=gzip.decompress((C/'tested_merge.commit.gz').read_bytes())
ck(hashlib.sha1(b'commit '+str(len(merge)).encode()+b'\0'+merge).hexdigest()==r['tested_merge'],'tested merge digest')
ck(merge.startswith(('tree '+r['tree']+'\n').encode()),'tested merge tree')
ck(f"Build completed successfully ({r['lake_jobs']} jobs)." in s,'build status')
built={}
printed={}
for i,l in enumerate(s.splitlines(),1):
 m=re.search(r'\bBuilt (Bgs(?:\.[A-Za-z0-9_]+)*)(?:\s|$)',l)
 if m: built.setdefault(m[1],[]).append(dict(line=i,raw=l))
 m=re.search(r"info: (\S+\.lean):([0-9]+):[0-9]+: '([^']+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)",l)
 if m:
  axioms=m[4].split(', ') if m[4] else []
  printed.setdefault(m[3],[]).append(dict(line=i,raw=l,source='formalization/'+m[1],axioms_raw=axioms))
ck(len(built)==r['built_project_modules'],'built module count')
reg=read('record/claims.json');ck(sha(reg)==r['claim_registry_sha256'],'registry digest')
rows={c['id']:c for c in json.loads(reg)['claims']}
mappingraw=(A/'lean_constituents/constituent_mapping.json').read_bytes()
old=json.loads(mappingraw)
def att(d):
 p=d['source']; n=d['declaration']; source=read(p)
 ck(sha(source)==r['module_sha256'].get(p)==d['source_sha256'],'source mismatch '+p)
 module=p.removeprefix('formalization/').removesuffix('.lean').replace('/','.')
 ck(module in built,'module not built: '+module)
 t=source.decode()
 ck(d['statement'] in t,'named source statement mismatch: '+n)
 name=n.rsplit('.',1)[-1]
 ck(re.search(r'^(?:noncomputable )?(?:theorem|lemma|def) '+re.escape(name)+r'(?=\s|\()',t,re.M) is not None,'declaration not found: '+n)
 ck(n.rsplit('.',1)[0] in re.findall(r'^namespace (\S+)',t,re.M),'namespace mismatch '+n)
 hits=printed.get(n,[])
 ck(all(x['source']==p for x in hits),'wrong module axiom disclosure '+n)
 classification=('statement_definition_built_not_proof' if d['kind']=='def' else 'named_theorem_exact_axiom_print' if hits else 'named_theorem_in_built_source_no_individual_print')
 return {**d,'module':module,'historical_compiled_source':True,'module_build_lines':built[module],'axiom_disclosure_lines':hits,'receipt_classification':classification}
oldclaims=[]
for c in old['claims']:
 ck(c['claim_id'] in rows,'missing historical claim')
 ck(all(d['source'] in rows[c['claim_id']]['formalization'] for d in c['declarations']),'missing direct link')
 ck(sha(read(c['primary_source']))==c['primary_source_sha256'],'primary mathematical source drift: '+c['claim_id'])
 ck(sha(json.dumps(rows[c['claim_id']],sort_keys=True,ensure_ascii=False).encode())==c['claim_contract_sha256'],'claim contract drift: '+c['claim_id'])
 oldclaims.append(dict(claim_id=c['claim_id'],primary_source=c['primary_source'],primary_source_sha256=c['primary_source_sha256'],claim_contract_sha256=c['claim_contract_sha256'],scope_class=c['scope_class'],precise_match=c['precise_match'],missing_or_unmapped=c['missing_or_unmapped'],declarations=[att(d) for d in c['declarations']]))
def decl(f,n):
 p='formalization/Bgs/'+f+'.lean'; b=read(p); t=b.decode()
 m=re.search(r'^(?:noncomputable )?(theorem|lemma|def) '+re.escape(n)+r'(?=\s|\()',t,re.M); ck(m,'missing declaration '+n)
 ns=re.findall(r'^namespace (\S+)',t[:m.start()],re.M)[-1]
 end=t.find(':= by',m.end()) if m[1]!='def' else t.find('\n\n',m.end())
 if end==-1: end=t.find(':=',m.end())
 ck(end>=0,'declaration end '+n)
 return att(dict(source=p,source_sha256=sha(b),declaration=ns+'.'+n,kind=m[1],line=t[:m.start()].count('\n')+1,statement=t[m.start():end].strip()))
def claim(cid,scope,loc,match,missing,ds=(),allow_unregistered=False):
 c=rows[cid]; src=c['source']; source=read(src)
 names=[decl(f,n) for f,n in ds]
 ck(allow_unregistered or all(d['source'] in c['formalization'] for d in names),'unregistered declaration mapping')
 return dict(claim_id=cid,claim_state=c['state'],claim_title=c['title'],registered_formalization=c['formalization'],primary_source=src,primary_source_sha256=sha(source),claim_contract_sha256=sha(json.dumps(c,sort_keys=True,ensure_ascii=False).encode()),source_locator=loc,scope_class=scope,precise_match=match,missing_or_unmapped=missing,declarations=names)
new=[
 claim('BGS-TRACE-1004','unknown_unlinked','Introduction and Sections 1–4','No registered Lean source; no direct named module identified by source/claim-id searches.','Conditional grid-energy decomposition, filtered-field liminf and one-threshold equivalence remain mathematical arguments, not formalized proof evidence.'),
 claim('BGS-FM-021','unregistered_statement_only','Sections 1,3,4','Built Fm021Statement explicitly defines six project conclusions as Props and separate OPEN pair target, without proof.','Registry has no direct formalization link; add only a typed non-proof statement reference, never an ordinary full proved claim link. No actual constant-gap, ramp or marked cancellation theorem established by these definitions.',[('Fm021Statement',n) for n in ('fm021_mixing','fm021_powers','fm021_trace_ramp','fm021_cyclic_ramp','fm021_marked_bound','fm021_marked_sum_bound','fm021_pair_target')],True),
 claim('BGS-FM-022','unknown_unlinked','Sections 1–5','No registered Lean source and no named formal theorem identified.','Actual fixed coupling norm Q→0, alias-safe norm estimate, exact reverse-cyclic removal and band uniformity not certified.'),
 claim('BGS-TRACE-002','general_exact_constituent','Theorem 2 (10), Fourier trace identity','Once finite Fourier expansion supplied, finite_weighted_trace_cycle gives exact change of coefficients to signed cycles.','No Poisson/Fourier analytic derivation of full Schwartz identity, periodization convergence, or identification of actual matrix trace spectral labels.',[('TraceBridgeFinite','finite_weighted_trace_cycle')]),
 claim('BGS-TRACE-003','general_exact_constituent','Corollary 3 (15)–(16)','Finite weighted discrepancy and uniform-bound theorems are direct triangle inequality core under explicit per-index bound.','No formal limit theorem for expectations or complete band-limited statistics identity; need TRACE002 analytic bridge.',[('TraceBridgeFinite','finite_weighted_trace_discrepancy'),('TraceBridgeFinite','finite_weighted_trace_uniform_bound')]),
 claim('BGS-TRACE-010','finite_or_scalar_constituent','Section 1 theorem 1 after (3)','Exact scalar lower constant 1/1024 for a=1/8,b=1/4.','Asymptotic deterministic cubic obstruction, higher-order absolute obstruction and signed cancellation proofs not encoded. Other declarations in shared TraceFiniteAudit not asserted as this claim.',[('TraceFiniteAudit','scalar_cubic_lower_constant')]),
 claim('BGS-TRACE-014','general_exact_constituent','Sections 2–4, C6/C7/C8','Exact clock alternant sign/zero ratio, denominator nonzero, low characters arithmetic, dimension comparison, clock power trace and lattice count.','Weyl character formula application, conjugacy measure/channel Schur decomposition and all-order induced operator norm C1 not encoded. A complete clock moment-channel obstruction is not established by these constituent lemmas.',[('Mathlib/ClockCharacter',n) for n in ('clock_den_ne_zero','clock_alternant_ratio','clock_low_characters','clock_two_copy_max','dim_ge_of_sq','clock_trace_pow_N','lattice_count')]),
 claim('BGS-TRACE-081','general_exact_constituent','O1, O2, O5, O10, O13','Exact arbitrary-size tensor flatness/unitarity/period, preserved flatness/reversal norm for column phase family, trace estimates and long resonance form-factor lower bound in stated ranges.','Generic phase simple-spectrum existence and actual spacings/local process O3/O4 not formalized; constructed comparator, not native map.',[('Mathlib/FlatTensor',n) for n in ('flatA_entry_normSq','flatA_unitary','flatA_pow_period')]+[('Mathlib/FlatPerturb',n) for n in ('flatU_entry_normSq','norm_reversalB_flatU','flatU_trace_pow_le','flatU_form_factor_ge')]),
 claim('BGS-FM-009','general_exact_constituent','Necessary trace obstruction, finite Laurent section','Exact required vanishing of commutator cube under explicit transpose-conjugacy and invertible Q,Qprime assumptions. Cat S³−I=14 B, integer determinant −196, unit modulo coprime N.','Actual original A_N,M_N nonzero commutator cube all odd N≠7, cyclotomic certificate, N=7 exception and algebraic-only antiunitary condition not encoded by these identities. Do not claim full actual symmetry result.',[('Fm009TraceObstruction','trace_cube_eq_zero_of_common_reversor'),('Fm009CubeArith','S_cube_sub_one'),('Fm009CubeArith','det_S_cube_sub_one'),('Fm009CubeArith','det_unit_of_coprime')]),
 claim('BGS-TRACE-082','general_exact_constituent','M1 return recurrence and M2 singular plateau','General ring-module coherent-part and memory recurrences for idempotent D; finite-dimensional HS contraction and actual off-diagonal equality witness for r<N with U unitary. M2 exact substantive result.','M1 analytic inverse-resolvent Schur identity and M3 comparator spectral conclusions not shown by these declarations. Do not infer native spectral statistics.',[('Mathlib/CoherenceMemory','coherent_part_formula'),('Mathlib/CoherenceMemory','return_memory_recurrence'),('Mathlib/CoherenceMemory','coherence_plateau_hs')])
]
# exact narrow historical counts, separate occurrences and names
from collections import Counter
def summary(cs):
 ds=[d for c in cs for d in c['declarations']]
 return dict(claims=len(cs),declaration_link_occurrences=len(ds),unique_names=len({d['declaration'] for d in ds}),modules=len({d['module'] for d in ds}),classification=dict(Counter(d['receipt_classification'] for d in ds)))
out=dict(schema='bgs-exact-historical-declaration-receipt-v1',head=HEAD,tested_merge=r['tested_merge'],tree=r['tree'],job_url=r['job_url'],archived_receipt_sha256=sha(rbytes),archived_log_sha256=sha(raw),cycle3_mapping_sha256=sha(mappingraw),scope='historical exact-head source/build/individual axiom print when present; no proof coverage beyond named proposition or current CI inference',cycle3_summary=summary(oldclaims),additional_summary=summary(new),cycle3=oldclaims,additional=new)
serial=json.dumps(out,ensure_ascii=False,indent=2)+'\n'
if args.check: ck(args.artifact.read_text()==serial,'receipt contents changed')
else:args.artifact.write_text(serial)
print('PASS',out['cycle3_summary'],out['additional_summary'])
