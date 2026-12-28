# Actual realized nonpair common near-modes retain positive pair-window coherence cost on every diverging clock horizon

**Companion to BGS-TRACE-1812.** Actual pair-window weighted commutator cost for any diverging horizon has positive liminf on genuinely realized qualitative diffuse nonpair vectors and their separate near-charge/broad projections; exact shift d_k≤d_{j+k}+d_j+2kr, sine weight shift, fixed-date atomless pairing difference only. No growing-date Egorov, no rate o(1/log N), no quantitative broad gap refutation.

**Companion, qualitative near-mode obstruction with a quantitative positive cost lower bound.** Use the exact true pair-window cost in `native-pair-clock-window-commutator-cost.md` SHA256 `1988053b325fb3f1192c4b7720185f9c689b97714a8d81da0fe8538e0aab7687` (candidate TRACE1810) and the genuine realized quantum nonpair joining near-modes from `native-quantum-nonpair-joining-near-charge-realization.md` SHA256 `7ec1ecb221aae7e91ace4aa955be359abb5e6e2688f2463bfd645b243f130cc2`. The new mechanism is an exact two-shift triangle inequality using only the **fixed-date** common-clock residual. It transfers a positive cost at one fixed date to a macroscopic lower bound of the actual weighted cost over **any** diverging clock horizon, even J_N~log N or much larger, without growing-time Egorov. It does not show the realized near-modes have the small rate o(1/log N) assumed in TRACE1810's quantitative high-sector gap argument, and does not disprove any polylogarithmic broad contraction or BGS universality.

## 1. Uniform finite deterministic translation inequality for pair holonomy costs

On the true balanced four-leg Hilbert space fix an opposite-sign pair A and complementary pair C, with true pair clocks Q_A,Q_C, commuting and Q_all=Q_A Q_C. Let R=R_l^A be a genuine unitary pair holonomy. For unit X and phase |z|=1 put r=||(Q_all−z)X||. For each integer j≥0 define

    R_j=Q_A^{-j} R Q_A^j,
    d_j=||(R_j−R_0)X||∈[0,2].                               (1)

By exact actual covariance R_j=R^A_{B^{-j}l}, hence d_j is exactly the square-root cost appearing in TRACE1810 at date j (unitary left multiplication gives the equality with ((R^A_{B^{-j}l})*R_l^A−I)X). For any fixed nonnegative integer k and ANY integer j≥0,

    d_k ≤ d_{j+k}+d_j+2k r.                                (2)

Proof: the common-clock telescope gives ||Q_all^kX−z^kX||≤k r. Multiplying by Q_C^{-k} yields ||Q_A^kX−z^k Q_C^{-k}X||≤k r. Since R_j−R_0 acts only on A, it commutes Q_C and has op norm ≤2. Exact conjugation gives R_{j+k}−R_k=Q_A^{-k}(R_j−R_0)Q_A^k. Thus

    ||(R_{j+k}−R_k)X|| ≤ ||(R_j−R_0) z^k Q_C^{-k}X||+2kr
                          =d_j+2kr .

Insert R_{j+k} between R_k and R_0 to prove (2). Crucially, no error proportional to j occurs; the clock shift cost is only k r. There is also no approximation or truncation of the exact R_j at arbitrarily large labels.

Let w_j=2/(J+1) sin²(π(j+1)/(J+1)), 0≤j<J, be the exact normalized nonnegative taper weights of TRACE1810, and let S_{l,J}=∑_j w_j d_j². For integers 1≤k<J, (2) implies

    d_j²+d_{j+k}² ≥ (d_k−2kr)_+²/2

for 0≤j<J−k by the ordinary squared triangle inequality. These weights satisfy max w_j≤2/(J+1), ∑w_j=1, and |w_{j+1}−w_j|≤2π/(J+1)² by the bounded derivative of sin². In particular

    ∑_{j=0}^{J−k−1}w_j ≥ 1−2k/(J+1),
    ∑_{j=0}^{J−k−1}w_j d_{j+k}²
          ≤ S_{l,J}+4∑_{i=k}^{J−1}|w_{i−k}−w_i|
          ≤ S_{l,J}+8π k/(J+1).

The first d_j² sum is ≤S_{l,J}. Summing the pointwise lower and rearranging gives the explicit bound

    S_{l,J} ≥ (d_k−2kr)_+² [1−2k/(J+1)]/4 −4π k/(J+1).      (3)

The inequality is still valid when its right side is negative, as S≥0. Thus for any common near-mode sequence r_N→0, any J_N→∞, and any fixed k for which d_{k,N}→d_k^{lim},

    liminf_N S_{l,J_N} ≥ (d_k^{lim})²/4.                     (4)

One may first pass to subsequences if fixed-date norms merely have positive lower limits. This is a genuine exact finite comparison for arbitrary horizons J_N, independent of semiclassical symbols, charge width, or frame sizes.

## 2. Positive actual cost on the genuine four-distinct near-common-charge vectors

Apply to the actual exact-unitary vectorized X_N obtained in the companion realization theorem. It obeys ||(Q_all−I)X_N||→0 and all fixed collective winding defects tend zero. Its physical Husimi limit ν is the atomless relatively-independent conditional same-sum joining (1) of that theorem; it has exactly flat same-sign quantum marginals before projection. For selected pair A, let v=h(z_out)−h(z'_in) and let σ_A be its law under ν. For fixed t and first same-sign pair, the chosen second-sign coordinate is atomless under κ_t, since that coordinate determines the entire second pair on its additive fibre and κ_t atomless. Consequently σ_A has no atoms (condition first, then integrate). Because L is hyperbolic, Fix L is finite; hence σ_A(Fix L)=0. This proof uses directly the attaining joining's conditional independence and does not need the separate Fourier-mean exclusion of half-torsion fixed points, although that exclusion also holds by TRACE1613.

For fixed k,l, fixed-winding ordinary holonomy symbols of TRACE1293 and positive coherent comparison (now ordinary fixed winding labels B^{-k}l, no growing approximation) give exactly

    d_{k,l,N}² → I_{k,l}:=∫ |e((l−B^{-k}l)·v)−1|² dσ_A(v)
                  =∫ |e(l·v)−e(l·L^k v)|² dσ_A(v).         (5)

Indeed expand the squared norm as 2−2 Re<X_N,R_{B^{-k}l}^{A*}R_l^A X_N>; fixed operator products have their fixed character symbol by the same norm truncation and fixed-product Weyl rule used in TRACE1293. The sign B^{-k}=(L^T)^k is the true covariance. Taking k=1 and both primitive integer labels e_1,e_2 gives

    I_{1,e_1}+I_{1,e_2}>0,                                  (6)

as simultaneous vanishing of the two squared character discrepancies would force Lv=v modulo Z² almost surely, contradicting atomlessness.

Summing (4) over the two anchors and using (5),(6), for **every** integer sequence J_N→∞, with no restriction relative to log N or N, the actual cost satisfies

    liminf_N C_{A,J_N}(X_N) ≥ (I_{1,e_1}+I_{1,e_2})/4>0.      (7)

This applies separately for every opposite-sign A; there are only four choices, so their positive constants can be minimized if desired. All errors in (3) vanish as J_N→∞, while the sole common-clock error is 2 r_N→0 at k=1. Thus (7) is not an interchange of J_N-growing symbol calculus and the fixed-N spectral dynamics. The classical fixed-date limit suffices to anchor the fully quantum growing-window conclusion.

The same bound holds for the actual four-distinct nonzero near-common-charge projections Y_N of the realization theorem, and separately for its true hard-broad complementary projections Z_N. Either sequence is norm-close to X_N and has the same qualitative common residual and fixed-date limit; alternatively each cost term differs by at most 8||Y_N−X_N|| (or resp. Z_N) because the corresponding pair difference has norm at most two and both vectors unit, so the two-anchor weighted cost is uniformly continuous in vector norm independent of J. Hence this is an actual near-charge/coherent broad obstruction, not just classical atomless joining theory.

## 3. Boundary and verification

TRACE1810 proved a necessary lower bound c/(log N)^2 for the pair-window cost under common-clock and primitive defects o(1/log N), and its classical calculation without actual attainable modes. Our (3) is a separate exact inequality holding on every vector; the quantum realization gives positive liminf (7) at all diverging horizons for certain actual vectors with qualitative o(1) defects on all fixed winding labels, full diffuse spectral-angle law, and product-area same-sign marginals. It rules out a vanishing-cost upper based only on those qualitative conditions. It does not supply or refute such an upper under stronger quantitative residual assumptions, control the full growing-winding RMS frame, give a uniform broad spectral gap or its failure, or determine the native fixed-time eigenphase law. The proof uses the true time-shifted pair operators even when j is arbitrarily large; fixed-symbol calculus is used at k=1 only. No claim to sharpen the quantitative rate of construction of X_N,Y_N,Z_N.

Finite checks should verify taper normalization/variation on representative exact/rigorously bounded finite cases, shifted triangle inequality on small exact commuting tensor-clock examples, and scalar telescoping/weight-shift arithmetic. These checks cover algebraic inequalities, not actual limit or new quantitative gap.
