# Actual equal-clock W6 absolute pair deletion for approximate time-dependent affine partners with sparse unknown failures

**Registry:** BGS-TRACE-1956. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Companion actual fixed-pin sector theorem.** Retain exact literal odd-dimensional native U_N, τ=10^-80, structural torus L, root group G_m, full rooted W6 coefficients β_{N,m}(x), classical pressure-zero diagonal potential p_0 and its invariant equilibrium μ. Existing actual affine-normalizer partner suppression controls a fixed global exact affine relation. The following extension removes true root pairs with *prescribed time-dependent affine comparison templates* allowing a small fraction of unknown inaccurate dates. It directly concerns equal-clock original W6 products, not a phase-marked quantum law, and gives exponential **sum of absolute two-amplitude products** within each selected family. It does not evaluate arbitrary pairs of generic asymmetric orbits.

Let \(\mathcal B\) be a fixed finite collection of invertible integer torus matrices with bounded Lipschitz and inverse Lipschitz constants (e.g. the nonidentity affine-normalizer representatives), and let \(\mathcal K\) be a fixed finite list of ordinary integral Fourier frequencies. For positive m define a deterministic calendar \((B_j,v_j)_{j=0}^{m-1}\), \(B_j\in\mathcal B,v_j\in\mathbb T^2\), which may vary arbitrarily with N,m,j, but is specified independently of the chosen pair (x,y). Write \(z_k=\int e(-k\cdot x)d\mu(x)\). Assume a fixed positive fraction b>0 of its dates are informative, in the precise actual invariant-area sense that for at least one k∈\(\mathcal K\),
\[
        |D_{j,k}|=|z_k-e(-k\cdot v_j)z_{B_j^Tk}|\ge d_0>0 .              \tag{1}
\]
All constants and frequency/matrix sets are fixed independently of N,m. This is automatic for every date using the literal nonidentity representatives −I,−R,±C,±CR, with the appropriate finite anchor frequencies in the existing actual affine-normalizer theorem; the R representative only requires adjacent dates of shifts evolving by L or L^-1 so that every two dates contain one informative. Arbitrarily time-dependent shifts are allowed subject to (1), not automatically informative for every possible B. The theorem below allows genuinely time-dependent matrices and translations rather than reducing to a single global partner.

Fix sufficiently small constants ε,η>0 depending on the literal map and template margins. Let \(\mathcal X_m\subset G_m\times G_m\) consist of all actual ordered rooted pairs such that
\[
      d_{\mathbb T^2}(L^j y, B_j L^j x+v_j)\le\varepsilon
      \quad\text{for all but at most }\eta m\text{ dates }j=0,\ldots,m-1 .\tag{2}
\]
Then uniformly in every prescribed template obeying (1), for sufficiently large odd N and all m,
\[
       \boxed{\quad\sum_{(x,y)\in\mathcal X_m}
                 |\beta_{N,m}(x)\beta_{N,m}(y)|\le C e^{-cm} .\quad}       \tag{3}
\]
In particular this deletes the actual same-clock signed contribution of the family even after restriction to distinct geometric primitive orbits or any arbitrary selector inside that family with bounded coefficients. Any finite union of at most exp(cm/2) prescribed templates with the same uniform constants retains exponential smallness. This includes libraries of subexponential-sized piecewise affine templates with unknown switches of low enough entropy, and may be combined with polynomial rerooting costs by cyclic invariance. A freely chosen affine shift separately for every root pair is not allowed, since it can make the relation tautological (for commuting fixed B, choose v=y−Bx then v_j=L^jv). The full unmarked pair sum cannot be inferred by summing exponentially many unrelated templates.

## Proof of the exact multiplicity and half-independent Gibbs affinity

The actual W6 modulus upper bound gives uniformly for all positive m
\[
              |\beta_{N,m}(x)|^2\le C e^{S_m p_0(x)+C m/N^2} .             \tag{4}
\]
The pressure-zero periodic Gibbs weights \(w(x)=e^{S_m p_0(x)}\) have total ≤C uniformly. The actual affine-normalizer theorem's separated-time estimate gives for any fixed-threshold deviation of a real statistic built from bounded deterministic coefficients times finitely many Fourier characters at q dates separated by a sufficiently large fixed M,
\[
  \sum_{\substack{x\in G_m:\,|S(x)-\mathbb E_\mu S|\ge\zeta q}}w(x)
                            \le C_\zeta e^{-c_\zeta q}.                  \tag{5}
\]
Here the dates may be chosen anywhere in [0,m−1], and to accommodate cyclic padding of the source theorem discard O(1) boundary dates if needed; q will be proportional to m. This is the literal stationary/periodic Gibbs estimate already used in affine partner suppression and the two half-orbit absolute deletion results. Its constants depend on the fixed frequency and coefficient bounds and threshold, not on the prescribed sequence. Each marginal uses the original actual single-root pressure weight, not an independent phase replacement.

For fixed exact bad-date set E of (2) with k=|E|≤ηm, let \(\mathcal X_E\) denote its rooted pairs. Fix an expansivity radius α>0 for bare L and a finite torus partition into K Borel cells of diameter below α/2. Choose ε so small that \(2\varepsilon<\alpha\) and \(2\varepsilon\max_B\operatorname{Lip}(B^{-1})<\alpha\). For a specified x, two possible y,y' in the fiber over x satisfy \(d(L^jy,L^jy')\le2\varepsilon\) on all good dates. Label y by the K-cell containing each of its bad-date points. Two choices with identical cell list are <α close at every cyclic date, hence at all integer times by periodicity, forcing y=y' by expansivity. Thus every x fiber has cardinal at most K^k. Similarly every y fiber has cardinal ≤K^k by the inverse affine bounds on all good dates and the cell labels of x on bad dates. No root-count growth on good stretches, coding multiplicity assumptions, or arithmetic hypothesis on v appears. Consequently the marginal weights of the pair family obey
\[
                  \sum_{(x,y)\in\mathcal X_E} w(x),\quad
                  \sum_{(x,y)\in\mathcal X_E} w(y)\le C K^k .           \tag{6}
\]
The same fiber bound applies if one marginal root is in a specified deviation event: its total weight over the pair family is ≤K^k times the respective root weight tail in (5).

Choose one mode k_* by pigeonhole from the informative dates in (1). Discard the bad E dates (take η sufficiently small fixed relative to b/|K|), and then greedily extract separated dates J with q=|J|≥c_*m on which this mode has mismatch at least d0. Define D_j=D_{j,k_*} and real statistics
\[
   S_y(y)=\operatorname{Re}\sum_{j\in J}\bar D_j e(-k_*\cdot L^j y),
 \qquad S_x(x)=\operatorname{Re}\sum_{j\in J}\bar D_j e(-k_*\cdot v_j)
                                                   e(-B_j^Tk_*\cdot L^j x).
\]
Their stationary reference centers satisfy \(A_y-A_x=\sum_{j\in J}|D_j|^2\ge d_0^2 q\). Frequencies B_j^Tk_* belong to a fixed finite list and coefficients have absolute values ≤2, so (5) applies even when they vary differently at each date. Relation (2) on J yields |S_y−S_x|≤C_0 ε q by the Lipschitz bound of the fixed character. Reduce ε further so C_0 ε≤d_0²/8. Split pairs by S_y≥(A_x+A_y)/2; in this event S_x−A_x≥3d_0²q/8, in its complement A_y−S_y≥d_0²q/2. Thus by (5) and the uniform marginal fiber estimate, the sum of w(x) on the first event and of w(y) on the complement are each ≤C K^k e^{-c_*m}. All marginal sums are bounded by (6). Applying Cauchy separately on the two pair events gives
\[
             \sum_{(x,y)\in\mathcal X_E}\sqrt{w(x)w(y)}
                            \le C K^k e^{-c' m}.                         \tag{7}
\]
Multiply (4)'s two half-amplitude bounds to obtain the same with |β(x)β(y)| and prefactor e^{Cm/N²}. Finally sum over k≤η m and E to cost at most \((m+1)e^{m(H_2(\eta)+\eta\log K)}\). Choose η after ε,K and the actual Fourier margin/tail constants, small enough that this exponent <c'/2. No dependence of K on η is needed; the q lower bound already fixed once η small relative to (1). Absorb e^{Cm/N²} and the polynomial m uniformly as N large at literal τ. Bounded m handled by increasing prefactor. This proves (3).

**Actual boundary and use.** Every pair in this family contributes its true physical W6 coefficients, with no phase change. The two Gibbs tails control the original absolute product before any summation of its complex phases; excluding such templates from the equal-clock opposite-sign primitive trace product costs e^-cm per clock, hence exponentially negligible after canonical normalization. This goes beyond a fixed global exact-normalizer pair by admitting arbitrary deterministic time-varying comparisons with unknown sparse failures and a prescribed informative-time profile. But a library of arbitrary specific translations/normalizers for each pair may have full orbit entropy, and the theorem has no estimate of the signed sum over its high-entropy complement. In particular no claim that most generic pairs have such an approximate affine alignment, or that it controls the needed negative canonical interference, is made. The theorem uses true diagonal Gibbs marginals and the actual native Fourier mismatch, not a robust spectral norm argument; it removes a specific genuinely fixed-W6 part of the unweighted deterministic problem. Finite tests/Lean kernels verify constituent packing and entropy counting, not native phase universality.
