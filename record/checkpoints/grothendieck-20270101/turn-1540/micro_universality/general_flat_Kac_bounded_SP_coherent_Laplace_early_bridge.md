# Flat Kac early amplitude is a coherent Laplace transform of bounded old SP ratio coefficients

**Scope.** Exact raw finite scalar unmarked determinant of any unitary, including multiplicities. A direct quantitative comparison connects the actual bounded early Kac detector to the bounded old sign-preserving ratio measure, avoiding singular t^-2 cot log-production (which can diverge under weak Sine with rare clusters). The previous fixed-Beta atom theorem `general_SP_clock_measure_density_escape_and_mixed_renewal_weak_continuity.md` SHAc6cc40b6 and maintained TRACE1599 already give qualitative density criteria; we add the finite coherent coefficient transform and two-way quantitative early control, not a first discovery of density detection. The complete native SP coefficient evaluation remains open.

## 1. Radial old ratio and exact flat Laplace integral

Let D(z)=det(I−zU), M(z)=N^-1 Σ_(m≥1) p_m z^m and G=1+M, H=1+2M. Re H>0, Re G≥1/2. For u≥0 define the genuinely old analytic ratio

    A_u(z)=D(z)/D(e^(-u/N)z)=Σ_(m≥0) A_(u,m) z^m,
    log A_u(z)=−∫_0^u M(e^(-t/N)z)dt.                     (1)

The constant is 1. Its norm is ≤e^(u/2) because Re M≥−1/2. Equivalently e^-u |A_u|²≤1 by the exact positive factor cap. Define the positive bounded measure σ_(N,u)=e^-u Σ_(m≥1)|A_(u,m)|² δ_(m/N), of total mass ≤1. This is the old SP measure including only positive clocks and choosing the precise exponential Beta variation 1−e^-u/N instead of u/N. It has the same limiting fixed-u transform as the previously verified c6cc40b6 (or check using its same local product/tail proof with this difference). No sign-preserving primitive coefficient claim beyond the existing exact ratio identity.

The flat Schur return is exactly B=1−1/G and

    1/G(z)=∫_0^∞ e^(−u) exp(−uM(z))du.                     (2)

This ordinary integral converges uniformly on compact disks (even the bound e^-u/2 is uniform). Define C(z)=∫_0^∞ e^-u (A_u(z)−1)du, analytic and with C(0)=0. Its coefficient is the coherent signed amplitude integral, before modulus squares. Unlike the cot log-production formula use no divergent amplitude or near-zero Taylor division.

## 2. Exact dimension-free comparison on the early clock band

On r=e^-h/N, differentiating the finite Herglotz kernels gives pointwise |∂_h H|≤Re H/h (since 1/(N sinh(h/N))≤1/h). Thus for uniform common angle θ, exact E Re H=1 yields

    E_θ |∂_t M(e^(-t/N) r e^(iθ))|≤1/[2(h+t)].

Use (1) and integrate twice to get E|log A_u+uM(z)|≤u²/(4h) on |z|=r. Both compared log exponents have real part ≤u/2. Segment interpolation therefore gives |A_u−exp(−uM)|≤ e^(u/2)|log A_u+uM|, as well as the trivial bound 2e^(u/2). Multiply the two bounds and integrate over θ, obtaining

    ||e^-u (A_u−exp(−uM))||²_(L²(r)) ≤ (u²/(2h)) e^-u.     (3)

There is no use of E|M| finite uniformly in N at fixed h (not generally true); the exponential depth parameter in (1) avoids that endpoint error. Minkowski in (2),(3) yields ||B+C||_(L²(r))≤C/√h. By analytic Parseval, choosing h=1/η,

    || [z^m](B+C)_(1≤m≤ηN) ||_ℓ² ≤ C √η                   (4)

uniformly N, including empty low bands. In particular with true flat early return mass P_flat(ηN), Minkowski and Cauchy–Schwarz in the convergent u integral give the one-sided positive bound

    sqrt(P_flat(ηN)) ≤ C√η + sqrt( 2∫_0^∞ e^(−u/2)
                                            σ_(N,u)([0,η])du ).    (5)

Indeed prefix C-norm ≤∫ e^(-u/2) sqrt(σ_(N,u)([0,η]))du, and ∫ e^(-u/2)du=2. The signed coherent C is an even sharper test via (4); (5) is a sufficient positive replacement. This weight is integrable near u=0 and at ∞, and the total bounded mass ≤1 avoids all rare-cluster cot entropy effects.

Conversely for every fixed u≥0, |exp(−uM)−1|≤C_u |B| pointwise throughout the disk: on |B|≤1/2 use M=B/(1−B), analytic exponential segment estimate with Re(−uM)≤u/2; on its complement use the bound 1+e^(u/2)≤2(1+e^(u/2))|B|. Combining this with (3), Parseval at h=1/η and the full coefficient mass ≤1 of the finite Blaschke B yields, for 0<η≤1,

    σ_(N,u)([0,η]) ≤ C_u[ η + P_flat(√η N) + exp(−2/√η) ]. (6)

Here the last term is the weighted high-clock B tail beyond √η N. Integer floors are harmless since terms in that tail satisfy m/N>√η. Dominated convergence using σ total ≤1 and e^-u/2 integrability shows that dimension-first vanishing of the early flat Kac energy is equivalent to dimension-first vanishing of the weighted integral in (5), even without assuming convergence of the old point laws. Indeed if P vanishes, (6) makes limsup_N integrand →0 for each u, apply dominated limsup; reverse from (5). By the independently verified Kac theorem this exactly detects unit component density on every weak rooted subsequence. The coherent transform (4) and explicit estimates are finite; no new weak-law approximation premise.

**Actual signed pathway.** The original full SP primitive coefficient mechanism applies to A_u with a real radial depth shift of order u/N. Unlike the stronger integrated cot-log target, the exponentially weighted bounded measure in (5) is necessary even if rare clusters spoil square-count UI. A true native uniform bound or dimension-first fixed-u estimate on its early positive-clock mass, with a genuine full signed original ratio rather than engineered selected chart tags, would therefore pin the central native density. Current constructive positive/negative same-aperture linked tags solve only selected induced-return subfamilies and do not give the requisite complete unmarked σ_(N,u). No native long estimate or Sine/J2 proof claimed.
