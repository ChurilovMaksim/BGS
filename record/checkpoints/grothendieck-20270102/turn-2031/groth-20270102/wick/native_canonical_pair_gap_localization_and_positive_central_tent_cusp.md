# Actual canonical pair spectral localization with explicit positive tent-cusp correction

This companion uses the literal canonical w(t)=16(1−4|t−3/2|)_+², not a smoothed replacement. Define the quantum real square sum V=N^-2 Σ_(M∈Z) w(M/N)|p_M|² (w supports only positive proportional clocks). The native corrected-to-literal V relation is separate; all formulas below hold on the exact frozen U. The actual arc discrepancy O(1/log N) implies Σ_(|j|≤bN)|p_j|²≤C_b N³/log N for any fixed b, including p0 (374f7e). No pair limit is assumed.

## 1. Exact gap filter and discrete cusp decomposition

For the positive normalized heat-kernel gap window χδ of 62d64659, write its exact even nonnegative Fourier probabilities a_k∝exp(−δ² k²), k∈Z. Define

    V[χδ]=N^-2 Σ_M w(M/N) Σ_(i,j) χδ(θ_i−θ_j) e^(iM(θ_i−θ_j)).

Finite Fourier expansion gives exactly V[χδ]=N^-2 Σ_j |p_j|² E_k w((j−k)/N), preserving multiplicities. In particular V−V[χδ] is real, whether or not the physical Fourier kernel in Δ has a sign.

Let c=3/2 and J=w'(c+)−w'(c−)=−256. Set R(t)=w(t)−(J/2)|t−c|=w(t)+128|t−c|. Then R is continuously differentiable everywhere with bounded weak second derivative R''=512·1_(5/4,7/4), exactly. Indeed at the support boundaries w and w' vanish, and the central cusp cancels. In particular R is convex and its derivative is Lipschitz. For each integer shift k, symmetric averaging yields

    w(t)−[w(t−k/N)+w(t+k/N)]/2
      = (128/N)(|k|−N|t−c|)_+ − B_(N,k)(t),                     (1)
    B_(N,k)(t)=[R(t−k/N)+R(t+k/N)]/2−R(t).

This uses the exact symmetric second difference of |t−c|. The function B≥0, vanishes off [5/4−|k|/N,7/4+|k|/N], and satisfies B≤256 k²/N² by integrating R'' against the triangular kernel. Equivalently

    B_(N,k)(t)=256 ∫_(-|k|/N)^(|k|/N) (|k|/N−|s|) 1_(5/4,7/4)(t+s) ds.

Thus the exact all-N identity is

    V−V[χδ] = C_(N,δ) − E_(N,δ),                                (2)
    C_(N,δ)=(128/N³) Σ_j |p_j|² E_k (|k|−|j−3N/2|)_+ ≥0,
    E_(N,δ)=N^-2 Σ_j |p_j|² E_k B_(N,k)(j/N) ≥0.

For odd N the center 3N/2 is a half-integer and is not rounded. This is the literal canonical central slope discontinuity: no continuum replacement of the cusp clock sequence and no assumption on |p_j|² at that clock.

## 2. True actual bulk bound and resolution

For |k|≤N/4, B support lies in [1,2], so the actual Fejér trace-energy bound gives

    N^-2 Σ_j |p_j|² B_(N,k)(j/N) ≤ C k²/(N log N).

For |k|>N/4, B support contains at most CN+C|k| integer clocks and |p_j|²≤N². Its total contribution under the Gaussian law is negligible if δ^-2=o(N log N) (indeed δ² N²≫N/log N). Since E k²≤Cδ^-2,

    0≤E_(N,δ)≤C δ^-2/(N log N)+O(N^-B)=o(1)                   (3)

in that regime, any fixed B. The cusp satisfies the elementary upper bound

    0≤C_(N,δ)≤ (128/N) E_k (|k|+1)^2≤C/(Nδ²),                 (4)

because Σ_j (|k|−|j−3N/2|)_+≤(|k|+1)^2 and |p_j|≤N. Consequently

    V−V[χδ]=o(1) whenever δ→0 and Nδ²→∞.                       (5)

This actual canonical real pair localization reaches any power δ=N^-γ with γ<1/2, sharply beyond the short-trace logarithmic smoothing. For δ∼N^-1/2, and even slightly finer whenever δ^-2=o(N log N), the exact positive cusp correction (2) remains, while the bulk error is o(1). In particular V≥V[χδ]−o(1) in this finer regime, with precise difference C_(N,δ)+o(1). The unresolved nonnegative cusp depends only on the explicit near-central clock energy. A uniform local bound making Σ_j |p_j|² E_k(|k|−|j−3N/2|)_+=o(N³) would eliminate it. Neither the actual macro discrepancy nor short trace bounds give this assertion at δ∼N^-1/2. Formula (2) isolates the obstruction in the exact canonical weight, rather than hiding it in a smoothed approximation.

This is the real square pair sum, not a proof of the imaginary cubic or of the canonical pair value. The latter requires the actual spectral pair contribution inside the gap window, including its distinct-geometric signed compensation. The exact signed cubic gap results for smooth/adaptive split weights are separate. J2 remains open.
