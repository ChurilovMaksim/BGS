# A normalized native Gibbs marking of contact-compatible orbit pairs

Registered scope: **BGS-TRACE-889**.

Keep the exact unrestricted twisted orbital coefficients β(v)=b(v)f(v) of the physical fixed map, with b>0 and |f|=1. The preceding reversible construction can be made heat-bath reversible for p(v)=b(v)²/Z, Z=Σ_v b(v)²: for an anchored square S use the same gate selection mass (g+1/L)/C₀, but send a vertex v∈S to w∈S with probability p(w)/p(S). Keep the exact positive stay complement. The flow for that square is (g+1/L)p(v)p(w)/(C₀p(S)), symmetric in v,w, even after adding duplicate labeled states. Hence every T_i is p-reversible. Inside any square the four exact b moduli are comparable, so the good first-crossing geometry gives a fixed relative loss for the weighted local unit phasor average (pairwise variance identity again). Stay and all other labels are bounded by their mass.

The exact path expansion still has the same small interactions. For each label its extra softmax factor uses only logits 2Re(C_h(v+δ)−C_h(v)) inside a square, not the absolute log p(v). A distant earlier change alters each logit by the previous mixed Hölder-local estimate; log-sum-exp is 1-Lipschitz in the sup norm. The gate floor and wait complement retain their previous logarithmic bounds. The single-block unary sums of absolute weight are exactly one, with a fixed loss in the signed sums. The same telescope and product argument therefore gives `||Tf||∞≤e^-ct` for the chain T=T_1⋯T_t of t≈m/log N blocks, with no prefactor b(k) left in the unit phasor formulation.

Set K=T^{*p}T. Then K is a reversible positive semidefinite Markov kernel, and the pair probability p(v)K(v,w) equals
`Σ_k p(k) T(k,v)T(k,w)`.
The normalization is exact; its signed phasor score is
`〈f,Kf〉_p=||Tf||²_p≤e^-2ct`.
Equivalently the unnormalized engineered mark on the ordinary amplitudes is
`M(v,w)=b(v)K(v,w)/b(w)=√(K(v,w)K(w,v))∈[0,1]`.
It is symmetric, and the normalized absolute sum is Σ_(v,w) b(v)b(w)M(v,w)/Z=1. One should not infer that M/Z is necessarily ≤1. This marking uses actual fixed-strength coefficients rather than a surrogate ensemble; it is deliberately not the natural covariance kernel or the unmarked trace.

Every row's two outputs change aliases only in the same far active block and are uniformly exponentially close in a distant observation window, in phase space and in the local Green block. Distinct physical unrooted orbits have mass 1−o(1): at a block the good square has at least two distinct increments with probability≥c, so the maximum probability of any *aggregate increment* is ≤1−c. Disjoint supports make different complete increment vectors distinct alias points, because a difference of vectors with sup≤2 cannot be a nonzero 4H0 lattice vector. Thus max_{k,v}T(k,v)≤(1−c)^t even with repeated labels. At most 4m rooted cover positions can lie on the same unrooted physical orbit as a given one, so the removed probability is ≤4m(1−c)^t. The sign score changes by at most that probability and is still negligible.

## Positive-mass smooth same-port observation

On the disjoint union of twists take p proportional to b² and use block-diagonal T. Each physical rooted orbit has exactly four lift copies, so the projected law is the exact physical square weight. By the established physical stability-weight law and W6 modulus comparison (on m comparable to N the relative correction is O(m/N²)+O(.22^m)), this law converges against fixed Hölder tests to normalized invariant area. Let i be far from the active block, χ≥0 a fixed nonzero smooth test supported within a physical port strip or torus patch, and multiply the engineered pair law by
`D_N(v,w)=χ(x_i(v))χ(x_i(w)) Σ_(ell∈Z²) exp(−π N |x_i(v)−x_i(w)+ell|²)`.
Uniformly across outputs v,w of reference k this equals χ(x_i(k))²+O(poly(N)ρ^dist(i,B)+e^-cN), by the geometric local bounds and differentiation of the periodized Gaussian. Replacing D_N by that reference value, the absolute mass tends ∫χ² dx>0 and the signed score is bounded by the same replacement error plus ||χ||∞² e^-2ct. Removing same physical unrooted orbits changes these by o(1). This establishes positive-mass smooth contact cancellation **with the explicit engineered marking**. Dropping M or using sharp exact meeting constraints is not licensed.

For comparison only, exact stationarity with p_1 proportional to b also transfers a *relative* gain to an unmodified positive smooth test whose log varies o(1) under all shifts far from its observation block. Average independently on both shores with the p_1-reversible heat bath, replace D(v,w) by D(k,l) using that log-stability, and use ||Tf||∞. The error is (e^ε−1) times the unmodified positive mass if the log variation is bounded by ε. This applies to products of periodized Planck Gaussians at dates separated from the active block; it gives no absolute estimate when that mass grows exponentially and says nothing about a sharp, singular, or all-dates contact weight.
