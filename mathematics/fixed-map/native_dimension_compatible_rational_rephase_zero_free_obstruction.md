# Dimension-independent rational primitive phase compatibility: rigidity threshold and approximate determinant countermodel (exact finite closure excluded)

**Stable claim:** BGS-TRACE-1232

**Independently audited nonnative comparison and rigidity theorem.** Keep the actual W6 primitive operators T_(gamma,N), actual action S_gamma, same fixed map and 41^n tower. Consider only dimension-independent primitive action shifts Delta S_gamma (nonphysical comparison), eta_(gamma,N)=e(N Delta S_gamma), e(s)=exp(2pi i s), protected individually eta=1 once d_gamma<q_N=floor(log N/P). These necessarily have 41-power rational denominators controlled by actual half pressure. We prove:
- rigidity if the shifts of long primitive actions are smaller than e^(−alpha d), alpha>P: all long shifts vanish in R/Z and the rephased comparisons eventually identical to literal.
- nevertheless for all sufficiently large tower dimensions simultaneously there exist rational dimension-independent shifts obeying exact cross-level power law and all protected primitive phases, retaining all primitive amplitude/matched data, whose Euler determinant germ has EXACTLY the zero set of a finite unitary comparison with exact native pressure prefix, same determinant and vanishing canonical band, on a fixed analytic disk >1. Its rephased trace coefficients differ from that unitary trace sequence by O(d exp(−c d)) at every unprotected period, zero at protected ones. The determinant differs by a small analytic zero-free factor, and can be chosen **provably NOT a degree-N characteristic polynomial**. Thus this is an approximate secular closure/information barrier, NOT an exact cross-tower unitary countermodel and NOT the literal map. Exact finite polynomiality at every dimension is a substantially stronger coupled constraint that has not been defeated. No numerical marked W17 cap asserted for this new digit-consistent comparison.

Inputs: actual primitive pressure amplitude disk and repeat bound §§1–2 of native_primitive_rephasing_exact_matched_zero_canonical_obstruction.md (double independently audited), actual full pressure-prefix zero-canonical comparison there with q+K extension, actual exact determinant germ W6. The new construction uses discrete 41-root convex rounding rather than arbitrary continuous phase choice, preserving dimension compatibility.

## 1. Exact denominator bound and small-shift rigidity

For primitive period d put
    n_*(d)=ceil(P(d+1)/log41).
Then d<q_(41^n) iff n>=n_*(d) (floor(log N/P)>=d+1). If protected eta_(gamma,41^n)=1 for every such level, in particular 41^n_* Delta S_gamma is integer, so
    Delta S_gamma mod1 ∈ 41^(−n_*(d)) Z/Z.                  (1)
Conversely (1) is exactly sufficient for all protected phases1. A nonzero such shift has circle distance to zero >=41^(−n_*) >=41^-1 exp(−P(d+1)). Thus if |Delta S_gamma|_T<=C exp(−alpha d) uniformly for large d and alpha>P, all sufficiently long primitive shifts are zero exactly. The remaining finitely many primitive orbits have bounded periods, hence by protection all phases eventually1 across the tower, so the whole rephased determinant germ is then identical to native. This is a sharp elementary denominator-scale obstruction, not a rigidity conclusion for general shifts: at Heisenberg periods d~N the allowed root grid for eta_(gamma,N) may still be extremely fine, about N exp(−Pd). No analytic regularity of shifts assumed.

## 2. Discrete polygon rounding lemma

Let a_i complex side values and for each a_i a prescribed unit number v_i defining the p=41 roots allowed for eta_i via eta_i^p=v_i. The convex hull of {a_i eta_i: eta_i^p=v_i} is a rotated regular p-gon inscribed in circle radius |a_i|; it contains centered disk of radius |a_i| cos(pi/p). Consequently every complex target T of modulus <=cos(pi/p) sum_i |a_i| lies in the Minkowski sum of these convex hulls. There is a choice of one vertex per polygon with resultant within 4 max_i |a_i| of T.

Proof of last assertion: take an extreme point of the compact nonempty slice of the product polytopes defined by the two real linear equations sum x_i=T. The minimal face at any nonvertex factor has dimension >=1. If sum of dimensions of minimal faces exceeds2, linear dependencies of their direction spaces under the sum map give a nonzero direction inside the slice with both signs feasible locally (each point relative interior of its minimal face), contradiction to extreme point. Thus at most two nonvertex components. Round each to any vertex, change of complex sum at most the sum of two diameters <=4 max |a_i|. Exact attainment not guaranteed; this is crucial for the final scope.

## 3. Compatible construction for every large tower dimension simultaneously

Fix a sufficiently large base level n0 so that actual primitive pressure/trace norm estimates from the earlier rephasing proof hold uniformly for all N>=41^n0. For each such N choose the exact comparison spectrum V_N from that proof, matching native p_m for m<q_N, zero target p'_m for q_N<=m<q_N+K for a sufficiently large fixed K, and canonical energy o(1). Its determinant equals actual and |p'_m|<=N for all m. The construction extended native Toeplitz Gram by K zero moments and used smooth exact sum-zero correction of equal-spacing segments; audited. We may choose these comparison spectra independently by dimension; later only the primitive phase shifts must be tied across dimensions. Choose their tiny exact-level generic perturbations as specified in §5 below.

Assign primitive shifts in increasing period d. For fixed d, all earlier periods already assigned across the whole tower. At active levels n0<=n<n_*(d) (where d>=q_N), exactly the earlier rephased repeats contribute I_d(N). Uniform bound from actual stability sum and phase-independent trace-power estimates:
   |I_d(N)|<=C exp(Cd/N²).
At protected levels n>=n_*(d) set eta_gamma=1 for period d (all smaller periods also protected there). For the finitely many active levels, choose eta_gamma,n in **descending** order from n_*(d)−1 to n0. At level n, the allowed roots are constrained by
    eta_gamma,n^41=eta_gamma,n+1,
already specified at higher level. Take a_gamma,N = d Tr T_(gamma,N). Actual primitive polygon radius
    S_d(N)=sum_gamma |a_gamma,N| >= c exp[(P−C/N²)d]
for all d>=q_N, and max side <=C d exp(−c0 d), with c0=(log lambda)/2−.0002>0, by actual positive half-pressure partition and |alpha_gamma|<=lambda^(-d/2)(1+.0002)^d. All constants uniform N large enough,d>=q_N, including d≫N². As in earlier proof choose K fixed sufficiently large so, for d>=q_N+K,
    cos(pi/41) S_d(N) >= N+|I_d(N)|;
ratio |I|/S exponentially small in d, and at first d=q_N+K leading radius c e^{P(K−1)} N can be made larger than 4N uniformly N sufficiently large. In transition q_N<=d<q_N+K target p'_d=0 and radius≫|I_d|. Thus in both cases the desired first sum p'_d−I_d is in the Minkowski disk of allowed 41-vertex polygons. Apply §2 to obtain choices eta_gamma,n with
   | Σ_gamma a_gamma,N eta_gamma,n −(p'_d(N)−I_d(N))|
                      <= C d exp(−c0 d).                   (2)
This preserves all eta choices at larger n by the exact taking-root constraint. After reaching n0, choose rational Delta S_gamma=a/41^{n_*(d)} realizing eta_gamma,n0: that phase is a 41^{n_*−n0}th root, so such integer a exists; all higher assignments equal its powers exactly. For d with n_*(d)<=n0 simply choose shift0. Choices at lower unconsidered levels defined by same Delta S, irrelevant. Process all periods inductively, each involving finitely many tower levels and finitely many primitive orbits. This yields one dimension-independent Delta S per actual primitive, not a separate phase choice by N.

Rephased trace coefficients from exact primitive repeat formula satisfy for every N>=41^n0
    p_hat_d(N)=p'_d(N)=p_d(N) for d<q_N,                 (3)
because all contributing periods <=d protected exactly; and
    |p_hat_d(N)−p'_d(N)|<=C d exp(−c0 d) for d>=q_N.     (4)
There is no error accumulation in (4): at each period step subtract its EXACT previously assigned repeat subtotal I_d (including any previous errors relative target), then approximate only the current desired first sum by (2). All constants uniform across dimensions. Actual action repeat compatibility exactly preserved in the comparison phases, since for every orbit eta_(gamma,N)=e(N Delta S_gamma) and powers at integer auxiliary dimensions are intrinsically defined. However no quantitative W17 marked sum guaranteed under these particular discrete polygon choices, unlike the independently rephased random-reserve comparator.

## 4. Exact zero set despite nonexact finite characteristic polynomial

For each N the rephased primitive determinant Euler product defined initially near0 converges as in native W6, with same modulus bounds, and its logarithm coefficients −p_hat_d/d by repeat law. The comparison unitary determinant of V_N has coefficients −p'_d/d in its logarithm near0. Thus
   D_hat_N(z) = det(I-z V_N) exp(E_N(z)),
   E_N(z)=−sum_{d>=q_N} (p_hat_d−p'_d) z^d/d.              (5)
Initially analytic-germ identity with normalized constant1. By (4), E_N analytic on |z|<exp(c0), and uniformly on every fixed disk |z|<=R<exp(c0),
    ||E_N||_infty <= C_R (R exp(−c0))^{q_N}->0.
In particular choose any 1<R<exp(c0). Equation (5) gives analytic continuation of the entire rephased Euler germ to this disk; exp(E_N) is zero-free there. Its zeros, including multiplicity, are EXACTLY the N unimodular zeros of the finite comparison determinant, not approximately close. Their product matches actual determinant via comparison construction. But the germ itself need NOT be the finite polynomial; the analytic factor may be nonconstant.

At m in canonical high band, (4) shows the rephased trace coefficient differs exponentially from actual comparison Tr V_N^m. Thus its complete tent sum N^-2 sum_m w(m/N)|p_hat_m|² tends0 just as comparison, e.g. error bounded by N^-2 O(N) * (2N+o(1)) C N e^(−cN)=exp-small. This is a comparison of rephased formal trace coefficients, not traces of a new finite unitary: only their divisor corresponds exactly to such spectrum, with small nonzero zero-free factor. All same-primitive matched determinant coefficients exactly invariant (scalar phases canceled degreewise) and same-geometric W6 weights unchanged; determinant germ overall different. No inference about actual literal statistic or exact finite closure.

## 5. Finite-polynomial constraint is substantive and can be forced to fail in the comparison

For each fixed N, among all protected dimension-independent phase shifts (1), possible eta phases of the finitely many primitive orbits of periods d<=N form a finite set. Hence possible first N rephased traces form a finite set. Newton identities determine at most one normalized degree-N polynomial from each such trace vector. Therefore there are only finitely many candidate characteristic polynomials at N that could arise if exact finite-degree closure were required. This is not a claim which of these candidates actually extend to the full trace sequence, or a cardinality bound useful in N; it is a strict discrete constraint.

At each N choose target comparison spectrum V_N in the tiny regular-level perturbation neighborhood of the dense-segment construction preserving all exact short target moments and determinant. Its real dimension >=N−2(Q0−1)−1>0 (Q0=q_N+K), derivative full rank on distinct angles as in TRACE632 §7; spectra up to finite permutation are not locally constant. Thus avoid the finitely many candidate normalized polynomials while preserving separation, vanishing canonical band, and if desired all qualitative phase exclusions via the same-level generic argument. Choices can be made independently at countably many tower dimensions before the period recursion.

For these choices, the newly constructed rephased D_hat_N is **provably not** a finite degree-N characteristic polynomial. If it were, (5) in disk R>1 would force it to have exactly the same N zeros (multiplicities) as det(I-z V_N); both constant term1, so equal that excluded target polynomial, contradiction to its first-N-trace finite candidate restriction. Therefore the zero-free factor in (5) is genuinely nonconstant and cannot be silently discarded when asserting exact finite-degree closure. Even a hypothetical lower degree polynomial impossible with N zeros here. This demonstrates the remaining coupled exact polynomial condition: unlike independent continuous primitive rephasing at each N (which can hit all p'_d exactly), dimension-compatible phases with protected prefix are discrete and exact closure is a real extra constraint. We do not resolve whether another compatible phase assignment can satisfy exact finite closure at every dimension with vanishing or divergent canonical statistic.


## 6. Exact finite-degree rigidity under exponentially summable primitive action changes

**Separate exact theorem, not a comparison construction.** At a fixed native N, let T_(gamma,N) be the literal monodromy library and rephase by arbitrary scalars eta_gamma of unit modulus. Suppose for some fixed 1<R<1/.415 the weighted alteration series satisfies
    sum_gamma |eta_gamma−1| ||T_(gamma,N)||_1 R^(d_gamma) < infinity.       (6)
If its reassigned Euler determinant germ is an exact degree-N unitary characteristic polynomial (or any polynomial of degree <=N), it is IDENTICAL to the native polynomial, so the spectrum and every trace agree exactly. No dimension compatibility or protected-prefix assumption needed for this theorem. In particular finite modifications of actual primitive phases, or any alterations with exponentially summable half-density tail as in (6), cannot change the spectrum while preserving exact finite-N unitary closure. This differs from approximate zero-set comparison: here genuine finite polynomial closure forces away the zero-free factor.

Proof. Exact W6 monodromies have individual operator norm <=.415^d uniformly, so for |z|<=R with R*.415<1 each local determinant det(I−z^d T) nonvanishing; same after scalar phase. The normalized analytic logarithm of local ratio is absolutely power-series representable,
   ell_gamma(z)=−sum_(k>=1) (eta_gamma^k−1) z^(dk) Tr(T_gamma^k)/k.
Since |eta^k−1|<=k|eta−1| and |Tr T^k|<=||T||_1 ||T||^(k−1) for trace-class T,
   sup_|z|<=R |ell_gamma(z)|
      <= |eta−1| ||T||_1 R^d / (1−R^d ||T||)
      <= (1−.415 R)^−1 |eta−1| ||T||_1 R^d.
Thus (6) gives normal absolute convergence on disk, normalized analytic sum E(z), E(0)=0. Near zero both primitive Euler products log-converge and their exact ratio equals exp E; therefore the reassigned determinant germ analytically continues on |z|<R as
    D_eta(z)=D_U(z) exp E(z).
This ratio is ZERO-FREE across the whole unit circle. The native D_U has its N roots on that circle counted with multiplicity; so the reassigned germ has the same N roots and no other roots in this disk. If its continuation is a polynomial of degree <=N, the degree must exactly N and those are all its roots; both normalized constant terms1, hence equality as polynomials. Equivalently the zero-free factor then equals1 identically on disk (and normalized E≡0). This argument does not require simplicity or a minimum spacing.

Consequences. For fixed N define s_d=Σ_(gamma:d)|eta_gamma−1| ||T_(gamma,N)||_1. If a rephase gives a genuinely different exact N-unitary polynomial, (6) must fail for EVERY R>1 within the local contraction radius; equivalently necessarily limsup_(d→infty) s_d^(1/d)>=1 (if smaller, choose R>1 below both inverse limsup and .415^-1, then geometric convergence). Thus a spectral-changing finite closure demands infinitely many long altered primitive contributions with no exponentially decaying weighted total tail. This is a necessary long-clock alteration condition, not a sufficient one or actual phase estimate.

For dimension-independent shifts eta_(gamma,N)=e(N Delta S_gamma), if
    sum_gamma |Delta S_gamma|_T Lambda_gamma^(-1/2) R^d < infinity
for one R>1, then every sufficiently large N satisfying exact finite-unitary closure is spectrally native. Indeed |eta−1|<=2pi N |Delta S|_T, actual trace norm <=C Lambda^-1/2 exp(Cd/N²), choose fixed R' with 1<R'<min(R,.415^-1) and R' exp(C/N²)<=R for large N, reducing to (6) at R'. No protected-prefix assumption needed. The earlier denominator rigidity §1 is a separate stronger pointwise criterion for rational protected shifts, forcing all long shifts exactly zero.

A further elementary exact closure test: two differing finite unitary spectra of same size have
   lim_(H→infty) H^-1 sum_(m=1)^H |Tr U^m−Tr V^m|²
      =sum_(lambda) (mult_U(lambda)−mult_V(lambda))² >=2,
by finite expansion and Cesàro geometric sums of distinct ratios. Hence an exponentially decaying (indeed o(1)) trace discrepancy at all sufficiently large clocks cannot occur between differing finite spectra. This complements §4–5: its approximate rephased sequence had an exponentially small log/trace discrepancy from its comparator and exact same divisor; finite degree closure would force equality, which the finite candidate exclusion rules out. These facts do not resolve whether a non-summable dimension-compatible rephasing can satisfy finite polynomial closure and change the spectrum (and do not bound actual native V_N). No priority claim.
