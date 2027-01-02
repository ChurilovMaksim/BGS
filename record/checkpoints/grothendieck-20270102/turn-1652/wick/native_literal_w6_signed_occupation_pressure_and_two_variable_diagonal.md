# The literal W6 signed occupation strip and its two-variable positive geometric diagonal

**Native companion.** Use actual analytic moving ball g of 9cb55550, same a=tr_N AW(g), r=aN and half plateaux. Write the actual literal complete rooted W6 generating function at proportional integer m
    Z_m(w)=Σ_{F^m x=x} β_m(x) ∏_{j=0}^{m−1}(1−g(F^j x)+w g(F^j x)).
Then the actual signed coefficient estimate of a023724b extends to this literal scalar graph (not merely the physical finite U_w):
    |[w^k] Z_m| ≤ C sqrt(N/a) exp[−(log N)^γ |k−am|/m], 0≤k≤m,
with γ fixed sufficiently small, e.g. .1. In addition the same literal marked weights have an exact two-variable positive geometric diagonal Gaussian pressure law, with covariance given by independent local Bernoulli noise plus the actual classical Green–Kubo variance. Neither theorem evaluates the central signed covariance or unmarked canonical J₂.

## 1. Literal signed extension via actual scalar conditioned band, not trace replacement

Let w=e^{u+iθ}, u=±lambda0/m, lambda0=log^γ N. Use inner angular cutoff theta2²=(log N)^K/m with fixed large K (chosen below) and m~N, so ||g_w−1|| in the fixed packet Fourier norm of 109ff3a6 is t=O(N^-1/2 polylog), g_w=1+(w−1)g. The conditioned scalar band theorem 109ff3a6 gives actual finite-dimensional B_N(g_w) with
    ||B_N(g_w)−AW(g_w)U||≤C(h²+h t)
including the usual Weyl-to-AW O(h t) difference (constant cancels). The small complex Fourier ball version is valid also for these tiny radial exterior w, without asserting contractivity there. This is an operator norm comparison. Its raw trace telescope costs N m h t, too large at the natural signed scale; DO NOT use it.

Instead use the exact finite pressure proof a023724b on physical K_w=AW(g_w)U. Its polar logarithm, short coboundary similarity with condition 1+o(1), and singular-value comparison produce an exponential trace upper bound. Replacing K_w by B_N(g_w) in this same bounded similarity costs op perturbation O(h²+h t), inducing multiplicative singular-value power cost exp(O(m(h²+h t)))=1+o(1). Since the ideal comparator singular values are ≥1−o(1), the argument applies equally to this genuinely nonnormal scalar band. The finitely large K in theta2 changes only powers of logN; all residuals m L²(u+theta2²)², m(theta2+|u|)^3, and m L(theta2+|u|)(u+theta2²) remain o(1). Thus without a trace norm telescope,
    |Tr B_N(g_w)^m| ≤ C N exp[m u a − c a min(m θ²,lambda0)]
throughout the inner arc, by the same real AW convex trace and actual finite Gibbs moment argument. No claim that scalar band is unitary.

The exact graph of M_gw E_N (old TRACE765 feedback) is the original corrected root coefficient times the literal base mark and exponentially contracting vertical determinant. At inner w its scalar mark Fourier norm differs from constant by t=N^-1/2 polylog. For every deck character, per-date bounded-digit phases of TRACE1521 multiplied by g_w stay within fixed analytic Fourier budgets; their guiding norm is ≤1+C(|u|+h), by actual AW near-contraction (real mark |g_w|≤e^{max(u,0)}) and fixed-order Weyl/AW or polar comparison for digit phases. Connected return estimate O(h) and block Gronwall give the uniform signed bound C N exp(C m|u|). The multiplier D−1 from e237bacb has quotient Wiener norm O(N^-1), so literal β versus old corrected graph signed error ≤C exp(C lambda0). Vertical determinant omission absolute exp(−c m+C lambda0), inner band complement trace O(N 2^-m). Consequently Z_m(w) differs from its actual scalar band trace by at most exp(C lambda0), throughout inner arc. In Cauchy bound this error times theta2 exp(|u|k) is N^-1/2+o(1), negligible even relative to sqrt(N/a) exp(−lambda0).

## 2. Outer arc actual signed damping remains available

On |w|=e^u, normalize real slice mark by exp(max(u,0)). For tiny u this normalized scalar g̃_w has modulus ≤1 and on actual half plateau its pointwise squared loss ≥cθ² uniformly on principal angles (adjust small constants, both normalized coefficients nonnegative and close1). Use the same inner buffered deep observing χ and actual signed one-body complex phase damping of 6a97ed5f (3), with its required p≥h(logN)^{K0} threshold. Our fixed K chosen sufficiently large makes theta2²≥h(logN)^{K0+1}. Exact W6 ratio O(1), real marked transfer and vertical removal give
    |Z_m(w)|≤C N exp[C lambda0−c m θ²/J]+O(e^-c m+C lambda0),
J=O(logN), throughout outer arc. Its contribution to radius-e^u Cauchy includes exp(−uk)≤exp(lambda0), and is superpolylog small relative to sqrt(N/a) exp(−lambda0) by taking K−1>γ. Inner band term integrates exactly as a023724b, yielding sqrt(N/a) exp[u(am−k)]. Choose sign of u according to k−am. This proves asserted literal signed coefficient cap. The actual scalar chronological product is cyclic invariant, no first-entry reroot distinction.

## 3. Exact positive two-variable covariance law of the same literal mark

Define exact same-geometric pair contribution for small unit w,v:
    D_m^{geo}(w,v)=Σ_x d(x)|β_m(x)|²
     ∏_{j<m}(g_w(F^j x) overline{g_v(F^j x)}),
where d(x) is actual least period. Both full-period mark factors cyclic invariant, so this is the diagonal for pairs of possibly different reroots of one geometric orbit. Write b(x)=g(x)(1−g(x)), b̄_phys=∫b dx, and
    σ_g²=Σ_{j∈Z} ∫(g−ḡ)(g∘F^j−ḡ) dx,
actual classical Green–Kubo variance of this moving observable. Fixed Hölder exponential mixing, sup and L² bounds imply absolute summability and 0≤σ_g²≤C a loglogN (split short lags at C loglogN with O(a) covariance; long tail smaller). No universal limiting value of σ_g²/a is asserted.

For fixed real s,t, put w=exp(is/√(ma)), v=exp(it/√(ma)). Exact principal logarithm near 1 yields uniformly on a fixed Hölder space
    H=log g_w+overline{log g_v}
      = i(s−t) g/√(ma) − (s²+t²)b/(2ma)+ O((ma)^−3/2 polylog).
The actual symbolic periodic partition theorem (weighted_periodic_equidistribution.md uniform complex small Hölder perturbation) gives stability-weighted marked partition e^{m P(f+H)}+O(e^-cm), with physical boundary and literal determinant conversion controlled exactly as in a832d294. Here Re H≤0, so positive boundary weights do not inflate. Uniform third-order analytic pressure Taylor at fixed potential, derivative area integration and second derivative asymptotic variance (equivalently differentiate normalized finite-window Gibbs mgf twice and use summable covariance) give
    m P(f+H) = i(s−t) sqrt(m a) − (s²+t²)b̄_phys/(2a)
               − (s−t)² σ_g²/(2a) + o(1).
Cross terms involving quadratic H and cubic pressure remainder are O(N^-1/2 polylog a^-3/2)=o(1). Exact a vs area ḡ differs N^-1+o1. The uniform relative error is legitimate even for s≠t: real exponent magnitude is O_{s,t}(loglogN), so e^{m Re P} is at least a fixed inverse log power. Literal β amplitude-squared versus determinant weight has uniform O(m/N²+.22^m)=O(N^-1) relative error from e237bacb, causing absolute error O(N^-1) for the normalized partition since |g_w g_v|≤1. This is negligible relative to the inverse log lower bound. Proper repeated geometric roots cost exponentially little after d(x)/m normalization, exactly as in a832d294. Hence
    D_m^{geo}(e^{is/√(ma)},e^{it/√(ma)})/m
      = exp[i(s−t)sqrt(ma)−(s²+t²)b̄_phys/(2a)
                         −(s−t)²σ_g²/(2a)] (1+o(1)).
This is a complex covariance law, not just the equal-variable modulus envelope: its Fourier interpretation is a common classical occupation fluctuation of variance σ_g²/a plus independent conditional Bernoulli noise of variance b̄_phys/a on each of the two marks. The identity only describes the positive geometric part, not the complete signed pair. It retains actual σ_g² rather than assuming independent microscopic returns.

## 4. Canonical direction still unresolved

The full signed covariance is Z_m(w) overline{Z_m(v)} (rank-one kernel in occupation Fourier indices), and the same-geometric diagonal above is a positive semidefinite kernel before subtracting it. Distinct-geometric signed contribution is their difference. At w=v=1 the diagonal is m+o(m) while the complete signed kernel is the original trace modulus square. The signed off-mean strip erasure confines its occupation Fourier coefficient vector, but its relative phases inside the strip are not determined by the positive Gaussian kernel. In particular positivity of the diagonal alone cannot control the all-ones occupation direction w=1. The natural scalar induced boundary L² and canonical J₂ stay open.
