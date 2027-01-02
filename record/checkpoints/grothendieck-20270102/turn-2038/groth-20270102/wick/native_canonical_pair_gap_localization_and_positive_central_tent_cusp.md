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

in that regime, any fixed B. The cusp admits a stronger actual bound by a shifted Fejér argument. For any real center j0, width T≥1, choose a nearest integer j*, and H=ceil(4T+4). Then the interval |j−j0|≤T is dominated by the shifted Fejér weights (1−|j−j*|/H)_+. Exact expansion of the nonnegative trace squares gives

    Σ_(|j−j0|≤T) |p_j|² ≤ C Σ_(i,l) F_H(θ_i−θ_l),

because the extra factor exp(ij*(θ_i−θ_l)) has modulus one and F_H is nonnegative. By the actual arc discrepancy D_N=O(1/log N), arcs of length 1/H contain at most C N(H^-1+D_N)+C eigenphases. Summing shells using F_H≤CH(1+Hdist)^−2 gives the bound C[N²(1+H D_N)+NH]. Since H is arbitrary, this proves

    Σ_(|j−j0|≤T) |p_j|² ≤ C N²(1+T/log N)                         (4)

uniformly j0, T≥1 (the NH term is absorbed for large N). In particular weighted triangles in C_(N,δ) obey

    0≤C_(N,δ)≤C[E|k|/N+E k²/(N log N)]
             ≤C[δ^-1/N+δ^-2/(N log N)].                            (5)

Consequently V−V[χδ]=o(1) throughout the full regime δ→0 and δ^-2=o(N log N). This actual canonical real pair localization reaches any power δ=N^-γ with γ<1/2, includes δ~N^-1/2, and allows a further sub-sqrt-log improvement. At the finer scale δ~(N log N)^-1/2 the exact positive cusp (2) and the bulk bound (3) are only O(1); no cancellation between these corrections follows. The nonnegative cusp depends only on the explicit near-central clock energy. A uniform local bound making Σ_j |p_j|² E_k(|k|−|j−3N/2|)_+=o(N³) would eliminate it at even finer scales, but the bulk error there must also be assessed. Formula (2) isolates the obstruction in the exact canonical weight, rather than hiding it in a smoothed approximation.

This is the real square pair sum, not a proof of the imaginary cubic or of the canonical pair value. The latter requires the actual spectral pair contribution inside the gap window, including its distinct-geometric signed compensation. The exact signed cubic gap results for smooth/adaptive split weights are separate. J2 remains open.

## 3. Flat-top spectral gap filter: exact three-seam decomposition and finer cusp-only regime

Alternatively choose the compact smooth even gap profile χδ of 5a11247f (flat top near zero), and write fhat_k for the Fourier coefficients of 1−χδ. All polynomial moments of this coefficient sequence vanish. Use the exact truncated-power representation

    w(t)=256[(t−5/4)_+²−(t−7/4)_+²−(t−3/2)_+].

Define Q_(δ,r)(x)=Σ_k fhat_k (x−k)_+^r, r=1,2. Since all moments through r vanish, for x≥0 one can subtract the complete polynomial (x−k)^r; for x<0 only the positive truncated terms contribute. Thus

    |Q_(δ,r)(x)|≤Σ_(|k|≥|x|) |fhat_k| (|k|−|x|)^r.

For every real shift a, summing over x=j−a gives Σ_j |Q_(δ,r)(j−a)|≤C_r Σ_k |fhat_k|(1+|k|)^(r+1)≤C_r δ^(-r−1). This follows by the fixed smooth bump Fourier decay; no rounding of clock knots is involved. The entire exact difference now has ONLY three clock-seam terms:

    V−V[χδ]= (256/N⁴) Σ_j |p_j|² [Q_(δ,2)(j−5N/4)−Q_(δ,2)(j−7N/4)]
                −(256/N³) Σ_j |p_j|² Q_(δ,1)(j−3N/2).           (6)

More sharply, rapid Fourier decay gives |Q_(δ,r)(x)|≤C_(r,L)δ^-r(1+δ|x|)^−L for arbitrary fixed L. Summing dyadic clock shells around each knot and using the shifted Fejér energy (4) gives Σ_j |p_j|² |Q_(δ,r)(j−aN)|≤C_r N² δ^-r(1+δ^-1/log N). Therefore the quadratic support-edge seams are O(δ^-2/N²+δ^-3/(N²log N)), and the linear central cusp term is O(δ^-1/N+δ^-2/(Nlog N)). In particular for every fixed γ<2/3 and δ=N^-γ the central signed seam is the ONLY possibly nonnegligible gap-localization correction. The same holds for δ^-3=o(N²log N) with δ^-2=o(N²), including slight logarithmic refinements. All three are o(1) if δ^-2=o(N log N). The signed Q kernel is not required positive; the exact positive cusp description in (2) is specific to the Gaussian Fourier probabilities. The finer flat-top theorem isolates an explicit central-clock correction, rather than proving it small. Its clock kernel decays outside a window of width O(δ^-1) by the same smooth Fourier estimates, with any fixed higher-order polynomial tail after rescaling. No spectral count or canonical pair law is inferred from this algebraic seam decomposition.
