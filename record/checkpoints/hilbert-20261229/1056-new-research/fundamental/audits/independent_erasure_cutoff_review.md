# Independent audit of the high-chaos interval erasure transition

**PASS** exact `dcf8682edafd227d10ba7480c8bb179f50d5cc146b644b6f017c32e43c2382c0`. The spectral probability is that of the constant kernel on E^j, NOT the unweighted relative uniform shape law, nor an eigenvalue-counting measure. The earlier finite-chaos interval maximal-type source is unchanged. No physical simultaneous N,j limit follows.

1. Absolute coordinates are j independent uniforms in [0,s] exactly because the originating kernel is constant, while anchoring the first relative point on the circle produces the size bias w(y)/s^j. The wrapping circular gap has length c+H₀+H_j and contributes exactly H₀+H_j. Interior gaps contribute their positive excess over c. Endpoint deletion would incorrectly give a zero or an atom at zero in the upper-erasure regime. The simplex aggregate of two boundary coordinates is Beta(2,j−1). A union bound over the j−1 interior overshoots gives the advertised TV statement, also when the upper bound exceeds one.

2. Independently deriving all finite moments from the **absolute** system gives, for integer k≥0 and t=c/s,
   
   E[(W/s)^k] = [k!j!/(j+k)!] Σ_{h=0}^{min(k,j−1)} binom(j−1,h) binom(k+1,h+1) (1−ht)_+^(j+k).

   Indeed choose the h truly used internal variables, retain two unrestricted endpoint exponents, translate the h internal spacings, and integrate. The stars-and-bars count after reserving one unit at each of the h is binom(k+1,h+1). This distinct positive formula agrees exactly with the size-biased relative moment in source (3), including all endpoint atoms and the k=0 normalization. For t≥1 it yields exactly the Beta moments.

3. Independently, for critical a=jc/s=log j+u+o(1), exact uniform-simplex upper orthant probabilities for two endpoint tests and the joint factorial density tails of r marked distinct interior tests are proportional to
   (j−1)_r [1−(x+y+ra+Σz_i)/j]_+^j → exp(−x−y) exp(−ru−Σz_i).
   Hence boundary spacings on j scale tend to independent exponentials independently of the Poisson excess process with intensity e^(−u)e^(−z) dz. Tail excess beyond any fixed z=C has uniformly vanishing expected contribution as C→∞. This gives the same Gamma-plus-compound-Poisson transition. The author's direct iid exponential representation is correct: the random threshold perturbation is o_P(1), and only a tight number of interior exponentials above a−1 can contribute in the critical regime. It cannot be bounded by blindly multiplying the error by j.

4. In the lower-erasure regime d_j=je^(−a)→∞, the two deterministic threshold comparisons in source (4) have variance at most 2d_j(1+o(1)), and their means divided by d_j tend to one, including when a approaches zero. Alternatively distinct normalized simplex excesses have covariance ≤0, since the two-point product mean is (1−2t)_+^(j+2)/[(j+1)(j+2)] against the square of the one-point mean. This gives the same concentration directly. In the upper-erasure regime the no-interior-excess bound is (j−1)e^(−a)→0 even if a is much larger than log j; no replacement of the random threshold is needed there. The critical Laplace transform correctly multiplies (1+t)^−2 by exp(−e^(−u)t/(1+t)). These are probability-law statements, not collapses of the support of the operator spectrum.

Independent controls: 21,294 exact rational absolute-vs-relative simplex moments, 1,850 exact negative covariance controls and 54,000 direct sorted-uniform collections; also fresh pinned author Lean replay, no sorryAx. Numerical tests are diagnostics and not proofs of any limiting law.
