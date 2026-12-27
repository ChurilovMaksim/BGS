# Green-potential domination for the circular Gibbs density mixture

**Registry:** BGS-TRACE-1585.


**Status.** General conditional consequence of the circular Gibbs residual classification and its harmonic shielding law. No native residual estimate, native mixing law or universal unbounded statistic is inferred. This identifies additional necessary restrictions beyond the inverse-density and first moment tests.

Let the exact finite-circle β=2 bounded resampling residual condition (C) hold for N deterministic labels on the unfolded circle of circumference N, translated by a Haar origin. Use the already audited circular residual selection theorem: along any weak subsequence the limit is a mixture of Sine_{2,m}, with joint hidden complex field Z=m+iY supported on the positive real ray and imaginary axis (mY=0). Denote by μ the subprobability distribution of m restricted to m>0. The remaining vacuum mark obeys the positive shielding law

    Pr(m=0,Y∈dy) = [P_1(y) − ∫ P_x(y) μ(dx)]dy,
    P_x(y)=x/[π(x²+y²)].

Its derivation preserves the harmonic mean of H_N(0)=1 and the positive-real analytic fields H_N(z). In addition, for 0<p<1 the circle-mean p moment is at most sec(πp/2), uniformly at all radial widths. We prove that, for every z in the right half-plane with z≠1,

    ∫ G(z,x) μ(dx) ≤ G(z,1),                 (1)
    G(z,x)=log |(z+x)/(z−x)|.

G is the positive Dirichlet Green kernel of the right half-plane evaluated at a positive real source; G(x,x)=+∞. This is exact Green-potential domination, not just comparison of two moments.

For any fixed z with Re z>0, z≠1, subharmonicity of log|H_N−z| and H_N(0)=1 yield mean ≥ log|1−z|. The uniformly bounded positive fractional moments give uniform integrability of its positive logarithm. Truncate below at −K, pass to weak convergence in the slowly resolved fields, then let K→∞ using monotone convergence for the negative parts; the limiting inequality is E log|Z−z|≥log|1−z|. In particular its negative part is integrable. This step remains valid for real z>0, where a possible atom of Z at z would otherwise cause a logarithmic divergence.

The elementary Poisson-log identity for y on the imaginary axis is

    ∫ P_x(y) log|iy−z| dy = log|x+z|      (x>0, Re z>0).    (2)

Indeed log|w+conj(z)| is harmonic on the right half-plane with boundary values log|iy−z| (since |iy+conj(z)|=|iy−z|). The Poisson formula follows also by differentiating with respect to Re z and using convolution of the two Cauchy Poisson densities; the integration constant is fixed by Re z→∞. The integrals are finite: log|iy−z|≥log(Re z), and log growth is at most a constant plus log(2+|y|). The total positive mixture of P_x is pointwise bounded by P_1 by shielding, so Tonelli applied after subtracting the finite lower bound justifies interchanging the μ integral. Inserting the shielding formula gives

    E log|Z−z| = log|1+z| + ∫ [log|x−z|−log|x+z|] μ(dx).

The integrals of positive logarithms are finite by the p moment; the negative part at a real positive z is finite by Jensen above. Rearrangement gives (1).

**Consequences.** (a) μ has no atom at any m≠1: evaluate (1) at z=m. Thus discrete new-density phases (including a mixture of vacuum with a single positive density other than one) cannot arise from the true circular residual, even if the limit has lost part of its unit intensity. This conclusion requires neither no-vacuum nor M2. A nontrivial continuous distribution of positive densities can still occur in nonnative examples; (1) alone does not force purity.

(b) For an interval [a,b] compactly contained in (0,∞) and not containing 1, (1) gives a uniform log-concentration cap: for t∈[a,b], 0<ε<a/2,

    μ([t−ε,t+ε]) ≤ max_{t∈[a,b]} G(t,1) / log(a/ε).

Indeed t+x≥a for x∈[t−ε,t+ε], and |t−x|≤ε. This uniform bound excludes atoms even quantitatively at any fixed positive density separated from 1. No bound of this type is asserted uniformly at 1 or 0.

(c) A discrete ergodic-density spectrum under (C) permits only the mixture v vacuum+(1−v)Sine₂. Its intensity is 1−v, so exact preservation of intensity already forces v=0, without a second-moment cap. This is a conditional general classification, not a proof of countability for native limiting densities.

(d) The inverse-moment and mean constraints follow directly by taking z real tending to 0 and ∞ respectively, since G(z,x)≥0 and for fixed x, G(z,x)/2z→1/x as z↓0, zG(z,x)/2→x as z→∞. Fatou compares with the source at 1. This also cross-checks the previously proved shielding bounds.

The restriction to positive real source densities and the exact circular analytic mean are essential. Arbitrary stationary line DLR mixtures need not satisfy (1). Neither the native residual nor its hidden density law has been established. The logarithmic domination norm is a necessary consequence; no sufficiency statement for realization of an arbitrary μ with this property is claimed.
