# Native two-angle induced return coherence on the actual physical aperture

Scoped consequence of the actual proper-delay law's hard aperture/Egorov framework (1b22a51a), not merely a conditional statement about an abstract return model. This evaluates a *signed*, complex, two-angle channel contraction of the actual physical return matrix at angle separation comparable to aperture area. It is not the squared trace or form factor.

Keep exactly U,P,Q,a,r of 1b22a51a, g=1_ℒ (hard classical ball), and denote R(x) the classical first return. Write the genuine return coefficient matrices
    B_n = P U (Q U)^{n−1} P, n≥1,
as matrices on PH (equivalently full extensions). Then V(z)=Σ_{n≥1} z^n B_n, and the series converges on a neighborhood of the unit circle by the actual open gap. Row/column unitarity and loss telescope give Σ B_n*B_n=P, hence Σ||B_n||²_HS=r. For every fixed real s,
    ∫ | r^-1 Tr[V(e^{iθ})* V(e^{i(θ+as)})] − (1−is)^−1 | dθ/(2π) →0.     (1)
More strongly the empirical eigenvalue law on the circle of the actual relative unitary V(e^{iθ})*V(e^{i(θ+as)}) converges in angular-mean W1 to the law of exp(is E), E~Exp(1). This is a relative-unitary spectral law, not the spectral law of either V.

## 1. Short return coefficient geometry

Use fixed large t and L=floor(t/a), η=a^20. The same replacement P,Q by smooth AW E,I−E, and short Egorov as in 1b22a51a §4, yields
    ||U^−n B_n−Op(b(x)b(F^n x)∏_{j=1}^{n−1}(1−b(F^j x)))||_{2,N}
       ≤ C L√(aη)+N^{-1/2+o(1)}, n≤L.
Here the left and right hard apertures are retained; n=1 is the empty avoidance product. The associated hard indicator is 1_{x∈ℒ,R(x)=n}. At n≠k the *output* return sets are disjoint by the immediately previous visit to the ball: a point in both would have two different immediately previous visit times. This remains true even though both output sets lie in the same ball. The corresponding *input* sets are also disjoint because they specify distinct first-return times. The exact finite-time classical maps F^n between these source/target pieces are the physical return branches, not an independent random graph. Thus the same normalized HS argument used for X_n in that source gives
    Σ_{n≠k≤L} ||B_n*B_k||_{1,N} + Σ_{n≠k≤L}||B_n B_k*||_{1,N}
       ≤ C L³√(aη)+N^{-1/2+o(1)} = o(a).
Division by r∼aN is permitted because η=a^20 (the bound is O_t(a^7.5)). Hence for each fixed s,
    (1/r)||V_≤L(e^{iθ})*V_≤L(e^{i(θ+as)})−Σ_{n≤L}e^{iasn}B_n*B_n||_1=o(1)
uniformly in θ.

The short diagonal Δ_s=Σ_{n≤L}e^{iasn} B_n*B_n is approximated, in full-space normalized trace norm o(a), by Weyl quantization of b-smoothed roof symbol Σ e^{iasn} b²(b∘F^n)²∏(1−b∘F^j)². Sharp symbol is 1_ℒ e^{iasR}1_{a R≤aL}. Its difference from the smooth one in L¹ is bounded by C L² aη=o(a) via union of transition annuli. For subsequent finite products, one may retain the sum of L symbol derivatives and sup ≤L; L=a^-1=N^o(1) and the errors have powers of η ample for the first fixed moment but not arbitrary powers directly. Instead use the exact positive operator Δ_s with ||Δ_s||≤1, since for arbitrary v,w the sum of <B_n v,B_n w> phases is bounded by their ℓ² norms≤||v||||w||. The smooth scalar sum also satisfies absolute bound 1: squared nonnegative factors are ≤ the unsquared first-entry weights, whose chronological probabilities telescope to ≤1, with b≤1. Its Weyl operator has norm ≤1+N^{-1+o1} via AW product comparison. Thus ordinary trace norm telescoping applies for every FIXED power, without loss of η exponent. Classical sharp target moments converge by the aR Exp limit.

## 2. Infinite series tail controlled by column budget

Parseval ∫||V_≤L||²_HS=Σ_{n≤L}||B_n||². The preceding diagonal normalized trace formula at s=0 and the positive classical return law give (1/r)Σ_{n≤L}||B_n||²→1−e^-t. Total ∑||B_n||²=r by exact column budget, so angle-integrated tail HS²/r→e^-t. Writing the exact product Vθ*V_{θ+as} minus its double truncated version, HS Cauchy over θ bounds mean normalized trace-norm by at most 2√(e^-t+o1) (use one exact factor and one truncated factor). This is a signed crossed phase product, not an argument from a positive proper-delay spectrum alone.

The relative unitary W=Vθ*V_{θ+as} has norm one. The truncated diagonal Δ_s has norm ≤1. For every fixed integer j≥1, the trace-norm product telescope now shows
    limsup_N ∫ | r^-1 Tr(W^j)−E[e^{ijs E}1_{E≤t}] | ≤ 2j e^-t/2+o_t(1),
where E is unit exponential. For negative j use conjugation. First let N→∞ and then t→∞. This proves angular mean convergence of all Fourier moments to the circle law exp(isE), in particular (1). Trigonometric-polynomial approximation of a finite uniform net of Lipschitz test functions on the compact circle upgrades the convergence to angular-mean W1.

## 3. Exact relation and limit of this information

The physical return paths and phase correlations between *different short return times* disappear in the contraction Vθ*V_{θ+as}; what survives is the classical roof characteristic. The same relative-unitary law is exactly realized by the finite one-cycle obstruction 5c2f54b3 (Vθ*V_{θ+as}=diag(e^{iasn_i})). Therefore this signed two-angle theorem is genuinely native but insufficient to bound the actual induced trace square |Tr V^q|² at q comparable to r. It does NOT justify a replacement of Vθ by a diagonal matrix or a random rotation, nor annealed independent angle at each return.

Indeed the canonical fixed original m form factor depends on coefficients of log det(I−V(z)); expanding at |z|<1 yields Σ_{q≥1} Tr V(z)^q/q. Different strings of return periods having same total m remain coherent. The double-short orthogonality above concerns one return pair n≠k, not an identity allowing insertion of B_n*B_k between every factor of the two independently closed trace words. Even if all short branches were exactly partial isometries on both source and output partitions, the single-cycle obstruction would satisfy those properties. The needed mechanism is cancellation in the actual native closed induced words at q comparable to r, or a full induced spectral process theorem. No inference to J2.
