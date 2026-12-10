# A connected short–long contraction reads the original central trace at its Heisenberg normalization

**BGS-TRACE-439 (scoped).**

Take the literal fixed U, its native position basis, T=⌊c log N⌋ and all-start time budget of [the one-state pair theorem](physical_single_state_pair_readout.md). Let b_r=⟨w,U^r w⟩ for a coordinate-flat independently phased state as in [the native law](physical_single_state_spectral_measure.md); p_r=Tr(U^r)/N, d_r=diag(U^r), C_r=U^r−d_r. All statements concern the unchanged operator. No parameter comparison is needed.

For a nonzero signed short h and any clock m let
~~~
 K_(m,h) = N Cov_bilinear,ξ(b_h,b_(m−h))
          = N E_ξ[(b_h−p_h)b_(m−h)]
          = tr_N(C_h C_(m−h)).                                       (1)
~~~
The covariance uses **no conjugate**: the ordered true times add. This is an expectation over preparations (equivalently the explicit matrix sum), not an observable measured by a lone random seed without further averaging. Its expression on the second line does not require the unknown p_(m−h). The protection of the unweighted trace and its actual residual are exact:
~~~
 p_m − K_(m,h) = tr_N(d_h d_(m−h)).                                  (2)
~~~
Indeed in the expansion using independent phases, off-diagonal edges pair only with their reversed edge and the two factors 1/N give (1). Multiplying U^h U^(m−h), the two mixed diagonal/off-diagonal traces vanish separately. This isolates an explicit true endpoint path class and includes all native complex phases with their signs.

At every fixed h, for any integer M and H≥T consecutive clocks,
~~~
 (N/H) Σ_(m=M)^(M+H−1) |p_m − K_(m,h)|² ≤ C 200^(2|h|)/T.          (3)
~~~
Either apply Cauchy in (2), |tr_N d_h d_n|²≤(200^(2|h|)/N) J_n, then the native all-start budget, or the matrix estimate below. The base estimate |(U^h)_xy|≤200^|h|/√N holds with uniform large-N threshold for all positive h and for negative h by adjunction. Thus (3) also holds when h varies with 200^(2|h|)=o(T). In particular when H is comparable to N the Euclidean discrepancy of {K_(m,h)} from the original **normalized** complex central trace vector {p_m} tends to zero, uniformly in first clock. Equivalently, N^(-2)Σ |Tr(U^m)−N K_(m,h)|²=o(1). For nonnegative bounded band coefficients the difference of the two square roots of energies is o(1) by the Hilbert triangle inequality; the absolute difference of energies is o(1) if either energy stays bounded. Hence proving the occupied/complex off-diagonal covariance at the right Heisenberg energy would address the native BGS pair criterion. This does **not** show its size is the CUE size.

## Physical time frame, arbitrary deterministic deletion, and precise scale

Use normalized Hilbert–Schmidt inner product tr_N(B*D). The Gram of U^j, 0≤j<T is (p_(k−j)); its off-diagonals have modulus ≤N^(−η) by the short-time **diagonal-entry bound** in the original coordinates. Its operator norm is at most 1+(T−1)N^(−η). For **any one** matrix B_N fixed across a block, finite Bessel against U^(−M)B* (or a cyclic equivalent) gives, after covering any H≥T by full length-T windows,
~~~
 (N/H) Σ_(m=M)^(M+H−1) |tr_N(B U^(m−h))|²
          ≤ [2(1+T N^(−η))/T] ||B||_F²,                            (4)
~~~
where ||B||_F²=Tr(B*B) is UNNORMALIZED. The cyclic target can be taken as B* U^(−(M−h)), which gives the exact desired coefficients on the first window. Block-start multiplication is unitary and changes no norm. One full covering uses ≤⌈H/T⌉ windows and nonnegativity. Distinguish the gain T in (4) from any unproved N-scale pointwise orthogonality of native powers.

Thus in a closing length-h leg U^h one may replace that matrix by any deterministic C with ||U^h−C||_F²=o(T), obtaining the same scale of approximation throughout each Heisenberg band. In particular delete any prescribed set S_N of ordered endpoint edges from this one leg, or multiply each deleted entry by a difference of modulus ≤1. Its squared Frobenius cost is ≤200^(2|h|)|S_N|/N, so the sufficient condition is
~~~
 200^(2|h|)|S_N|=o(N T).                                             (5)
~~~
The actual diagonal is the special case |S_N|=N, with the full remaining off-diagonal sum exactly K_(m,h). No randomness in the deletions and no stationary-phase cancellation within the long leg enter. Sets can depend on N and on the matrix but cannot change with the clock under (4). This is a sufficient edge count, not an optimal sparsity theorem for genuine entry deletion. For general *dense* closure perturbations the Frobenius threshold in (4) cannot be enlarged from o(√T) to O(√T) uniformly over all permitted blocks H≥T: at H=T take B=√(T/N)U^(−(M−h)), so ||B||_F²=T and just its first clock contributes one to the left side. This example does not prove sharpness for H comparable to N or for a coordinate-edge mask.

## Optional economical coordinate-only measurement

There is a different unbiased time-series estimator requiring no long off-diagonal matrix elements. Before measuring, draw k distinct positions uniformly without replacement, reuse that one subset S for all times, and put p̂_m=k^(-1)Σ_{x∈S}(U^m)_xx. The exact finite-population sampling formula, valid for complex observations, is
~~~
 E_S |p̂_m−p_m|² = [(N−k)/(k(N−1))] [ J_m−|p_m|² ] .
~~~
The all-start diagonal budget gives E_S[(N/H)Σ|p̂_m−p_m|²]≤ C N/(kT) on every prescribed interval H≥T. Hence k≫N/log N coordinates suffice for o(1) RMS at the actual √N-amplitude normalization, using one randomly chosen subset, in probability (and deterministic choices exist for each prescribed interval). This is sublinear in N if, for example, k is of order N/√log N. It is not a simultaneous post-draw supremum at all infinite starts, does not claim optimal sample complexity and still requires the long **native** returns on the selected sites. Neither this nor the closure argument asserts the unobserved scalar value.
