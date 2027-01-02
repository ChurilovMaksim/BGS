# Scoped uniform positive moving-ball no-hit probability and periodic transfer

Retain only the single-ball positive bound of 3480e014, independent of the full multi-cell Palm. Use the shrinking radius and conservative $\beta_N$ of f0f0c22a, and the near-log window $\ell=\lceil A_N\beta_N^{-1}\log N\rceil$; then $\beta_N^{-1}$ dominates every fixed power of $1/\delta$.

## 1. Uniform positive moving-ball no-hit probability
Use the actual mixing finite Markov coding of invariant area with fixed Hölder coding map and a fixed Gibbs potential, the same maintained inputs as fixed-radius logarithmic-arc source §4 and weighted_periodic_equidistribution.md. For each mesh center i choose any two-sided symbolic code whose image is that center. A centered cylinder of rank [-k,k] containing this code, for common k=ceil(C(1+log(1/δ))), has its entire image inside the smaller radius-r plateau (and hence inside the actual radius-2r inner cell), by the uniform Hölder diameter bound. This requires neither a unique code nor a ball centered away from partition boundaries. Let g_i be a smooth [0,1] physical bump equal one on that radius-r ball and supported inside the radius-2r inner cell. Its fixed Hölder derivative norms are O(δ^-C).

The mixing finite adjacency matrix has a fixed uniform connecting length between any two allowed symbols. The Gibbs prefix extension argument of the fixed-radius source shows that, after ANY admissible prefix, the next block of length T=2k+1+O(1) has conditional probability ≥exp(−C' T) of containing that specified cylinder wholly in the block. Indeed append the fixed-length connector and its fixed admissible word; the ratio of Gibbs cylinder probabilities is bounded below by a uniform constant times exp(−C'T), since the potential is bounded and the Gibbs distortion constant fixed. The uniform bound also holds when conditioning on any earlier coarser event by averaging prefix conditional probabilities. Necessarily the physical g_i at the center date is one on each successful block. Therefore the exact area average of the nonnegative test
    Q_{i,b}(z)=exp(−Σ_(t=0)^(b−1) g_i(F^t z))
is at most (1−p(1−e^-1))^floor(b/T), p≥δ^C, via conditioning on the successive disjoint symbolic blocks (their completed-block occurrence indicators are measurable in their own block). In particular
    ∫Q_{i,b} da ≤ C exp(−c δ^C b/(1+log(1/δ))).
The test dominates the indicator of zero visits to the radius-2r inner cell and has fixed Hölder norm ≤C exp(C b)δ^-C: use the fixed physical Lipschitz bound, g_i Hölder norm, and 1-Lipschitz exponential on the negative half-line. No classical independence is assumed.

## 2. Positive periodic transfer and retention
As in the maintained fixed-radius logarithmic-arc source §4, the actual positive |β_m|² root measure is pointwise bounded by C_B times the true stability-weighted positive periodic measure. Its norm-uniform exponential equidistribution estimate (T) in weighted_periodic_equidistribution.md consequently bounds the mass of zero inner visits in ANY given block I, b∈[ℓ,2ℓ], by
    C exp(−c δ^C ℓ/(1+log(1/δ))) + C exp(−c'm + Cℓ)δ^-C.
The cyclic invariance of the actual positive root measure makes the shifted-block estimate identical. Both bounds beat every polynomial N^-D: β_N^-1δ^C/(1+log(1/δ))→∞, so the first exponent dominates log N, and ℓ=(log N)^(1+o(1))=o(m).

The full multiple-cell cyclic-mask conclusions in original 3480e014 §§2–3 are preserved in raw provenance, not admitted here. The single-ball geometric diagonal retention is separately proved by the exact independent-root positive union bound in 7e21bfee §1.
