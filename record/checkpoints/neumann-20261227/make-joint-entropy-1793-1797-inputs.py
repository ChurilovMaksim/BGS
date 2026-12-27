"""Generate exact reviewed-source manifest fragment; no checkout writes."""
import hashlib,json
from pathlib import Path
root=Path(__file__).parent
def verifier(f,d):return {"file":f,"dest":d}
def comp(f,s):return {"file":f,"dest":f,"scope":s}
rows=[
{"id":"1793","proof":"native-joint-all-p-galois-phase-independence.md",
"title":"Simultaneous native p-half and all cyclotomic projective relative phase laws by distinct secular splitting fields",
"dependencies":["826","1005","1743","1745"],
"boundary":"N=41^n, actual literal p-half/Galois alternatives J=2φ(N), exact combined frequency torus. Compositum field lemma with S_N/A_N and degree≤2 intersection; equal-field comparison of genuine adjacent wall discriminants and rank correspondence, cyclotomic residue injection and first nonzero extremal-minor momentum sign correction give pairwise distinct S_N factors. Every distinguished factor independent of all others jointly, exact product projective Haar Cesàro at fixed N. No q-half mutual independence or uniform late onset, no fixed Heisenberg/pinned law.",
"evidence":["audit-native-joint-p-galois-neumann.md","audit-native-joint-all-p-q-field-distinction-arithmetic.md"],
"verifiers":[verifier("native-joint-all-alternative-replay.py","verify_neumann_native_joint_alternatives.py"),verifier("audit-native-joint-all-alternative-replay.py","verify_neumann_native_joint_alternatives_independent.py")],
"lean":["NativeJointPFieldFinite"],"companions":[],"external_dependencies":["EXT-POPESCU-2023"]},
{"id":"1794","proof":"native-joint-all-qhalf-field-distinction.md",
"title":"Actual q-half Jacobi residue tower gives alternate-only secular branch and full original-relative joint phase independence",
"dependencies":["826","1005","1743","1745","1793"],
"boundary":"Actual position half-character and combined Galois/momentum signs at every N=41^n. True open Jacobi, simple F41 base residues, derivative −2η mod η², Tate gluing with all native normalized gaps below e, selected degree4/5 pair has no rationally parallel native difference and no third rational-collinear alternative; real toric scale simple alternative-only local pair branch, verified extremal 5-adic minors. Original S_N field distinct from every q-half splitting field (degree≤N!), implying original projective torus independent of complete all 4φ(N)−1 alternatives' joint late closure. Does not assert all q-half factors are mutually independent, full q-half S_N, uniform finite-clock onset, or actual pin law.",
"evidence":["audit-native-joint-all-p-q-field-distinction-arithmetic.md","audit-native-joint-all-qhalf-field-distinction-deck.md"],
"verifiers":[verifier("native-joint-all-alternative-replay.py","verify_neumann_native_joint_alternatives.py"),verifier("audit-native-joint-all-alternative-replay.py","verify_neumann_native_joint_alternatives_independent.py")],
"lean":["NativeQHalfResidueFinite"],"companions":[],"external_dependencies":["EXT-POPESCU-2023"]},
{"id":"1795","proof":"native-joint-late-alternative-extremes.md",
"title":"Ordered late native alternative extremes, canonical ensemble concentration and nonlinear original-intensity estimator obstruction",
"dependencies":["1793","1794","1740"],
"boundary":"First fixed-N common integer Cesàro clock, then N→∞, literal s=Nτ. J=2φ(N) actual p-half/Galois projective factors iid intensity X=|Σ independent circular phases|²/N under joint late law. Uniform tilted two-dimensional Fourier local CLT gives moderate tails at log J+fixed t, Gumbel/Poisson extremes and ensemble mean CLT; positive canonical-offset energy concentrates by moments ≤r! and independent factors (not independent clocks). Full original-vs-all-alternative late closure gives exact L² optimal nonlinear estimator risk 1−1/N and best fixed-ε success limit 1−e^-2ε; continuous estimators actual Cesàro, arbitrary measurable estimators Haar-product law only. No uniform late onset, late canonical variance claim, Heisenberg or M=0.",
"evidence":["audit-native-joint-late-extremes-estimator-arithmetic.md"],
"verifiers":[verifier("audit-native-joint-late-extremes-replay.py","verify_neumann_native_joint_late_extremes.py")],
"lean":["NativeJointLateMomentFinite"],
"companions":[comp("native-joint-late-nonlinear-readout-obstruction.md","Exact L² product-Haar original intensity estimator and best ε-success obstruction; genuine Cesàro for continuous functions only, no original clock input or M=0.")],"external_dependencies":[]},
{"id":"1796","proof":"native-conditioned-moment-entropy-pin-envelope.md",
"title":"Sharp entropy-scale conditional scalar Haar moment pin envelope and all-orders positive-moment sensitivity barrier",
"dependencies":["522","1613","1760"],
"boundary":"Actual genuine affine compatible grid Δ_m=λ^m+λ^-m−2, unnormalized trace-square intensity, m/N→c. Haar rank a_{N,r}≤r!, relative a/r!→1 uniformly r≤CN by primary Schensted LDS count. Conditional scalar Haar upper at r≈Hm with log error o(N) gives pin upper HcN; under uniform canonical band gives at most 4H, not target 8/3. Sharp exact envelope inf_r(Δ a_r)^(1/r)/N→Hc and sup_r (bN)^r/a_r=e^(bN+o(N)); abstract tables/contamination show the entire approximate relative hierarchy cannot detect below entropy threshold. No actual fixed physical Haar estimates, no native realization counterexample; distinguish scalar hierarchy from complete superoperator topology.",
"evidence":["audit-native-conditioned-moment-entropy-neumann.md","audit-native-conditioned-moment-entropy-pin-envelope-deck.md","schensted-linear-haar-moment-source-attribution.md"],
"verifiers":[verifier("native-conditioned-moment-entropy-replay.py","verify_neumann_conditioned_moment_entropy.py")],
"lean":["ConditionedMomentEntropyFinite"],"companions":[],"external_dependencies":["EXT-SCHENSTED-1961-LDS"]},
{"id":"1797","proof":"native-complete-channel-absolute-pin-information-barrier.md",
"title":"Exact complete-channel trace-norm no-pin-gain for uniform and positively marked native compatible averages",
"dependencies":["522","1613","1760","1796"],
"boundary":"Actual complete balanced channels all degrees r and any clock/coupling, true invariant rank a_{N,r}; ordinary trace norm ≥HS²≥N^{2r}/Δ−a. Any correct absolute norm-to-scalar plus uniform atom positivity bound no better than N². Relative error exp(o(N)) at m/N→c forces limsup r logN/N≤Hc by normalized intensity moment monotonicity; isometric lower-degree reduction for absolute errors only. Positive marked companion any p*>0 forces resulting numerical pin bound ≥N a^(1/(2r)), impossible O(N) at any growing r; minimizes Σp²/p* exactly 2/(√Δ+1). Actual same-deck cyclic innovation enumeration for sparse exceptional calendars ℓ=o(m) gives subexponential cluster size, fixed-physical β derivative sufficient test admits only reference. Does not exclude scalar signed cancellation, signed arbitrary marks, genuine matrix locking by interference, or fixed-degree marked improvement.",
"evidence":["audit-native-complete-channel-absolute-pin-neumann.md","audit-native-complete-channel-absolute-pin-deck.md","audit-native-weighted-complete-pin-method-deck.md"],
"verifiers":[verifier("native-complete-channel-absolute-pin-replay.py","verify_neumann_complete_channel_absolute_pin.py"),verifier("native-weighted-complete-pin-replay.py","verify_neumann_weighted_complete_pin.py")],
"lean":["ConditionedCompletePinFinite"],
"companions":[comp("native-weighted-complete-pin-method-obstruction.md","All nonnegative marks growing-degree no-gain; geometric collision-to-pin optimization and actual same-deck sparse-calendar cyclic innovation entropy obstruction. Not arbitrary signed marks or lower bound on actual matrix distance.")],"external_dependencies":[]}
]
extras=["schensted-entropy-external-registry-snippets.json"]
files=set(extras)
for row in rows:
 files.add(row['proof']);files.update(row['evidence'])
 files.update(v['file'] for v in row['verifiers'])
 files.update(f+'.lean' for f in row['lean'])
 files.update(c['file'] for c in row['companions'])
missing=[f for f in files if not (root/f).is_file()]
if missing:raise SystemExit('Missing exact provenance: '+', '.join(missing))
sha={f:hashlib.sha256((root/f).read_bytes()).hexdigest() for f in sorted(files)}
out={"freeze_approved":False,"note":"Exact reviewed source fragment for integration after previous frozen head; root/exterior still decide branch and exact CI. All analytic sources independently PASS, finite Lean constituent identities only. New Schensted identity/cache additions required; existing EXT-POPESCU leaf direct uses 1793/1794 and transitive closure update. The 1794 arithmetic audit covers 092396fe original plus sole generic-slice correction reviewed exactly by deck audit at final hash 7ee72840.","claims":rows,"external_registry_snippets":"schensted-entropy-external-registry-snippets.json","literature_evidence":["schensted-linear-haar-moment-source-attribution.md"],"sha256":sha}
(root/"joint-entropy-1793-1797-reviewed-inputs.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
print('PASS',len(rows),'claims',len(files),'source hashes')
