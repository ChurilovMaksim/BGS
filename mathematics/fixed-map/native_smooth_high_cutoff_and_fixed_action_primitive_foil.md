# Finite-band native primitive resampler and fixed-action algebraic obstruction

**Registry:** BGS-TRACE-1582.


**Status.** Part I gives a genuinely native, uniform compact-band reduction of the full bounded circular DLR residual, avoiding divergent Abel compensation. Part II is a synthetic fixed-action primitive system; it is not the Anosov geometric orbit system and is not a counterexample to the literal native map. Its purpose is to show exactly why the available scalar same-orbit collision data and full signed corrected determinant reconstruction cannot imply Gibbs invariance, even when the primitive actions are fixed across the full 41-adic tower. Only the finite scalar kernels are formalized; the analytic argument is separate.

## I. Smooth finite-canonical-band purification of the actual DLR reference

Let X be any deterministic N-label spectrum on the circle T_N (length N), with a single uniform common origin s. Fix a bounded interval I and nonnegative compactly supported Lipschitz φ. Define f_N(x)=log|1−e(x/N)| away from zero (e(t)=exp(2πit)). Its Abel Fourier expansion is −sum_{m≥1} cos(2πmx/N)/m. The exactly circular exterior log weight for one replacement particle y in I is

    L_s(y)=sum_{j: x_j−s outside I} f_N(y+s−x_j).

Its square-exponential, combined with the exact interior circular Vandermonde, is the normalized β=2 reference in TRACE-1555/1571/1572. Choose a smooth real cutoff χ on [0,∞), identically 1 on [0,1] and 0 on [2,∞). For T≥1 and M=TN, set

    f_{T,N}(x)=−sum_{m≥1} χ(m/M) cos(2πmx/N)/m.

Use the SAME cutoff on every exterior term, equivalently on full determinant and removed inside factors. Let L_{s,T} be the resulting bounded smooth log potential; keep the interior Vandermonde unchanged.

### 1. Uniform derivative error off a collar

For k≥2 integer and circular distance d_N(x,0)>0,

    |f_N'(x)−f_{T,N}'(x)| ≤ C_k T^(1−k) d_N(x,0)^(−k).       (1)

Proof: Put b_m=1−χ(m/M) for integer m≥1 and b_m=0 for m≤0. It is zero through scale M and constant one above 2M. The kth backward differences have finite support and ℓ¹ norm ≤C_k M^(1−k) by the integral finite-difference formula and bounded kth derivative of χ. For θ=2πx/N not 0 modulo 2π, in the Abel limit

    sum_{m≥1} b_m e^(imθ)=(1−e^(iθ))^(−k) sum_{m≥1} Δ^k b_m e^(imθ).

This follows from the power-series identity at radius r<1, with r→1 on the finite-support difference numerator. The full derivative f_N' is (π/N)cot(πx/N)=(2π/N) Im sum_{m≥1}e^(imθ) in Abel sense. Therefore the difference magnitude is bounded by (2π/N) C_k M^(1−k)/|1−e^(iθ)|^k. For circular d_N≤N/2, chord |1−e^(iθ)|≥4d_N/N, giving (1).

For η>0 let good origins be those where no label is within η of either endpoint of I. Their complement has measure at most 4η by unit intensity, whether or not labels collide. On good origins every exterior label is at least η from the entire closed interval. Formula (1) gives

    Lip_I(L_s−L_{s,T}) ≤ C_k T^(1−k) sum_{outside j} dist_N(x_j−s,I)^(−k).

Taking expectation of this inequality restricted to good origins, the sum is bounded by the unit-intensity circular integral of dist_N(z,I)^(−k) on the set dist≥η, at most C_k η^(1−k). Thus

    E_s[1_good Lip_I(L_s−L_{s,T})] ≤ C_k (Tη)^(1−k).          (2)

All constants independent of N, all spacings/counts, and T (large N relative to fixed I). The count-free β=2 projected multiplication commutator of the native residual transport (section 4a) implies total variation of the two normalized count-preserving interior reference laws ≤C_I Lip_I(L_s−L_{s,T}) on the good origins, and ≤1 otherwise. Choosing η=T^{−(k−1)/k} for sufficiently large T gives

    E_s TV(K_{I,N}^circ(X), K_{I,N,T}(X)) ≤ C_{I,k} T^{−(k−1)/k}.   (3)

For smaller T enlarge the constant. In particular every bounded Laplace residual is approximated with this error, uniformly in all deterministic configurations. This is a fixed band m≤2TN, not m≤N/a_N with an N-dependent Abel radius.

### 2. Transfer the band to genuine native once-primitive sums

Write the exact full reference band exponent as

    L_{s,T}(y)=−Re sum_{m≤2TN} χ(m/(TN)) e(−m(s+y)/N) Tr(U_N^m)/m
                 − sum_{j: x_j−s inside I} f_{T,N}(y+s−x_j),

with actual physical eigenangles x_j. For the conditional reference it is legitimate to subtract the value at any fixed y_0∈I in both terms (additive normalizing constants cancel).

Use actual first-corrected orbit coefficients P_N(m) in TRACE-1128 and its original outer-band B_N. The trace telescope gives |Tr(B_N^m)−Tr(U_N^m)|≤C(m/N)e^{C m/N²}, hence O_T(m/N) on the fixed T band. TRACE-1128 Eq. (1) actually has the larger tail C N β^m, not Cβ^m; do not insert that coarse bound into Parseval at short times. Instead its Eq. (3) gives the analytic error L_N with N^−1|z L_N'(z)|=O(N^−δ) uniformly in a fixed disk R>1. Cauchy on a smaller fixed radius R1>1 yields the normalized derivative coefficients

    |Tr(B_N^m)−P_N(m)|/N ≤ C N^−δ R1^−m.

Thus any bounded frequency cutoff gives uniform normalized derivative error O(N^−δ). For the B_N-to-U_N trace telescope component alone, orthogonality gives a uniform-origin L² derivative bound C_T N^{−1/2}, since (2π/N)^2 ∑_{m≤2TN} O_T((m/N)^2)=O_T(1/N). Combining, the expected supremum of log *variation*, rather than derivative, over I is bounded by integrating the expected absolute derivative over I, hence O_{I,T}(N^{−1/2}+N^−δ). The elementary normalized density-ratio bound TV≤C√(n osc) and Cauchy–Schwarz with exact E n=|I| give expected TV O_{I,T}(N^{−1/4}+N^{−δ/2})=o(1). No microscopic second moment is used.

By TRACE-1134/1496 and the original corrected primitive purification, the leading once-primitive coefficient p_m^{lead} has ∑_{m≥1}|P_N(m)−p_m^{lead}|=O(log N); the logarithmic variation of its band replacement is then O_I(log N/N), uniformly in s, T. The short prefix m≤q from TRACE-651 contributes o(1) to the same variation. Thus, for fixed T, the bounded circular residual may be compared with the reference using

    −Re sum_{q<m≤2TN} χ(m/(TN)) e(−m(s+y)/N) p_m^{lead}/m
       − sum_{j inside} f_{T,N}(y+s−x_j),                    (4)

up to o_{N→∞,T}(1)+C_{I,k}T^{−(k−1)/k}. The actual interior labels and same-cutoff subtraction stay in (4). The signed comparisons need not be applied to external eigenangle factors; the local inside labels remain those of physical U_N throughout. With N→∞ and then T→∞ this is an equivalent native compact-band bounded residual; no assertion of its value follows.

### 3. Finite, nonsingular same-orbit multiplier on each band

For fixed particle count n≤K and candidate tuple y=(y_1,...,y_n) in I, define

    A_m(y)= χ(m/(TN))/m * (sum_i e(−m y_i/N)−n e(−m y_0/N)).

Apply the exact same-orbit primitive product identity TRACE-1134 and section 8 of the residual-transport note. The signed linear local exponent decomposes into v_O, with max |v_O|=O_K(1/N), sum |v_O|³=O_K(N^−3), and squared sum 2∑ m|A_m|²+o(1), uniformly at fixed T. The discarded prefix gives O_K(q²/N²). Thus the evaluated relative same-orbit factor exp(∑ m|A_m|²) tends uniformly in candidates to the finite positive continuum kernel

    exp{ ∫_0^{2T} [χ(t/T)²/t] | sum_i exp(−2πit y_i)−n exp(−2πit y_0)|² dt }.  (5)

The integrand is O_K(t) at zero, uniformly in the compact candidates, and Riemann sums converge uniformly. At each fixed T there is no N-dependent divergent inverse-Vandermonde multiplier. A count cutoff K can be imposed with probability at most |I|/K discarded, independently of N/T. Equations (3)–(5) isolate a fixed-band signed all-distinct product ratio with the actual inside environment; the main term of that product remains unevaluated. This is a reduction, not a proof of Gibbs or BGS.

## II. Fixed-action synthetic primitive system: exact collision data and perfect determinant zeros, but non-Gibbs clock

We construct an abstract labelled primitive system with an N-independent period/action list and full corrected coefficient of the same scalar form as TRACE-1134. The list is not the periodic orbit list of any asserted smooth map; in particular no concatenation, shadowing, translated-root sewing or homoclinic action compatibility is claimed. Its purpose is to exclude a proof based *only* on scalar primitive mass, same-orbit block estimates and corrected spectral determinant reconstruction.

Fix λ=3+2√2. For each sufficiently large positive integer d, choose integer n_d≈λ^d/d, say nearest even integer, and multiplier Λ_d=d n_d≥5^d, common to n_d abstract primitive labels. Set

    c_d = d Λ_d^(−1/2)=sqrt(d/n_d).

Then \(\sum_{O:d_O=d}|b_d^{\rm lead}(O)|^2=d\) exactly. Choose \(K_d=\lfloor\log_{41}d\rfloor+1\) and \(Q_d=3\cdot41^{K_d}=O(d)\). Actions \(\theta_O\) are rational \(j/Q_d\), repeated with nonnegative integer multiplicities \(C_{d,j}\) summing to \(n_d\). At dimensions \(N=41^n\), phase \(\zeta_O(N)=e(N\theta_O)\); thus every action is fixed, not adaptively chosen with N.

Define the target clock \(p_d^*(N)=N\mathbf1_{N\mid d}\). For \(n<K_d\) set \(a_n=p_d^*(41^n)/\sqrt{d n_d}\) (including n=0 if desired). Because \(\sum_{n<K_d}41^n\le Cd\), we have \(\sum |a_n|\le C\sqrt{d/n_d}\to0\). Define ideal real counts

    C_j^* = n_d/Q_d [ 1+2 sum_{n<K_d} a_n cos(2π 41^n j/Q_d) ].

For all large d they are positive, and sum n_d by character orthogonality. Round down and distribute the remaining units among largest fractional parts; then C_j nonnegative integer, ∑ C_j=n_d, and |C_j−C_j^*|≤1.

At n<K_d, 41^n distinct modulo Q_d and not congruent to negatives of any other such power (all positive powers ≤41^K_d/41); the Fourier coefficient of C^* at N is n_d a_n. At n≥K_d, N mod Q_d is ±41^K_d since 41≡−1 mod3; neither residue is a target frequency, so the Fourier coefficient is zero, as p_d^*(N)=0 since N>d. For every n, the doubled residue 2N is neither zero nor among ± target frequencies: when n<K_d it is a small positive integer 2·41^n, not a power of 41; when n≥K_d it is ∓41^K_d modulo Q_d. Consequently uniformly over N=41^n,

    | sum_{O:d_O=d} c_d ζ_O(N)−p_d^*(N) | ≤ Q_d c_d = O(d² λ^(−d/2)),
    | sum_{O:d_O=d} c_d² ζ_O(N)² | ≤ Q_d c_d² = O(d³ λ^(−d)).      (6)

At finitely many small d choose n_d a sufficiently large multiple of Q_d and uniform multiplicities. This retains n_d≤C λ^d/d, Λ_d≥5^d, and for all large N→∞ the first coefficient is zero as p_d^*(N)=0, since N mod Q_d nonzero. Likewise 2N mod Q_d never zero. All estimates (6) may absorb these finitely many d in constants uniformly for sufficiently large N.

### 1. Full corrected iteration and collision estimates

For m=kd define the exact synthetic corrected single-orbit contribution by the actual scalar formula

    b_m(O;N)=d Λ_d^(−k/2)/(1−Λ_d^(−k)) ζ_O(N)^k.

The full inverse-determinant periodic mass is

    S_m = sum_{d|m} n_d d Λ_d^(−m/d) (1−Λ_d^(−m/d))^(−2)
        = 1+O(5^(−m/2)).                                    (7)

Indeed the primitive d=m contributes (1−Λ_m^-1)^−2=1+O(5^-m); for d≤m/2, n_d d=Λ_d makes term ≤C 5^{−(m−d)}, summable divisor upper bound by geometric series. Higher same-orbit blocks satisfy the exact TRACE-1134 absolute estimate by this mass: at d|all clocks and factor count r, total ≤ C_r d^{r−1}5^{−(sum m_i/2−d)}; r≥3 or unequal clocks gives exponential. Equal-clock opposite-sign squared block is m+O(m 5^{−m/2}) by (7), and wrong-sign squared block is exponentially small by the second bound of (6) for d=m plus the exponential imprimitive tail. Full charge-2 inverse determinant action sum likewise exponentially small (primitive phase squared controlled, imprimitive absolute sum decays). Thus no hidden inconsistent same-orbit moments or adaptive per-dimension phases.

For full corrected P_N(m)=∑_{O:d_O|m} b_m(O;N), the d=m leading contribution is p_m^*(N)+O(m² λ^{−m/2}); the stable denominator correction costs O(m λ^{−m}) since p_m^*(N)≤m. The k=2 repeated contribution is, by (6), exponentially small: coefficient d Λ_d^{-1}/(1−Λ_d^{-2}) times ∑ ζ² = (n_d(1−Λ_d^-2))^{-1} O(Q_d). The k≥3 absolute sum is exponentially small from mass, bounded by C∑_{d≤m/3}5^{−(m/2−d)}≤C5^{−m/6}. Therefore for a fixed 0<ρ<1,

    |P_N(m)−N 1_{N|m}| ≤ Cρ^m,                                  (8)

uniformly all m≥1 and sufficiently large N=41^n. Signed linear sums, complete corrected primitive product factorization, short trace suppression, and the full scalar determinant all have stronger uniform errors than required at canonical clocks. There is no actual geometric root transfer behind (7)–(8).

### 2. Corrected determinant and genuine fixed nonzero bounded Gibbs residual

Define the synthetic corrected determinant in |z|<1 by

    Z_N(z)=exp(−sum_{m≥1}P_N(m) z^m/m)
          =(1−z^N) exp(L_N(z)),
    L_N(z)=−sum_{m≥1}(P_N(m)−p_m^*(N))z^m/m.

By (8), L_N analytic with bounded derivative on a fixed disk 1<R<1/ρ, uniformly N. Thus corrected determinant zeros are EXACTLY the N clock roots, with no error or hidden zeros. The clock has discriminant defect D_N=0 and the canonical high window supported away from integer trace periods gives V_N=0, not 8/3. If one also wants a simple target unitary whose ratios are transcendental, choose diagonal eigenvalues exp(2πi j/N+i η_N j/N) with η_N=N^-3 rational; Lindemann–Weierstrass gives every distinct ratio transcendental. It differs from the clock outer-band diagonal matrix by O(N^-3), so fits the abstract corrected-band matching error, and has the same weak clock law. Neither family purports to equal the native kicked metaplectic map.

For the exact clock uniform-origin law, fix an interval I=(-l/2,l/2) with 0<l<1. The interior count is zero or one; count one has probability l and actual root x uniform on I conditional on that event. At finite N, the full exterior product with the one root removed is proportional to |sin(π(y−x))/sin(π(y−x)/N)|² (using ∏ of all clock factors=1−e(y−x) and removing the inside chord). Divide out the y-independent N²; as N→∞ the conditional weight converges uniformly on I² to

    w(y−x)=[ sin(π(y−x))/(π(y−x)) ]², w(0)=1.

This is strictly positive on the compact |y−x|≤l and strictly decreasing as |y−x| increases from 0 to l: derivative sign follows from the derivative of sin t/t, t cos t−sin t<0 for 0<t<π. The limiting replacement kernel q(y|x)=w(y−x)/Z(x), Z(x)=∫_I w(z−x)dz, is positive continuous. It has unique stationary density proportional to Z(x) by detailed balance; uniqueness follows directly from a uniform minorization q(y|x)≥c>0 giving strict TV contraction. The function Z is not constant (by strict decrease, Z'(x)=w(x+l/2)−w(x−l/2) is strictly negative for x>0). Thus uniform x is not invariant under the replacement kernel. There exists nonnegative compactly supported Lipschitz φ inside I for which ∫_I e^(-φ(x)) dx/l differs from the same integral after q: distinct continuous densities differ on an open subinterval, and one can select a nonnegative Lipschitz bump there. Count-zero contributes no residual for this mark. Therefore the bounded full circular DLR residual tends to a fixed nonzero value at this I,φ, despite exact clock corrected zeros, D_N=0, and every same-orbit scalar datum above.

**Scope.** The foil shows that an argument using only scalar periodic masses, fixed action phases, same-orbit block estimates and signed reconstruction cannot imply the bounded Gibbs residual. A proof for the actual Anosov map must exploit additional joint compatibility of distinct geometric primitive paths (or a truly native substitute of equal strength). It does not show the actual map fails its conjectured law. Parts I and II do not evaluate the missing native all-distinct product.

## Suggested checks before any integration

- Smooth cutoff derivative signs, kth differences and Abel limit; Fubini with exterior-good collar and β=2 rank-two variance; physical trace replacement via origin Parseval not absolute entire-band sum.
- Full/cutoff inside denominator must be changed consistently, not left as the raw Abel inside-zero product.
- Fixed-action residue classes Q=3*41^K, target powers and doubled residues (including n≥K), rounding error and common action phases all N.
- Primitive period masses and repetitions k=2 versus k≥3, determinant analytic factor and exactly clock roots, nonzero limiting DLR residual via positive-kernel invariance.
- No inference from synthetic to native geometry; possible actual trace/energy/DLR remains open.

## III. Stronger foil: preserve every literal native primitive label and positive multiplier, replace phase data

The synthetic identical-multiplier construction in Part II can be replaced by one that preserves the actual primitive period list and every positive unstable multiplier of the native map. Their full phase data are replaced by fixed synthetic actions with the native feedback set to zero; the native imaginary seam feedback is NOT preserved in this foil. It therefore isolates missing **action compatibility across distinct geometric paths**, not positive Bowen weights or period counts.

At period d, on the actual native list of primitive labels, put w_O=d Λ_O^(−1/2), W_d=∑w_O, V_d=∑w_O². The proved primitive mass gives V_d=d+O(d θ^d) at large d; for example, this follows by removing the imprimitive terms and stable denominator from S_d. Also max w_O≤d 5^(−d/2), so W_d≥V_d/max w_O≥c 5^(d/2). Define K,Q,target frequencies as in Part II and

    p_j=Q^-1[1+2 sum_{n<K} (p_d^*(41^n)/W_d) cos(2π41^n j/Q)].

These are nonnegative for sufficiently large d, sum one, and have the desired Fourier first moment target at powers 41^n and vanish at their doubled frequencies, by exactly the residue analysis of Part II.

Consider the finite polytope of variables x_{O,j}≥0 with constraints

    ∑_j x_{O,j}=1 for each O,
    ∑_O w_O x_{O,j}=W_d p_j for each j,
    ∑_O w_O² x_{O,j}=V_d p_j for each j.

It is nonempty (x_{O,j}=p_j) and bounded. At a vertex, the columns of the equality constraint matrix indexed by positive entries are linearly independent: a nonzero dependency would supply a small signed perturbation supported there, preserving all constraints and positivity, contradicting extremality. Hence if there are n_d actual orbits, at most n_d+2Q entries are positive. Each row has ≥1 positive entry; each fractional row has ≥2. Consequently ≤2Q fractional rows. Keep the already integral rows, and round each fractional row to any one bin j (one entry becomes 1). The rounded action θ_O=j/Q is fixed independently of N.

For every integer Fourier frequency h, replacing a fractional row by its single selected bin changes weighted Fourier sum by at most 2w_O (and separately 2w_O² for the squared feature). Summing at most 2Q changed rows yields errors ≤4Q max w_O and ≤4Q max w_O². At N=41^n and h=N,2N the residue analysis gives exactly

    |∑_{O:d_O=d} w_O e(Nθ_O)−p_d^*(N)| ≤ C d² 5^(−d/2),
    |∑_{O:d_O=d} w_O² e(2Nθ_O)| ≤ C d³ 5^(−d).

Finite small d can have arbitrary assigned action; their first/square errors are bounded constants independent of N, absorbed into uniform exponential errors at these finitely many periods for large N. All actual positive masses and period lists remain unchanged.

The full corrected coefficients now use each distinct original Λ_O in the scalar formula. The leading stable denominator error is bounded absolutely by C∑w_O Λ_O^-1 ≤ C 5^(-d/2)∑d Λ_O^-1, hence exponentially small. Double-turn contribution at m=2d is (1/d)∑w_O² e(2Nθ_O) plus error C∑ d Λ_O^-3 ≤ C 5^(-2d), hence exponentially small. Higher repetitions use the unchanged actual inverse determinant mass. Therefore (8) and the exact clock determinant conclusion, as well as all same-orbit amplitude estimates, follow for the weighted foil. This stronger construction does not respect actual Anosov actions, homoclinic marks, translated-root Weyl sewing or any geometric shadowing identity involving distinct paths. Those are exactly the sorts of missing hypotheses the present scalar collision mechanism cannot replace.

## IV. Comparison to static compact-band result and combination without an inward radius

The separate TRACE-1581 proof suppresses the low end of the actual numerator under the relative L¹ density hypothesis (D):

    ε_N(R)=E_s | #(X_N around s over length R)/R−1 |,
    lim_{R→∞} limsup_{N→∞} ε_N(R)=0.

Its broad harmonic weak-tail step is more powerful in the infrared than Part I, whose only deletion there was the O(log N) pressure prefix; (D) is not proved here. But Part I removes high clocks directly at the real angular exterior, without an inward Abel radius or corrected inside factors. The proofs combine as follows. Begin with the exact finite exterior cutoff χ(t/T) at physical angles from Sec. I, and subtract from the full numerator the broad Poisson log series at b>0. The comparison proof in the static compact-band note, applied directly to physical X_N (no radius or matching errors), gives expected min(1,Lip error) at most C_I[ε_N(R)(1+log_+(1/ε_N(R)))+(R+|I|)/b]. Restore its high tail e^{−bt}(1−χ(t/T)); the smooth two-discrete-difference L¹ estimate in that note bounds its force/Lip response by C_b e^{−bT/4}. The remaining multiplier is χ(t/T)(1−e^{−bt}). Delete its low part with χ(t/δ) at bδ≤1: the continuous odd force multiplier vanishes at zero and the same scaled W^{2,1} argument gives response O(bδ). These manipulations apply to the total spectral numerator, leaving the inside subtraction throughout at the original finite χ(t/T) cutoff. At fixed parameters, replace the resulting finite band traces by corrected once-primitive sums via origin Parseval as in Sec. I. The new numerator multiplier is

    χ(t/T)(1−e^{−bt})(1−χ(t/δ)), supported [δ,2T].

The total bounded residual error is bounded by

    C_{I,k,φ}[T^{−(k−1)/k}+ε_N(R)(1+log_+(1/ε_N(R)))
       +(R+|I|)/b+bδ+C_b e^{−bT/4}]+o_{fixed parameters}(1).

Under (D) this gives a genuinely compact positive Heisenberg band with no Abel regularization or correction of the actual inside angles. It is not a new unconditional proof of IR suppression. The bounded middle-band all-distinct product remains to be evaluated; the foil in Parts II/III shows why scalar geometry masses and equal-orbit contractions alone cannot accomplish it.

## V. Finite independent guards (scope: algebraic/numerical sanity, not native limit)

Replayed with Python/NumPy/SciPy, fixed random seed 20261227, no repo modifications:

1. High-cutoff derivative: N=41,123,369, T=1,2,4, 120 log-spaced circular distances x from .04 to N/2, degree-seven smoothstep χ with three continuous derivatives at both edges. Compared exact (π/N)cot(πx/N) with (2π/N)∑ χ(m/(TN))sin(2πmx/N). Maximum scaled errors |error| x^k T^{k−1} at k=2,3,4: respectively .5598554, .5972934, .8014449, consistent with (1). The proof itself permits arbitrary fixed smooth k.
2. Weighted LP rounding: 37 positive nonuniform weights, Q=9, random positive bin fractions; HiGHS dual simplex returned a feasible vertex with 12 fractional rows, below theoretical 18. Across both weight features and all nine character frequencies, largest rounded Fourier error divided by 4Q max feature weight was .0463693. Numerical LP not used in existence proof.
3. Integer residue guards: d=1,3,40,41,42,1680,1681,1682,68920,68921,100000; every target ± residue distinct, every doubled power outside target/zero, and every n>=K power outside target/zero, checked n≤K+4 by integer modular exponentiation.
4. Exact limiting clock heat bath: I=(-.35,.35), grid 2000 midpoint quadrature, φ(y)=max(0,1−|y|/.25). Kernel sinc²(y−x) row-normalized. Uniform conditional expectation minus updated expectation of e^-φ was .02006465, full residual multiplying count-one probability .7 was .01404525; TV uniform vs updated discrete density .0410051. A fixed nonzero limiting residual also follows from the exact reversibility/uniqueness proof, not this quadrature.

The finite controls are intentionally scoped; no computation claims an asymptotic native signed main term. All previous sections and these guards are standalone reasoning, independent of any proposed future promotion.

## VI. Genuine native coherent middle-band pair main terms survive root-environment marks and the full primitive product

This uses the actual geometric action compatibility, not the synthetic system of Parts II/III. It is a selected **pair-marked** evaluation from the exact one-true-area-period sign-split partner families of TRACE-1491 in `native_critical_primitive_partner_linear_compensation.md`, final subsection. It certifies that a uniformly absolute termwise expansion at even order two fails in the actual compact-band factorial product. It still does not evaluate the complete unmarked bounded DLR residual.

Fix a real band multiplier g, smooth and nonnegative, positive throughout [5/4,7/4], with compact support away from 0 (for example the Part IV multiplier at δ sufficiently small, T>7/4 and b>0). For bounded trial count n≤J and candidate tuple y in I, reference y_0, put A_m=g(m/N)/m*(sum_i e(-m y_i/N)−n e(-m y_0/N)). Write

    v_O(s,y)=v_O^+(s,y)+v_O^−(s,y),
    v_O^+=−A_d(y)e(−d s/N)b_d^lead(O),  v_O^−=conjugate(v_O^+),
    F(z;s,y)=∏_O [1+z v_O(s,y)]

with d=d_O in the finite band. All v are real for real trial variables, max |v_O|=O_J(1/N) and on fixed positive clocks actually exponentially small. The origin-averaged second derivative at z=0 is exactly

    E_s F''(0;s,y)=2∑_m |A_m(y)|² ∑_{O≠O': d_O=d_{O'}=m} b_m^lead(O) overline{b_m^lead(O')}.       (9)

Indeed every nonempty pair has two signs; the uniform origin removes unequal signed total clock, leaving the two opposite-charge equal-clock assignments. The orientation sums are real by ordered transpose symmetry.

### 1. Per-clock actual strong-sign families

Use the distinct +/− geometric ordered pair families from TRACE-1491, final exact one-area-period proof. At each canonical m (m/N in [5/4,7/4]), let S_m^± be their unnormalized ordered primitive coefficient totals, now with leading once-primitive b_m^lead rather than the full corrected b_m. Their original full-corrected version is proved by a fixed small common chart, centers on spacing 8 δ_N with δ_N=(N q_0)^(-1/2), source lengths d_i≥ceil(N^(2/3)/4), and one exact variable stable coordinate sweeping a whole area period. Each oriented labeled area integral has the explicitly computed strong-sign value

    (q_0² N³)^(-1) [ ±c_cos B_0 q(c)^2+O(δ_N^α) ],

where c_cos=√3/(2π), B_0>0 the fixed remaining-box integral in that proof, and α=3/4. The two orientations each have multiplicity m², with no division by three (increasing u-box labels fix orientation). The number of lengths is binom(m−3d_*+2,2), and the center Riemann sum N^-1∑_c q(c)²→q_0/64 ∫_R q². All errors are uniform in canonical m, as the source goodness, area comparison and exact cut recovery are uniform; aggregate errors per clock are exponentially negligible. Therefore

    S_m^±/N² = ± C_* (m/N)^4 + o(1), uniform on [5/4,7/4],
    C_*=(c_cos B_0/(64 q_0))∫_R q(u,s)^2 du ds >0,             (10)
    |S_m^+ + S_m^-| ≤ C N^(2−3/8).                            (11)

The latter bound uses cancellation of the opposite area integrals BEFORE center/duration Riemann approximations; there is no uncontrolled Riemann residual in (11). The signs of the original full-corrected individual pair real coefficients have a fixed margin on the respective strong-sign masks. Replacement by leading coefficients changes each pair by a relative O(5^-m), and preserves the sign. To bound the aggregate absolute replacement error, every selected pair is encoded by three actual source periods summing m, their roots, center and finitely many labels. An upper bound on number of distinct selected ordered pairs is poly(N) λ^m (using actual fixed-point counts for each source and allowing overcount). Each full-corrected primitive product is ≤poly(N) λ^-m exp(2√2 δ_var m), by the uniform native expanding multiplier in TRACE-1482, δ_var<10^-8. Multiplying by O(5^-m) gives exponentially small error, uniformly canonical m. Thus (10)–(11) hold as stated for leading coefficients without misidentifying literal W6 terms.

### 2. Actual middle-band second-order leading constants

The opposite-charge selected terms of (9) exactly equal

    C_N^±(y)=2∑_{m/N in [5/4,7/4]} |A_m(y)|² S_m^±.

By (10), divided by N these converge uniformly for trials n≤J, y in the fixed compact I^n, to the opposite constants/functions

    ± L_g(y),
    L_g(y)=2 C_* ∫_{5/4}^{7/4} t² g(t)^2 |sum_i e(−t y_i)−n e(−t y_0)|² dt.    (12)

This follows from uniform per-clock leading asymptotic and uniform Riemann approximation of the continuous family (finite n≤J). If n=1 and 0<|y_1−y_0|<1/10, the constant is strictly positive. For bounded trial counts and even origin-dependent tuples, (11) gives the uniform pair-matched cancellation

    |C_N^+(y)+C_N^−(y)| ≤ C_J N^(5/8),                         (13)

because each |A_m|²≤C_J/N² and there are O(N) clocks. For fixed such nontrivial trial y, each sign sector grows linearly, so the absolute pair-assignment mass in the second-order coefficient is ≥c_y N. On the other hand, the full distinct second coefficient has absolute bound O_{g,J}(N/log N): apply all-start short-trace bound of TRACE-651 (L2) to the O(N) band, transfer the signed corrected scalar traces using TRACE-1128 analytic short error and B_N−U_N telescope, delete repeats/denominator by TRACE-1572, and use |A_m|²≤C_J/N². The diagonal subtraction ∑ m|A_m|² is O_{g,J}(1) by the actual primitive mass. In particular the complement of the positive selected sector in the actual distinct second coefficient is ≤−c_y'N. A proof using an N-uniform absolute summable pair expansion cannot work even at order two.

### 3. The selected opposite-charge pair is origin-independent before marking

At each selected equal period, \(v_O^+v_{O\prime}^-=|A_m(y)|^2b_m^{\rm lead}(O)\overline{b_m^{\rm lead}(O\prime)}\); global phase s cancels identically. Thus (12)–(13) apply under multiplication by ANY bounded measurable mark H_N(s) of the actual zero environment, even with y=y(s) varying and bounded count. In this statement we explicitly select the opposite-charge pair terms, not the same-charge terms or the complete marked second derivative (uniform origin alone no longer removes latter under arbitrary mark). The bounds are pointwise in s through the trial tuple, so no independence from the zero environment needed for this particular selected coefficient.

There is also a full-product pair-MARKED insertion identity. For either chosen sign family set S and z in a fixed bounded real or complex range, insert the selected opposite-charge pair and multiply by the product of all remaining orbit factors. Then exactly

    M_S(z;s,y)=∑_{(O,O')∈S} [v_O^+v_{O'}^−+v_O^−v_{O'}^+] ∏_{R not O,O'}(1+z v_R)
              =F(z;s,y) ∑_{(O,O')∈S} [v_O^+v_{O'}^−+v_O^−v_{O'}^+] /[(1+zv_O)(1+zv_{O'})].

All denominators nonzero for large N. Each marked orbit has period comparable to N, so |v_O|≤poly(N)5^(-cN). The selected absolute pair mass (after |A_m|² and clock sum) is at most poly(N) exp(2√2 δ_var(7/4)N), by the count and weight estimates above; this tiny exponent <10^-7 N is strictly dominated by the exponential smallness of marked factors. Thus uniformly for s, bounded y and bounded z,

    M_{S^±}(z;s,y)=F(z;s,y) [ C_N^±(y)+O(e^-cN) ].             (14)

Consequently (13) is a uniform leading cancellation relative to the complete factorial product, even before integrating any bounded mark of the local zero environment. No claim is made that F itself has bounded absolute moments; the relative identity is the correct one. The pair-MARKED expansion counts any orbit set as many times as it contains eligible pairs. It is not a disjoint once-counted partition of the complete unmarked product. The controlled residual O(N^(5/8)) is still much larger than the unit scale needed for Gibbs. No argument here passes from this marked leading sector to the complete nonlinear conditional determinant ratio, so the native bounded residual remains open.
