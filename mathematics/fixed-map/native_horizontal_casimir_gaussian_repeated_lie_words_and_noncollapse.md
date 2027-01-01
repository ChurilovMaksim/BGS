# Repeated Gaussian Lie words and a genuinely noncollapsing first native bracket layer

**Addendum.** The clipped diffuse Gaussian law in `native_horizontal_casimir_clipped_gaussian_lie_word_closure.md` (aa64f4a9b9248e510595ab0dd4410f5a7cdce393a9e9ad6eb57c3213b4701127) allows all repeated leaves, correlated Gaussian choices and actual rotated leaves, with the same growing leaf count. The genuine native subpower Lie dispersion then gives nonzero subpower lower energy of its same-Gaussian rotated brackets (and every fixed iterated derived depth). This is not a covariance-rank lower bound beyond N.

## 1. Uniform matrix and Ward moments instead of independent-leaf factorization

At a good base of the preceding result write B for its clipped traceless Hermitian Gaussian with matrix variance EB²<=10 I. For every integer r>=1 Gaussian integration by parts proved there gives

    E||B||op^(2r) <= [C(log N+r)]^r.                                      (1)

Indeed take p=max(r,ceil(log N)) in that proof and Lyapunov's inequality. For any deterministic Hermitian-linear map F from this real Gaussian matrix space to a complex finite Hilbert space, F(B) is a real Gaussian vector in the realification of the output space. Its squared norm is a weighted sum of independent squares of real standard Gaussians; hence E||F(B)||^4 <=3(E||F(B)||²)^2. In particular with F(C)=J(C)Psi_x this holds with mean squared error <=N^(-1/16).

Let (C_1,...,C_L) be any jointly distributed matrices each having this marginal Gaussian law, not necessarily jointly Gaussian; e.g. many identical copies of the *same* B. For each j, probability Cauchy and then Holder give

    E[||J(C_j)Psi||² prod_(i!=j)||C_i||op²]
      <= (E||J(C_j)Psi||^4)^(1/2) (E prod_(i!=j)||C_i||op^4)^(1/2)
      <= sqrt(3) N^(-1/16) [C(log N+2L)]^(L−1).                       (2)

The empty product case L=1 is immediate. No independence is needed. Apply the same deterministic arbitrary bracket-tree bound from §5 of the previous result. For 1<=L<= (1/64)log N/log log N, we still obtain E||J(W)Psi||²<=N^(-1/32) and E|| (I−K_(N^(-1/64)))W||²_(2,N)<=N^(-1/64).

## 2. Actual physical rotated leaves and correlated test words

Use any fixed bounded-effective-depth label law on genuine words from the library of f6c4f4db, and in particular the actual cut-independent Lie-dispersion law of `full_lie_dispersion.md` (76a0c93f…; no uncontrolled opposite-shore interpretation). For its collective representation R_g write delta_g(x)=||(R_g(x)−I)Psi_x||. Exact rotation covariance gives

    ||J(g C g*)Psi_x|| <= ||J(C)Psi_x||+4 delta_g ||C||op.                (3)

By the genuine horizontal hypothesis, integral E_g delta_g² dx<=N^(-1+o(1)), since the word depth is bounded (logarithmic depth would cause only a subpower). Intersect the earlier good base sets with E_g delta_g²<=N^(-.99); this again removes o(1) mass by Markov. The same applies to a fixed finite collection of these laws. More generally, if there are up to a polynomial in log N distinct prescribed leaf laws with this uniform integrated bound, take the simultaneous good-base sets by the same estimate and union bound.

Now the L leaves can be g_i C_i g_i*, with a joint label law independent of the C's and all marginal choices from those fixed laws, not necessarily independent of each other. Identity labels are allowed. Conditional on the full label tuple, each rotated leaf is a linear transform of a Gaussian (possibly repeated from other leaves), of the same operator-norm moments. Its squared Ward mean is bounded by C[N^(-1/16)+delta_(g_i)^2 log N] by (3) and (1); its fourth moment is again at most three times the squared second moment. Apply (2), conditional on the labels, then average the resulting linear bound in delta_(g_i)^2. The per-leaf extra N^(-.99) log N is negligible. Thus the same growing leaf bound and narrow tangent conclusion hold uniformly for these words with actual rotated leaves.

## 3. Native noncollapse and fixed iterated derived words

By the actual uniform native Lie dispersion (76a0c93f), for all good bases and all deterministic traceless Hermitian C,

    E_g ||i[C,g C g*]||²_(2,N) >= kappa_N ||C||_(2,N)^4,

where kappa_N=N^(-o(1)) in the lower-bound sense for the true fixed label law. For B with E||B||²_(2,N)=1−o(1), conditioning first on B, Jensen gives

    E ||i[B,g B g*]||²_(2,N) >= kappa_N (E||B||²_(2,N))² = N^(-o(1))

in that lower-bound sense. By §2 this very same correlated two-leaf word has squared Ward defect <=N^(-1/32), and all but N^(-1/64) of its absolute trace energy lies in the true K_(N^(-1/64)). Its expected normalized energy is bounded above by a power of log N by (1), rather than being supplied by an operator-unbounded basis.

For fixed integer m let D_0=B, D_(k+1)=i[D_k,g_(k+1) D_k g_(k+1)*], taking the actual g_k independently of B and earlier labels. The true dispersion and Jensen inductively give

    E||D_m||²_(2,N) >= kappa_N^(2^m−1) (E||B||²_(2,N))^(2^m) = N^(-o(1))

for each fixed m. Expansion by conjugation covariance is a bracket tree of 2^m leaves, each a conjugate of the same B by a product of at most m such labels, with the label tuple independent of B. For each fixed m, all those product laws have genuine squared horizontal error N^(-1+o(1)) by unitary telescoping, so §2 applies. It follows that the normalized covariance of any fixed layer D_m has relative leakage o(1) into the same actual narrow tangent, since its total energy is at least N^(-o(1)). The number L of leaves may grow in §2 for the *absolute* Ward bound, but the lower energy exponent for this iterated dispersion may deteriorate with m: no uniform subpower lower bound when m grows follows here. The substantive difference from `growing_derived_curvature.md` is that here the initial law is a covariance of the actual selected tangent space with effective rank at least d and matrix variance O(1), rather than a single rectangle field. We have not proved that the bracket law retains that diffuse covariance norm, nor an obstruction to an almost-normalizer.
