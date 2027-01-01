# Exponentially precise anti-root quadrature for the actual uncompressed chronological singular spectrum

**Unconditional physical product theorem.** On the literal all-odd quantization with L=(3,−4;−2,3) and h comparable to N, the *entire conditional singular list* of an actual open native winding-pulse chronology on uniform anti-compatible roots can be coupled to that of the same unaltered open chronology at a Haar fractional base. After centering at the middle date of its active support of width ℓ, the error is exponential in h if ℓ≤(1−ε)h and the label box has log-radius o(h). For a whole h-window the actual cyclic pulse separation of C(log N+log R) already suffices for arbitrary-power accuracy: unitary-only endpoint pieces do not affect a single singular value. This gives true same-sign conditional F₂ quadrature in the original anti-root Cauchy criterion, not a surrogate with common Weyl gauges inserted. It proves equality to within the stated precision, not that the uncompressed F₂ is small.

**Conditional finite-root corollary.** The measurable genuine extensive frame of the Heisenberg converse, if present on Haar winding bases, can be transferred to one consistent family of actual anti-compatible root fibers for *every* h in a fixed proportional window simultaneously, with essentially the same mean defect for every tested polynomial winding. Thus the polynomial compensation separation of 87610ef1… occurs on the true finite root ensemble, not just Haar. This construction selects new root frames; it does not prescribe arbitrary point-values of the original measurable frame or propagate a column through the uninterrupted physical product.

**Dimension scope.** The open-product comparison (1)–(3) uses only det L=1 and the all-odd scalar-free deck and global translated-kick bounds from ff4dcfdc… §§1–2 and the all-odd finite-clock stable/unstable derivative and tail estimates from 81400a45… (8)–(10). Cutting at floor(log(N/|v|)/log Λ) gives the displayed b₁ modulus for arbitrary winding radius as a linear prefactor, independently of any restriction to 41-adic dimensions. No root-pulse factorization is needed to compare these finite true open products at general odd N. The separate inference below about the original physical anti-root E_+(h), the extensive Heisenberg converse frame, and the compensation corollary are *only* on N=41ⁿ, exactly the scope of the supplied genuine-pulse and converse predecessors.

## 1. Exact anti-root lattices are fine at exponential scale in both directions

Write K_h=ker(L^h+I) on R²/Z², λ=3+2√2. For h=2m, the two-by-two Cayley–Hamilton identity and det L=1 give

    L^(2m)+I=tr(L^m)L^m.

For h=2m+1 write

    L^(2m+1)+I=L^m d_m (L+I),     d_0=1, d_1=5, d_(m+1)=6d_m−d_(m−1).

Indeed L^(m+1)+L^(-m) satisfies the displayed scalar recurrence with matrix-valued initial data L+I,5(L+I), or diagonalize to obtain d_m=(λ^(m+1)+λ^(-m))/(λ+1). Set q_h=tr(L^m) or d_m respectively. Then q_h is positive, q_h asymp λ^(h/2), K_h contains the entire isotropic q_h-torsion grid, and its cardinality is q_h² in the even case, 8q_h² in the odd case (det(L+I)=8). In the latter it is the union of eight cosets of the q_h-grid. Hence the equal-volume toral Voronoi cells of the finite subgroup have covering radius at most sqrt(2)/(2q_h). A uniform root p and a uniform offset in its translated Voronoi cell couple p to exactly Haar y with a compatible lift |y−p|≤Cλ^(-h/2). Arbitrary boundary tie sets have zero Haar measure. This observation is independent of the quantum operator and of any mixing-rate assertion. The same proof with d_1=tr L−1 and det(L+I)=tr L+2 holds for any two-dimensional integer determinant-one hyperbolic cat of positive trace >2.

## 2. Compare an actual long open product after centering at its middle, not its first date

At dates in a non-wrapping interval of the two synchronized half-orbits form the real one-shore chronology of actual one-step U(y_t), y_(t+1)=L y_t on compatible real lifts, and prescribed, base-independent local finite probability laws on actual H_b(y_t), |b|≤R. One may use the lazy law, either shore with its genuine signs, or inverse winding words of bounded length with the same uniform modulus. Work with R₂(V)=Ad(V⊗V) on the d=N⁴ dimensional physical same-sign Hilbert space, and multiply the corresponding independent conditional mean operators and intervening R₂(U)'s in their chronological order. Changing coherent local chart only conjugates the product by endpoint unitaries (87610ef1… (1)–(2)), even for a path crossing quotient seams. A unitary-only prefix or suffix can be discarded *for all singular-value questions*. Thus let ℓ be the first-to-last remaining nonunitary date distance, ≤h (if none, the singular list is identically one). If needed, put the midpoint at the nearest integer time; all active times then have |t−t_mid|≤ℓ/2+1. No cyclic permutation of the contractions is being made.

Both K_h and Haar are invariant under L and L^(-1). At this common midpoint couple p and y as in §1. Run their true lifts coherently *in both time directions*; at every retained date their displacement is L^(t−t_mid)(y−p), with norm

    ≤D_h = C λ^(-(h−ℓ)/2).                                                         (1)

For D_h≤1 use the native global one-step bound ||U(x+v)−U(x)||op≤C τ|v| for all real lifted bases, and the arbitrary-base true holonomy modulus from 81400a45… (8) and the physical finite-pulse source e64cf00d… (4),

    ||H_b(x+v)−H_b(x)||op ≤ C |b| (1+log(N/|v|))² (|v|/N)^b₁,   b₁>.99.

The bound is uniform for 0<|v|≤D_h (the right-hand side increases near this small endpoint, or enlarge the constant). The fixed-degree representation loses only a fixed Lipschitz factor, by tensor telescoping; local averaging loses none. Open physical products have at most C h elementary stages, all contractions. Thus with appropriately identified endpoint charts their operator norm difference after dropping unitaries is bounded by

    ε_h ≤ C h [ D_h + R(1+log(N/D_h))² (D_h/N)^b₁ ].                               (2)

The singulars of the original products, including discarded endpoints, may therefore be coupled so that **each** differs by at most ε_h. This follows by the variational characterization of singular values; an identity seam can be inserted if the open coordinate descriptions change at a date. In particular with ordinary Frobenius norm,

    |E_(p∈K_h)||P(p)||_F² − ∫||P(y)||_F²dy| ≤ 2d ε_h.                               (3)

More generally coupled threshold counts can be compared after an ε_h threshold shift on either side; every 1-Lipschitz statistic of the singular list in the sup metric changes by at most ε_h. The midpoint coupling compares a block at a time; it does not imply independence of distinct blocks or equality of their joint list law by taking separate bounds.

If ℓ≤(1−c)h and log R=o(h), (2)–(3) are O(exp(−c'h)) for a fixed c'>0. More economically, at h comparable to N, for each fixed target M it suffices that h−ℓ≥C_M(log N+log(2+R)). The constants can absorb the factor N⁴, the number of dates, and the squared logarithm. Precisely this much padding is available for the full marginal norm under the true independent-pulse construction: on a circular h-orbit the wrap gap from last to first prescribed pulse is at least 2J+2, so t_last−t_first≤h−2J−2. Enlarge J to C_M(log N+log(2+R)) as allowed in 4c2334ea…; the number of true independent pulses is still of the stated order. For an originally unbounded Schwartz law, truncate at the established finite radius with stage TV loss small enough after multiplying by O(h N⁴), then include that separate approximation error; no unrecorded unbounded label is used in (2).

## 3. Direct consequence for genuine conditional frame potentials and the signed anti-root estimate

For the single physical open block at fixed base y, let X(y) be the actual N-dimensional unitary background-and-pulses product with its original independent local winding draws. Let X' be an independent duplicate **of the inner draws at the same fixed y**. Expanding R₂ gives the exact ordinary-supermatrix norm identity

    F₂(y)=E |Tr X(y)*X'(y)|⁴ = ||E R₂(X(y))||_F²,

where the mean factorizes chronologically by actual independence of those draws. Thus (3) directly transfers the true uncompressed conditional F₂ between the anti-root and Haar-base marginal to arbitrary power. No deck averaging, projection onto total characters, selfadjoint replacement, redraw of the background map, or independence of the two signs is involved. The same is true with the appropriate negative base and labels for the opposite marginal. On the physical tower N=41ⁿ apply separately to the two consecutive actual time blocks and the two marginal shores in the native anti-root Hölder bound of 4c2334ea… and its marginal frame-potential companion. Conditional Cauchy across the two signs and chronological blocks followed by Hölder in x uses only their four external **mean** F₂ values. Consequently proving o(N) for the corresponding four honest *Haar-base* open-block marginals would prove E_+(h)=o(N) with the native pulse RMS error, without a separate periodic-root exceptional-set argument. The four Haar integrals have not here been bounded by o(N). A spatially Haar center is a single deterministic orbit of L, not a Bernoulli sequence of operator inputs.

## 4. Honest simultaneous rank-r frames on the physical finite root ensembles

Fix any polynomial list of actual polynomial-radius winding labels B_N, including the whole box if desired. Let F_y be a measurable field of isometries of fixed rank r from the genuine converse, with for every u∈B_N

    ∫ ||(R₂(H_u(y))−I) F_y||_F²/r ≤ e_N².

Extend it deck-covariantly when changing fundamental lifts (one may choose representatives measurably). The rank bound r≤N⁴ is the only dimension dependence of the argument, and the normalization eliminates even that. For a fixed h pick independent Haar sample points y_p in the Voronoi cells of p∈K_h; transport the coordinate identity using compatible nearby lifts, and assign to p the isometry F_(y_p) in those coordinates. For each label the mean over p of the sampled scalar defect at y_p has expectation exactly the Haar integral. The summands lie in [0,4], so the variance of this mean is at most 16/|K_h|. By elementary Chebyshev and a union bound over the polynomial list, for any fixed sufficiently small c₀>0 there exist common samples with **every** label mean ≤its Haar mean+exp(−c₀h). For example take 0<c₀<b₁ log λ/3: |K_h| asymp λ^h and 2c₀<log λ. The frozen-base true modulus across those cells and the elementary difference bound for squared displacements cost O(poly(N,h) λ^(-b₁ h/2)), exponentially small as well. This works for arbitrarily rough measurable F and does not evaluate F at a prescribed Haar-null point.

One may enforce a *single* assignment on the entire union of root fibers over proportional integer clocks h∈[aN,bN], 0<a<b fixed, not a differently assigned value where two root grids overlap. If j<h, g=gcd(j,h), then

    K_j ∩ K_h = K_g if j/g,h/g are both odd; otherwise it is precisely the toral 2-torsion.       (4)

For the odd case Bezout gives L^g x=−x on the intersection since the two Bezout coefficients have odd sum. The converse is immediate. If they have opposite parity, raising L^j x=−x and L^h x=−x to h/g and j/g gives x=−x; L is identity mod 2 so every 2-torsion point belongs. In the first case h/g≥3, so each repeated subset in the larger grid has relative size O(λ^(-2h/3)); in the other case the ratio is O(λ^-h). Proceed in increasing h, retaining values already assigned and modifying only this exponentially negligible proportion of a newly sampled grid. The deterioration of every bounded label test remains exponentially small even after union over O(N) earlier clocks. It follows that one genuine-rank family on the whole union obeys for every h and u

    E_(p∈K_h)||(R₂(H_u(p))−I) F_p||_F²/r ≤ e_N² + exp(−c₁ h)                        (5)

for a fixed c₁>0 (reduce constants to absorb prefactors). Conversely any frame given on a single K_h can be extended measurably constant in its nearby-lift cells with all its label means changed by only an exponentially small modulus. Thus the finite-vs-Haar infimum, over all pointwise rank-r frames, of the maximal tested mean defect differs by exp(−c₁h). A new root assignment selected in (5) need not be transported from one date to the next by the physical U.

In particular in 87610ef1… choose B_N to contain the entire fixed polynomial range of w and w+b. Apply (5) to its exact actual compensated identity (4). The same true finite root ensemble therefore gives integrated loss ≤4(e_N²+exp(−c₁h)), while the decorrelated extensive incoming experiment at those same roots still has loss ≥(2−o(1))N^(-.9)/|L|. This now compares honest physical anti-compatible input ensembles directly, with no premise beyond the original Haar converse and no claim that its chosen representative values on null sets were known. For k independently tested true two-sided pulse slots at times t_i, the sum of re-prepared incoming local losses from F_(L^t_i p) has mean ≤4k(e_N²+exp(−c₁h)) since L permutes K_h. With independent copies for the incoming preparation it has mean at least k(2−o(1))N^(-.9)/|L|, by the pointwise rank cap. A many-input diagnostic with these preparations is not the uninterrupted original word. The unmeasured BGS target still requires controlling the actual Haar open-block chronological product, for which §§1–3 give a sharp, non-artificial transfer route.
