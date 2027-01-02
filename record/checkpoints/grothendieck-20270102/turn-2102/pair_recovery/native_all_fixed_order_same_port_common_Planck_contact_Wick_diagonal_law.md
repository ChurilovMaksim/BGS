# All-fixed-order actual same-port common Planck contact: sharp Wick diagonal law

This extends d1fb7410 two-copy terminal contact to arbitrary FIXED number q>=2 of actual signed clocks and the same normalized physical Gaussian port. The native separated endpoint synthesis and one-leaf Bessel in d1fb §§1–2 are the sole local dynamical inputs; no long Egorov is needed. It gives the explicit leading positive common-contact optical diagonal at scale N^(1-q) and suppresses every other centered Gaussian permutation at that scale. It is not a statement for growing q, arbitrary signed root arrays or the independent scalar projection.

## 1. Exact objects and leading coefficient

Use the maintained actual fixed local terminal synthesis A_N on counting HS coordinates with A0 leading separated rank-one rows B_x, ||A_N-A0||op=O(N^-1). The principal row norm density for R=I is the continuous nu(x) from d1fb, and its discrete version nu_N converges uniformly. Take q fixed arbitrary signed clocks m_1,...,m_q, one complex Gaussian x of covariance R/N with Tr R=N, 0<=R<=C I, and the same normalized port v=x/||x||. For each output row x_j set

    D_(j,x_j)=R^1/2 B_(x_j)* U^(m_j) R^1/2.

These are rank-one with uniformly bounded row norm, bounded HS row synthesis and the separated one-dimensional leaf families transformed by bounded operators independent of the sampled output point. Let chi_N(x_1,...,x_q) in [0,1] be any deterministic weight supported where every x_j lies within C N^-1/2 of x_1 (common contact). Then uniformly in all specified clocks and covariances above,

    E sum_(x_1,...,x_q) chi_N prod_(j<=q)
                     |(A_N U^(m_j) vv*)(x_j)|²
       = N^(-2q) sum_(x_1,...,x_q) chi_N prod_(j<=q) ||D_(j,x_j)||HS²
                       + o(N^(1-q)).                           (1)

The error is uniform for fixed q and fixed bounded contact geometry. For R=I the row variance weights are exactly ||B_x||HS²=nu_N(x), independently of m_j. If chi_N=chi(sqrt(N)(x_2-x_1),...,sqrt(N)(x_q-x_1)) for a continuous compact nonnegative physical kernel 0<=chi<=1, then

    N^(q-1) E actual common contact product mass
       -> (int_R^(2(q-1)) chi) (int_T² nu(x)^q dx).              (2)

The fixed chart/endpoint cutoffs have the actual physical area and counting normalization of d1fb; nontrivial cutoffs and chi give a nonzero positive coefficient.

## 2. Centered Gaussian permutations: unique leading self-pairing

Write centered output quadratic z_(j,x)=N^-1(g*D_(j,x) g-Tr D_(j,x)). The exact centered 2q-fold Gaussian moment is the sum over all derangements of the 2q occurrences, with product of traces around each permutation cycle and common coefficient N^-2q. This follows by the same Gaussian Wick inclusion-exclusion as in d1fb: removing every occurrence's first moment kills exactly permutations having singleton cycles. Apply it to the q factors z_j and their conjugates.

A permutation in which every cycle stays within one output label j is necessarily the unique self-pair permutation, pairing its two occurrences (no singleton). Its product is exactly prod_j Tr(D_j D_j*)=prod_j ||D_j||HS², the first sum in (1). All other derangements have at least one transition between two distinct output labels. Choose one such participating label j not equal to the reference label 1 (there is always one, because at least two labels participate). In cyclic permutation wiring, the number of transitions out of that label to different labels equals the number arriving from different labels; as at least one occurs, there are at least two cross transitions incident to j.

Factor each rank-one cycle trace into inner products of the consecutive one-particle factors, as in d1fb. All factors have bounded moduli, so the entire permutation product is bounded by C_q times the absolute values of any two of these j-cross inner products. Hold x_1 and all other labels fixed. Each cross factor is an overlap between a fixed other-label vector and one of the two leaf families at x_j (possibly transformed by the fixed bounded R and long U^(m_j)). By the native one-leaf Bessel estimate (2) of d1fb on the physical Planck disk about x_1, the sum of squares of each such cross factor over the allowed x_j is O(sqrt N). Cauchy therefore gives O(sqrt N) instead of O(N) for the corresponding sum of products.

There are O(N²) possibilities for x_1, O(N) for each of the other q-2 neighbors, and the improved O(sqrt N) budget for the chosen j. Consequently every non-self-pair permutation costs at most

    C_q N^(-2q) N² N^(q-2) sqrt(N) = O_q(N^(1/2-q)),

strictly smaller than the leading N^(1-q). There are finitely many permutations for fixed q, so this proves the centered Gaussian claim uniformly all signed clocks. It includes cycles connecting arbitrary subsets of the output labels, not just one connected cycle. No independent Gaussian ports at different rows are assumed.

## 3. Means and actual finite terminal rows (no accumulated q-order error)

For any row matrix D with HS norm <=C, its centered quadratic z=N^-1(g*D g-Tr D) has fixed p-th absolute moment <=C_p N^-p, uniformly in N. To see directly, split into Hermitian real/imaginary parts, diagonalize, and use the exact Gaussian centered log mgf bound with Hilbert--Schmidt norm bounded and fixed exponential parameter near zero, or expand the finite even Wick moments and use trace Cauchy on each non-singleton cycle; no spectral count moments are involved. Hölder therefore bounds every fixed product of such nonnegative centered squared fields by the matching product of these scales, even though all are taken from the same g.

The leading output mean vector mu_j=A0(U^m_j R/N) has complete squared norm <=C/N. In the product expansion select a term containing at least one mean slot, say j. To bound its squared contact norm, fix x_j and note that every other contact label is within 2C N^-1/2 of x_j. For each centered slot, the sum of its Hölder-scaled moment bound over that disk gives O(1/N) (O(N) rows times O(N^-2)). For each additional mean slot the sum of its deterministic squared weights over that disk is bounded by the full O(1/N). More formally apply Hölder jointly to the centered squared factors first (uniform constants, no factorial count dependence), then perform the remaining nonnegative separable sums using these two budgets. Finally sum the chosen mean slot's squared weights, O(1/N). The resulting expected squared norm of any product with a mean slot is O(N^-q), whereas the centered product leading norm square is O(N^(1-q)). By Cauchy, all cross terms are o(N^(1-q)). Thus the leading coefficient is unchanged by the row means, for every fixed q.

For q>=3 it would be incorrect to insert the global tensor operator-norm error O(N^-1) and use only a total mass estimate: that does not pay the much smaller contact scale N^(1-q). Instead use the actual per-row control. Let E_N=A_N-A0, ||E_N||op<=C/N, so every row HS norm is <=C/N and its complete mean vector at U^m R/N has squared norm <=C/N³. The corresponding centered row fields have fixed p-th moments <=C_p N^(-2p) by the same quadratic estimate. Their squared moment sum over a contact disk is O(N^-3), two extra inverse powers, and their full mean vector has the same O(N^-3) bound. Expand the q-fold product of actual outputs as leading plus row error slots. For a product with at least one error slot:
- if that slot is centered, fixing the other labels costs the two extra inverse powers in its squared field moment; the trivial all-centered total scale becomes O(N^(-1-q));
- if it is a mean error slot, its full squared sum O(N^-3) in the preceding mean argument costs O(N^(-q-2)).
Any mixture with further mean/error slots is bounded by the same or smaller scale. If the chosen centered error is not the reference label, the contact sum still has O(N) choices for that label; if it is the reference, use the O(N²) count and the same pointwise two-power gain. All estimates retain actual deterministic weights chi_N<=1. Thus every product with a row error slot has expected squared contact norm o(N^(1-q)), and Cauchy with the leading term controls the cross products. This gives the actual finite A_N replacement in (1) without an erroneous q-order use of a global tensor error.

Finally normalize the common port once. Writing S=||x||², every scattering row is divided by S, so the q-product squared mass is divided by S^(2q). The actual Gaussian covariance norm O(1/N) gives Prob(|S-1|>N^-1/4)<=C exp(-c sqrt N). On the good event the relative factor is 1+O_q(N^-1/4); on its complement, normalized total q-product mass is bounded by the uniform frame op norm, while unnormalized total mass is <=C_q S^(2q) with bounded twice-higher moments. Cauchy with the exponential probability makes the bad contribution smaller than any polynomial, including the scale N^(1-q). For R=I exact radial independence alternatively gives the relative factor 1/E S^(2q)=1+O_q(N^-1). This proves (1).

## 4. Physical-grid limit and what it does not imply

For isotropic R, ||D_(j,x)||²=nu_N(x) independent of all clocks. On the common Planck contact support every other x_j approaches x_1 uniformly, so by uniform continuity and the uniform sampled row density convergence each product of nu_N may be replaced by nu(x_1)^q+o(1). Uniform boundedness of the contact count O(N^(q+1)) makes this error o(N^(1-q)). Write x_j=x_1+k_j/N. Each relative sum N^-1 sum_(k_j) on its scaled argument k_j/sqrt N is the two-dimensional Riemann sum; the reference x_1 sum uses N^-2. This gives (2) with the actual physical contact area integral. All chart cutoffs are fixed and supported inside the valid chart so the torus lift is harmless.

This theorem is a true all-FIXED-order positive optical diagonal calculation for the actual nonlinear terminal frame; every extra connected Gaussian permutation is negligible at the local common Planck scale because of the one-leaf geometric gain. It generalizes the two-copy local diffraction coefficient, but does not assert that the original bounded generator or signed W6 scalar is exhausted by these complete common-contact diagrams. The phase-count optical Ward still retains unequal scattering counts, and independently projected source-target scalar marks do not become this positive common-contact mass without a real signed identity. Thus removing the remaining nonlocal optical drift/production discrepancy is a distinct, still open native step.
