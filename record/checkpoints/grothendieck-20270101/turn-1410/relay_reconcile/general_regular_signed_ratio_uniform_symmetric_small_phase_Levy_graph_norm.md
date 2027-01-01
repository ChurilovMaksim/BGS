# Uniform symmetric small-phase graph norm for all signed ratios on the regular exact-count realization

**General scoped result.** Let P satisfy the scalar Sine₂ Cauchy-product identities, or more generally the two-sided Cauchy-product domination of SHA 73ce7059ad0a52770e56e86cd7982ab146f866f04f6271400d5d5c71002ef58c. Let U_N be any of the intentionally constructed regular exact-N circular realizations of P from SHA effa447daac5cec67c82b093d3b504927ff604713055246a38bbe8357073be63, viewed as diagonal unitary spectra, with one independent common uniform origin. Independently sample a genuine Haar unit direction v. At the two opposite phases φ and −φ use the SAME v and same origin, and write U_N(±φ)=(I+(e^(±iφ)−1)vv*)U_N. For every fixed equal-degree signed periodic sine-ratio family Q_N(w) and every compact set K of off-real probe tuples, there is C_K such that

    sup_N sup_(w∈K) E|Q_(N,φ)(w)+Q_(N,−φ)(w)−2Q_(N,0)(w)| ≤ C_K φ²,
       0≤|φ|≤1.                                             (1)

The ratio is the true complete periodic sine product (equal number of numerator and denominator probes), not a Fourier truncation or a selected sector. In consequence the exact symmetric cot-level Lévy generator expectations on all these signed ratios pass from this finite regular realization to the genuine weak transition of P by dominated convergence at the phase singularity, and the holomorphic derivatives of the resulting generator expectations also pass on compact off-real domains. This is a regular realization graph-norm fact only, with no stationarity assumption or theorem, no assertion for arbitrary realizing/native arrays, and no spectral multiplier inversion.

## 1. Uniform signed envelope survives every finite reflection phase

The regular approximation proof gives every exponential moment of the off-real real and imaginary periodic cot field uniformly N and every fixed height (locally uniformly in height), as well as of the positive envelope Σ_(labels p)(1+d_N(a,p)²)^−1. By exact cyclic rank-one interlacing in either phase direction, including repeated eigenvalues by continuity, on every circular arc the input and reflected counts differ by at most 2 (one suffices for many endpoint conventions). This holds deterministically for every v and every phase. For each fixed nonzero height b the real cot kernel k_(N,b)(x) has derivative L¹ norm ≤C_b uniformly N, by the explicit derivative estimate C/(b²+x²) in the prior regular approximation for N≥2b; finitely many smaller N are harmless. The imaginary cot kernel has the same L¹ derivative bound, directly from differentiating (π/N)sinh(2πb/N)/(cosh(2πb/N)−cos(2πx/N)), or by its evenness, monotonicity on [0,N/2] and bound at x=0. Integrate the difference of the two circular counting measures against either kernel by parts from any cut; the bounded discrepancy is a primitive with total increment zero, and boundary terms cancel by periodicity. The absolute cot field difference is ≤2 times the kernel's total variation, hence O_b(1) uniformly in all phases and directions. For the positive envelope, each unit-length shortest-distance band is covered by at most two arcs; reflected count there is at most the old count plus four, so the positive envelope increases by at most an absolute summable constant. Alternatively integrate the positive envelope kernel against the same primitive. Thus all exponential field and positive-envelope moment bounds of the input extend uniformly to the reflected arrays, for both signs and every phase. The regular approximation signed-product log envelope (same compact probe set K) now gives

    sup_(N,φ,w∈K) E |Q_(N,φ)(w)|^q < ∞                       (2)

for every fixed q>0. Here the expectation includes v, but no independence between new spectrum and v is used for this bound. This uniform bound alone is NOT enough for the φ-singularity; the second-order mechanism follows.

## 2. Uniform all polynomial moments of the original Haar-marked field

Write z_j=e^(2πix_j/N), where x_j already includes the common root, and z=e^(2πiw/N) for an off-real microscopic probe. Let w_j=|v_j|², in the chosen eigenbasis of the input U_N. Their conditional distribution given the input/root is normalized independent Exp(1) marks E_j: w_j=E_j/(Σ E_j). The basis choice in an eigenspace is immaterial by Haar invariance. Define the complex cot kernel C_(N,w)(x_j)=(π/N)cot(π(w−x_j)/N). For fixed compact K of off-real probes,

    |C_(N,w)(x_j)|² ≤ C_K/(1+d_N(Re w,x_j)²)

uniformly N large enough (finitely small N bounded). This follows from the same real/imag cot formulas as in the regular approximation, using |sin u|≤|u| and denominator ≥c(b²+x²)/N² for b=|Im w| on a fixed compact height set. The unmarked sum F_N(w)=Σ C_(N,w)(x_j) has all polynomial moments by the preceding field theorem. For a fixed integer q≥2, condition on the input. The centered marked noise X=Σ(E_j−1)C_j has conditional 2qth moment at most C_q(Σ|C_j|²)^q: expand the even real and imaginary moments, singleton centered factors vanish, and every remaining multiplicity m≥2 has sum Σ|C_j|^m≤(Σ|C_j|²)^(m/2), with finite Exp moments and finitely many partitions depending on q. This derivation also handles complex coefficients by bounding |X|^(2q) by a constant times real and imaginary powers. Thus the centered noise has every fixed unconditional moment, uniformly N, since the positive envelope above has every fixed moment. Put \bar E=(Σ E_j)/N. The actual Dirichlet marked field is

    F_N^m(w)=Σ Nw_j C_j=(F_N(w)+X)/\bar E.

For any fixed q, E \bar E^(-2q)=N^(2q) Γ(N−2q)/Γ(N)≤C_q for N≥4q (integer q; smaller finite N handled directly, not by an invalid inverse moment). Cauchy–Schwarz with the preceding 2qth moments gives a uniform qth moment of F_N^m. For the finitely many N<4q, the deterministic bound |F_N^m|≤N max_j |C_j| is finite uniformly the probes in K, since weights sum to one. Hence for every fixed q, uniformly N and w∈K,

    E |F_N^m(w)|^q ≤ C_(K,q).                               (3)

No mark moment assumption on the unknown law P or an adaptive outgoing eigenvector is used. Only the original fresh Haar direction is involved.

## 3. Exact determinant multiplier and compensated symmetric Taylor bound

For definiteness take P_U(z)=det(I−z U*). For a rank-one left reflection R_φ=I+(e^(iφ)−1)vv*, U_φ=R_φ U, and δ=e^(−iφ)−1, the determinant lemma gives

    P_(Uφ)(z)/P_U(z)=1+δ A_N(z),
    A_N(z)=−z v*(I−zU*)^-1 U* v
          =Σ_j w_j [−z/z_j/(1−z/z_j)].                       (4)

In an input eigenbasis, (I−zU*) is diagonal. Algebra 1/(1−e^(iθ))=1/2+(i/2)cot(θ/2) gives −e^(iθ)/(1−e^(iθ))=1/2−(i/2)cot(θ/2). Thus at the microscopic probe w,

    A_N(w)=1/2−(i/(2π)) F_N^m(w).

This fixes the sign convention; conjugating the whole determinant convention would reverse the corresponding signs without changing the estimate. The equal-degree periodic sine product differs from the same product of P_U(z) ratios only by probe-dependent deterministic factors and a common U-dependent phase to a power equal to the difference of numerator/denominator degree, hence that phase cancels exactly (continuous lifts or a direct sine factor identity). Consequently for every off-real probe tuple the actual signed ratio family obeys

    Q_(N,φ)/Q_(N,0)=∏_(numer u)(1+δ A_N(u))/∏_(den v)(1+δ A_N(v)).   (5)

Every pre/post characteristic denominator is nonzero off the circle. The same original A_N values occur for ±φ because the input and v are common. Put M=1+max over the fixed finite number of probes |A_N|. From (3), all moments of M are bounded uniformly N and w∈K (sup over w of each moment, not a simultaneous supremum of paths, which is not needed). On event G={|φ|M≤1/4}, |δ|≤|φ|, every factor denominator bounded below by 3/4. The finite rational product Taylor with a uniform number of factors gives

    Q_(N,φ)/Q_(N,0)=1+δ S+O_p(|δ|²M²),
    S=Σ_(numer u)A_N(u)−Σ_(den v)A_N(v), |S|≤2pM.

This follows for example by expanding each reciprocal 1/(1+x)=1−x+x²/(1+x) and multiplying; all products of degree≥2 bounded by C_p(|δ|M)² since |δ|M≤1/4. Apply to both ±φ. The linear coefficients sum (e^(−iφ)−1)+(e^(iφ)−1)=−2(1−cos φ)=O(φ²). Thus pointwise on G,

    |Q_(N,φ)+Q_(N,−φ)−2Q_(N,0)| ≤ C_p φ² |Q_(N,0)| (M+M²).

Expectation is ≤C_K φ² by (2),(3) and Hölder. On G^c, Markov with any fixed q≥4 gives P(G^c)≤4^q E M^q |φ|^q. Use (2) at moment two for each of the three signed ratios and Cauchy–Schwarz; their absolute sum on G^c has expectation ≤C_K P(G^c)^1/2≤C_K φ², taking q=4 or any larger q. This proves (1). In particular there is no need to divide by a near-zero marked denominator on the rare bad event; genuine output interlacing already gave the uniform signed-product envelope needed there. No estimate for individual spectral characters or a phase derivative of a native deterministic unweighted law is asserted.

## 4. Actual Lévy generator expectation and holomorphic derivative passage on this regular realization

For fixed φ and limiting weak law P, genuine Haar reflection continuity for common-origin laws of component density one gives the outgoing weak law K_φ P; the scalar Cauchy domination already ensures the component density condition by the pinned canonical PV result. Output count discrepancy at any interval differs from the input by ≤2 uniformly, so the regular realization's centered count bounds also hold for each reflected array (same root). Its positive and negative cot tail estimates as in the regular realization proof therefore give joint canonical field and signed-product convergence to the correct output canonical product for each fixed phase, or any deterministic sequence of phases converging to it (identity handled by the known rank-one continuity). With (2), signed expectations converge pointwise, and compact holomorphic normal-family/Cauchy reasoning gives their holomorphic derivative convergence. The same holds for the original input.

Fix the symmetric cot-level Lévy convention. Up to the known constant of the chosen time/cot units, its generator on expectations is

    ∫_(0<φ<π) [F_(N,φ)(w)+F_(N,−φ)(w)−2F_(N,0)(w)] / sin²(φ/2) dφ,

where F_(N,φ)=E Q_(N,φ). This is the exact full finite central rank-one generator in the prior Lévy source, not a truncation. For each fixed φ both signed expectations converge to those of K_±φP as above. Near φ=0, (1) gives a uniform bound for the divided integrand on compact off-real probe domains since sin(φ/2)≍φ. Away from zero, (2) bounds it by a constant on any compact phase interval. Dominated convergence therefore passes the entire integral to the same genuine weak-law expression at P, with no residual from a shrinking phase cutoff. The estimates are uniform on compact probe domains, so both finite and limiting integrated expectations are holomorphic by Fubini/Morera and local boundedness. The same compact normal-family/Cauchy argument yields locally uniform convergence of the integrals and all holomorphic derivatives on smaller compact subsets. This is a genuine graph-norm signed-ratio passage for the chosen approximation: the generator expectation and every fixed-order holomorphic derivative pass. It does NOT prove that this expectation vanishes, that a proposed signed multiplier separates weak laws, or that all-order generator annihilation can be inverted. Those are additional scientific steps. Neither the construction nor the graph-norm bounds transfer to an arbitrary native realization without proving its own UI or an equivalent bounded-probe argument.
