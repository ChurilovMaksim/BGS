# General small-output-clock mixed cot profile: exact vacuum mass and sharp inverse-density slope

**General actual weak-limit detector, independent of Sine-mixture classification.** Let U_N be any finite unitaries with common uniform origins at circumference N and rooted weak subsequential limit P, of stationary intensity ≤1. Let Λ be its invariant component density from the ordinary ergodic theorem. With actual positive cot mixed Q_m^mix, use ν_N^mix=Σ(Q_m^mix/m²)δ_{m/N}. The previously proved UI-free exact weak renewal (c6cc40b6) identifies ν_P^mix=f_P(ℓ)dℓ on ℓ>0. We prove that arbitrarily small *output* clock windows of this genuine mixed sector recover vacuum probability, and their first deficit slope bounds (and under finite expected root distance, equals) inverse component density. Thus a CUE lower at small clocks to only *first order* forces unit component density, even without any stationarity-to-Sine-mixture premise. No actual native lower is claimed.

## 1. Inputs and notation

Positive measures σ_{P,t} of mass≤1 are determined by

    ∫ e^{-2s a} dσ_{P,t}(a)
      = E_P ∏_{x∈ξ}(1+t(t+2s)/(s²+4π²x²))^-1, s,t>0.      (1)

σtilde_{P,t}=σ_{P,t}−e^-t δ0 is positive by finite weak convergence after removing p=0; atomic mass is E e^-tΛ−e^-t. The density formula and cap from c6cc40b6 are

    f_P(ℓ)=4π/(1+ℓ)−4π∫_0∞∫_{a<ℓ}(ℓ−a)e^{-t(ℓ−a)}
                                         dσtilde_{P,t}(a)dt,     (2)
    0≤f_P(ℓ)≤4π E[Λ/(ℓ+Λ)]≤4π/(1+ℓ),   a.e. ℓ>0.        (3)

Λ∈[0,∞) a.s., EΛ≤1; Λ=0 component is empty a.s. because conditional stationary first intensity zero, and conversely every empty component density zero. For positive Λ, #ξ([-R,R])/(2R)→Λ a.s. by the two-sided ergodic theorem. All statements below use (1)–(3) only, not a local count second moment or sine laws. Let w≥0 nonzero continuous compact support in J=[a0,b0]⊂(0,∞). Define actual output-clock rescaled mean

    M_δ(P,w)=δ^-1∫ w(ℓ/δ) f_P(ℓ)dℓ,

which equals lim_N δ^-1∫w(ℓ/δ)dν_N^mix along this subsequence for every fixed δ>0, by the already proved weak transfer.

## 2. Vacuum mass: no finite mean spacing assumption

Fix u>0, and let ρ_{δ,u} be pushforward of σ_{P,u/δ} by a→a/δ. Its Laplace at s>0 from (1) is

    ∫ e^{-2s b}dρ_{δ,u}(b)
      =E_P ∏_{x∈ξ}[1+u(u+2s)/(s²+4π²(δx)²)]^-1.         (4)

On Λ>0, #ξ([−1/δ,1/δ])→∞; each factor within that interval is at most [1+u(u+2s)/(s²+4π²)]^-1<1, so product→0. On vacuum it is1. Dominated convergence gives Laplace limit v:=P(Λ=0) for EVERY s>0. Since ρ mass≤1, positive measure subsequence compactness vaguely and Laplace uniqueness imply ρ_{δ,u}→v δ0 vaguely (exponential Laplace tails uniformly vanish). The analogous rescaled σtilde has the SAME limit, since subtracted atom e^{-u/δ}→0. This uses actual weak stationary density, not an independence approximation.

In (2) put ℓ=δx,t=u/δ,a=δb. Fubini with nonnegative transfer kernel gives

    M_δ=4π∫ w(x)/(1+δx)dx −4π∫_0∞∫_{b≥0} K_w(u,b)
                            dρtilde_{δ,u}(b)du,
    K_w(u,b)=∫_{x>b} w(x)(x−b)e^{-u(x−b)}dx.             (5)

For fixed u>0 K_w continuous in b≥0, zero for b≥b0. Uniform bound K_w≤C_w and ≤||w||∞/u², the latter by integrating x−b over positive half-line. Thus integrable in u, independent δ. Apply vague convergence at each u and dominated convergence in (5); the inner limit is v∫ w(x)x e^{-ux}dx. Its u integral v∫w. The result is

    lim_{δ↓0} M_δ(P,w) = 4π(1−v)∫w.                      (6)

**Important:** this is averaged over output-clock windows, not a claimed pointwise f_P(ℓ) limit. Without averaging, the analogous tail kernel bound is only O(1/u), not integrable. In particular if actual finite mixed-sector mean saturates 4π∫w in the successive liminf_N then δ↓0, every weak subsequence is vacuum-free. No CUE pair or local law assumption.

## 3. First deficit slope: general unit-density detector

Define

    D_δ(P,w)=[4π∫w−M_δ(P,w)]/[4πδ∫ xw(x)dx].           (7)

By elementary algebra in (3),

    D_δ ≥ [∫ xw(x)E(δx+Λ)^-1 dx]/∫xw(x)dx.             (8)

As δ↓0 this tends E Λ^-1 by monotone convergence (1/0=∞). Thus

    liminf_{δ↓0}D_δ ≥ EΛ^-1 ≥ 1/(EΛ)≥1,                 (9)

with infinite interpretation if EΛ=0. Strict Jensen for the reciprocal on positive half-line shows EΛ^-1=1 with EΛ≤1 iff Λ=1 a.s. Consequently ANY actual spectral sequence whose mixed observable meets

    limsup_{δ↓0} limsup_{N→∞}
      [4π∫w−δ^-1∫ w(ℓ/δ)dν_N^mix(ℓ)]
                        /[4πδ∫xw] ≤1                   (10)

has unit component density on EVERY rooted weak subsequence, without prior Sine-mixture classification, first-count UI or SP-prefix estimate. In particular CUE mixed-clock lower to first order suffices: for unit Sine, exact formula 69d89dd1 gives f_1(ℓ)=4π−2π log(1+2ℓ)=4π(1−ℓ+O(ℓ²)) at small ℓ, hence D_δ→1. One may replace limsup_N by suitable lower mixed mean along a chosen subsequence; order N→∞ at fixed δ then δ↓0 essential. No simultaneous moving δ_N convergence presumed.

This also gives quantitative density control: if EΛ^-1≤1+ε, then E[(Λ−1)²/Λ]=EΛ−2+EΛ^-1≤ε, and Cauchy yields E|Λ−1|≤sqrt(ε EΛ)≤sqrt ε. Moreover 1−EΛ≤ε/(1+ε) by Jensen. These facts apply whenever liminf D_δ≤1+ε, not only exact saturation. Vacuum causes divergence by (6), and more generally atoms near zero may cause infinite slope without vacuum. The first-order target (10) is weaker than a fixed compact-band full CUE mixed identification; it remains a genuine physical lower requirement, not a consequence of pure deterministic trace prefixes.

## 4. Exact slope if expected nearest-point distance finite

Assume E d(0,ξ)<∞, with d=∞ on vacuum. From (1) by monotone convergence as s↓0 for the left-hand transform,

    σ_{P,t}([0,∞)) = E∏_{x∈ξ}(1+t²/(4π²x²))^-1.          (11)

The right equality is by product convergence at positive t: a.s. no point exactly at root (stationary locally finite intensity), sum_{|x|>R} x^-2<∞ a.s. from intensity expectation, and for fixed t,s small tail bounded C_t∑x^-2 uniformly. Then bounded convergence over configurations. Keeping only the nearest point at distance d gives

    σ_{P,t} mass ≤E[1+(t/(2πd))²]^-1,
    ∫_0∞ σ_{P,t} mass dt ≤π² E d<∞.                     (12)

Calculation: ∫_0∞ (1+(t/(2πd))²)^-1 dt= (π/2)2πd=π²d. Positive σtilde mass≤σ mass, giving integrable dominating t. From (2) compute exact pointwise a.e. deficit quotient

    (1−f_P(ℓ)/(4π))/ℓ
       =1/(1+ℓ)+∫_0∞∫_{a<ℓ}(1−a/ℓ)e^{-t(ℓ−a)}
                                       dσtilde_{P,t}(a)dt.       (13)

For fixed t, the inner contribution tends exactly σtilde_{P,t}({0}) as ℓ↓0, by bounded convergence w.r.t. finite measure; domination using (12) proves

    lim_{ℓ↓0}(1−f_P(ℓ)/(4π))/ℓ
       =1+∫_0∞[E e^-tΛ−e^-t]dt = EΛ^-1.                (14)

Use the canonical pointwise version given by the RHS of (2); the equality also holds for averaged D_δ by the same uniform domination. To justify separating the last integral, since E e^-tΛ≥e^-t and σtilde atom integrable by (12), it follows ∫ E e^-tΛ<∞ and hence EΛ^-1 finite by Tonelli. Formula (14) is an exact inverse-density slope for a large general class of stationary laws, not only sine processes. Finite expected distance is only sufficient for sharp equality; inequality (9) is unconditional and stronger for density pin. Finite mean nearest distance is a genuine width condition, cannot simply be deduced from first intensity one.

## Finite algebraic and non-Sine adverse controls

Unit-density rigid lattice (uniformly rooted) is NOT Sine₂, but has the same inverse slope1. In fact exact clock matrices with D(z)=1−z^N yield A_v=(1−z^N)/(1−c^Nz^N), hence positive W_p only at p=jN, where W_p=(1−c^N)² c^{2(p−N)}. Mixed renewal below the first such prior clock gives exactly Q_mix,m/m²=4π/(N+m) for m≤N. Limit f_clock(ℓ)=4π/(1+ℓ) for ℓ<1. Density Λ rescales clock atom support to jΛ and yields f=4πΛ/(ℓ+Λ) for ℓ<Λ. This checks same vacuum/inverse-density detector for arbitrary finite mixtures of scaled lattice processes (and shows it does NOT identify Sine). `verify_mixed_cot_small_clock_density_slope.py` SHA `f16180779c23ad7e1aa15f317a48f577f0226aef61d6e2c62fbe793ea5fa8e94` verifies 385 exact rational finite clock Beta renewal cases, 500 exact reciprocal gap inequalities, 500 small-slope comparisons of distinctly different sine/lattice profiles and 500 vacuum controls. Normal/optimized JSON identical SHA `c0d1fec0b417139e49977684ccac3ed3bd5e7cd09769a028b5ecc8d365128d52`. They check detector arithmetic/limits at bounded controls, not actual native premise (10). Slope equality may fail in general without finite expected d; (9) is the unconditional inequality, and no determination of arbitrary local law follows from saturation.
