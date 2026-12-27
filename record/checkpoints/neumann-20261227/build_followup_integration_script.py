"""Local-only generation of the follow-up integration script from reviewed
TRACE1777 schema. Does not read or write a repository."""
from pathlib import Path
import hashlib,pprint,json
D=Path(__file__).parent
base=(D/'neumann_integrate_inverse_winding.py').read_text()
proofs=['native-two-moment-cubic-inverse.md','native-single-moment-exact-inverse.md','native-symbolic-prime-finite-budget.md','native-single-moment-metric-inverse.md']
auds=['audit-native-two-moment-cubic-inverse.md','audit-native-single-moment-exact-inverse.md','audit-two-single-moment-gibbs.md','audit-symbolic-prime-finite-budget-alt.md','audit-native-single-moment-metric-inverse.md','audit-native-single-moment-metric-gibbs.md']
verifiers=[('native-two-moment-cubic-replay.py','verify_neumann_two_moment_cubic.py'),('audit-native-two-moment-cubic-replay.py','verify_neumann_two_moment_cubic_independent.py'),('audit-native-single-moment-exact-replay.py','verify_neumann_single_moment_exact.py'),('symbolic-prime-finite-budget-replay.py','verify_neumann_symbolic_prime_finite_budget.py'),('audit-native-single-moment-metric-replay.py','verify_neumann_native_singleton_metric.py')]
lean=['NativeTwoMomentCubicFinite','SymbolicPrimeFiniteBudgetArithmetic','NativeSingletonMetricArithmetic']
spec=[
 ('1778',proofs[0],proofs[0],'Native two-moment fixed-physical linear inverse and exact single-moment algebraic projective identification',['522','826','1609','1740','1770','1777'],
 'Native centered 32-carrier same-support scores, common bare, every N=41^n. Exact first two complete one-step tensors determine algebraic scores modulo half deck at arbitrary nonzero common algebraic beta by LW; the actual native cubic first-entry witness, including N=41 modulo alias gate, selects the compatible parity sign product. Quantitative fixed small physical tau linear score and full-adjoint affine matching from first two complete tensors under native amplitude, mass and explicit precision gates; calibrated full-adjoint root/add/W1 precisions o(N^-3/2), o(N^-2), o(N^-1). A separate exact singleton algebraic companion extracts J1/J2 from first and projected second analytic derivatives of one complete adjoint moment and uses the same cubic witness. Exact singleton is not numerical singleton inversion; no actual Heisenberg-to-pin transfer or pinned limit.',
 [v for _,v in verifiers[:3]],[lean[0]],auds[:3],['EXT-POPESCU-2023']),
 ('1779',proofs[2],proofs[2],'Finite symbolic prime Frobenius coefficient uniqueness budget and all-Gauss-place improvement',['1772'],
 'Fixed N,m; exact common symbolic deformation and known labels, discriminant-cleared admissible integral coefficient class with explicit bounded B. Product of good primes >(2B)^(field degree) suffices for one chosen Gauss place per prime; >2B suffices when every Gauss place is reduced and the fixed pin splitting field is unramified as proved via separable-residue Hensel. Exact finite uniqueness, not numerical modular reconstruction or a practical/optimal Heisenberg-band budget. Archimedean error has no modular continuity. No pinned spectral limit.',
 [verifiers[3][1]],[lean[1]],[auds[3]],[]),
 ('1780',proofs[3],proofs[3],'Native single complete first one-step adjoint moment linear metric inverse at literal physical coupling',['826','1609','1740','1770','1777','1778'],
 'Actual native centered fixed 32-carrier common bare, literal tau=10^-80, high tower N=41^n>=10^40, bounded centered Hermitian comparison mass <=10, no algebraicity. Single complete normalized-HS adjoint operator error eps<=10^-246. Explicit uniform-N dist(h,Hg)<=2*10^51|tau|^-2 eps from low-probe covariance extraction, triangular complex Laurent inverse and cubic sign gate. Calibration and coefficient Duhamel only: root/add/W1 precision o(N^-5/2), o(N^-3), o(N^-2). No direct full-adjoint individual-atom recovery from one mixture; no stronger two-moment rates, no numerical derivative, no native BGS proof or Heisenberg-to-pin transfer.',
 [verifiers[4][1]],[lean[2]],auds[4:],[])]
companions=[('1778',proofs[1],proofs[1],'Exact single complete adjoint moment at nonzero common algebraic coupling, analytic derivative projections and native cubic witness; no metric singleton assertion.')]
allfiles=proofs+auds+[p for p,_ in verifiers]+[p+'.lean' for p in lean]
# Hash identities are cross-checked against the independent reviewed manifest.
manifest=(D/'registry-native-followup-1778-1780.md').read_text()
shas={p:hashlib.sha256((D/p).read_bytes()).hexdigest() for p in allfiles}
for p,h in shas.items():
 if h not in manifest or p not in manifest: raise RuntimeError('No matching reviewed manifest hash: '+p)
config='\n'.join(k+' = '+pprint.pformat(v,width=110,sort_dicts=False) for k,v in [('PRIMARY_SHAS',shas),('SPEC',spec),('COMPANIONS',companions),('VERIFIERS',verifiers),('AUDITS',auds),('LEAN',lean)])+'\n\n'
start=base.index('PRIMARY_SHAS =');stop=base.index('GUARD =',start)
s=base[:start]+config+base[stop:]
s=s.replace('TRACE-1770--1777 after TRACE-1765','TRACE-1778--1780 after TRACE-1777').replace('neumann_native_inverse_coherent_winding_20261227','neumann_native_inverse_followup_20261227')
s=s.replace("range(1760,1766)","range(1770,1778)").replace('Expected TRACE1760–1765 base absent','Expected TRACE1770–1777 base absent')
s=s.replace('Independent mathematical review of exact scoped inverse, transport, or winding proof. Finite replays and Lean verify only listed constituent finite identities. Actual-native, general deterministic, and NONNATIVE comparators are distinguished; no literal BGS conclusion.','Independent mathematical review of exact scoped inverse or symbolic prime coefficient uniqueness proof. Finite replays and Lean verify only listed constituent finite identities and numerical gates; no literal BGS conclusion.')
s=s.replace('Independent actual one-step/prime-clock inverse and coherent winding results','Independent actual native two-/single-moment inverse and finite symbolic prime budget')
s=s.replace('exact calibrated inverse and coherent signed winding scope','native two-/single-moment inverse and finite symbolic prime budget')
# Replace top-level scope snippets, not any historical content.
a=s.index(' snippets={');b=s.index('\n for p,snip in snippets.items():',a)
snippets={
 'RESEARCH.md':'**Native two-/single-moment inverse and finite symbolic prime budget:** TRACE-1778–1780 sharpen complete one-step native identification and calibrated stability, and quantify exact bounded symbolic coefficient uniqueness. These require actual one-step or exact symbolic input; no pinned scalar limit follows.',
 'mathematics/results.md':'[TRACE-1778](fixed-map/native-two-moment-cubic-inverse.md), [TRACE-1779](fixed-map/native-symbolic-prime-finite-budget.md), [TRACE-1780](fixed-map/native-single-moment-metric-inverse.md) give exact/metric native inverse refinements and finite symbolic prime Frobenius coefficient uniqueness, with stated input hypotheses and thresholds.',
 'mathematics/open_questions.md':'**Actual pin inputs remain open:** The stronger native one-step exact and metric inverse conditions in TRACE-1778 and TRACE-1780 are not inferred from Heisenberg-time conditional moments. TRACE-1779 gives only an exact fixed-N, fixed-return finite symbolic uniqueness budget, not numerical prime reconstruction or Heisenberg-band feasibility.',
 'formalization/README.md':'[NativeTwoMomentCubicFinite](Bgs/NativeTwoMomentCubicFinite.lean), [SymbolicPrimeFiniteBudgetArithmetic](Bgs/SymbolicPrimeFiniteBudgetArithmetic.lean), [NativeSingletonMetricArithmetic](Bgs/NativeSingletonMetricArithmetic.lean) provide constituent exact finite carrier, divisibility and numerical threshold gates, not full formalizations of the analytic inverse or algebraic norm argument.'}
s=s[:a]+' snippets='+pprint.pformat(snippets,width=115,sort_dicts=False)+s[b:]
# External graph-only change, same accepted pinned source contract.
a=s.index(' populations={');b=s.index(' for k,description in scopes.items():',a)
s=s[:a]+''' populations={'EXT-POPESCU-2023':{'BGS-TRACE-1778'}}
 assert 'Theorem 3.2' in active['EXT-POPESCU-2023']['locator'] and 'Corollary 3.2' in active['EXT-POPESCU-2023']['locator']
 scopes={'EXT-POPESCU-2023':'Already pinned v2 Theorem 3.2/Corollary 3.2: equality of one or two complete finite algebraic-frequency adjoint moment families at common nonzero algebraic dimensionless coupling implies entire analytic identity after collecting frequencies; analytic first/second coefficient projections recover ideal invariants and native cubic sign witness excludes ambiguity. No quantitative transcendence or numerical differentiation. Reviews: audit-native-two-moment-cubic-inverse.md, audit-native-single-moment-exact-inverse.md, audit-two-single-moment-gibbs.md.'}
'''+s[b:]
s=s.replace('TRACE-1770--1777','TRACE-1778--1780').replace('metadata_cache_refresh_20261227_trace1777','metadata_cache_refresh_20261227_trace1780').replace('registry_metadata_20261227_trace1777.json','registry_metadata_20261227_trace1780.json').replace('already pinned Popescu and Zagier','already pinned Popescu').replace('and Zagier\n # qualitative PNT (p.705)','')
# Verify frozen base or explicit reviewed later prefix, no hidden application to
# predecessor checkout: all 1770..1777 claimed and current pointer exact.
needle=" pointer=load('literature/metadata_audit.json');prior=pointer['cache'];cache=load(prior)"
s=s.replace(needle,needle+"\n if not prior.endswith('registry_metadata_20261227_trace1777.json'):raise RuntimeError('Expected exact TRACE1777 frozen metadata base; rebase/review this script if later metadata changed')")
# Preserve exact Lean proof bytes, avoid altering line endings/tail unnecessarily.
s=s.replace("(w/(f+'.lean')).read_text().rstrip()+'\\n'","(w/(f+'.lean')).read_text()")
out=D/'neumann_integrate_native_followup_1778_1780.py';out.write_text(s)
compile(s,str(out),'exec')
print(out.name,hashlib.sha256(out.read_bytes()).hexdigest())
