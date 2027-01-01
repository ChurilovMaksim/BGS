# The sublinear negative exterior mass criterion for microscopic universality of a gap-interpolation determinantal law

**General theorem candidate, and concrete native interface conditional on the cyclic Jacobi gap-DPP identity.** This is a scale-specific conversion of an exact nonorthogonal projection into full Sine₂ and ordinary count UI. It is not a claim that the necessary positive approximation is true of the literal BGS gap interpolation. The general cyclic rank-one retrospective theorem 1aaa0da7 then transfers output Sine₂ and pair UI to the original (no initial density). The companion micro agent derives the actual central Jacobi gap law separately; the projection result below only assumes its explicit conditional DPP.

For odd N=2h+1 let S={−h,…,h}, H=L²(T,dθ) (turn coordinate), e_k(θ)=exp(2πikθ). P is the orthogonal spectral projection onto span{e_k:k∈S}. Given N ordered distinct old angles x_1,…,x_N on the circle, use cyclic gaps I_j=[x_j,x_(j+1)). Define K as the finite-rank projection onto P H that preserves every interval integral:

    ∫_(I_j) Kf = ∫_(I_j) f,      j=1,…,N.                       (1)

For distinct nodes this exists uniquely. Indeed the only trig polynomial g in P H with all interval integrals zero has mean zero, so its periodic primitive also lies in P H; that primitive is constant on all N distinct endpoints and hence constant, by uniqueness of trigonometric interpolation (multiply by z^h to get polynomial of degree ≤N−1). Thus g=0, the N×N interval moment map invertible. This real projection is bounded for each finite array, with no uniform bound asserted.

Assume conditional outgoing points have the biorthogonal determinantal law with kernel K, exactly one point in every cyclic old gap (as in the central Jacobi rank-one law; K is the transpose of the companion kernel convention, and all correlation determinants are invariant under transpose); its kth factorial correlation density is det[K(θ_a,θ_b)]_{a,b≤k}. The old array is deterministic, and the SAME uniform origin X rotates all outgoing points. Let U_X be the shift on H and, on ∧^k H, write

    Kbar_k = ∫_(X∈T) (∧^k U_X)(∧^k K)(∧^k U_X)^* dX,
    P_k = ∧^k P.

These are finite rank bounded operators on ∧^k H (even though their column Fourier indices range over all Z, the fixed output range has finite dimension). Set

    A_k = Kbar_k − P_k,    H_k = (Kbar_k+Kbar_k*)/2,
    e_k(N) = Tr (H_k)_−.                                      (2)

The negative part is positive by convention. No false positivity of a nonorthogonal DPP kernel is assumed from positivity of its factorial densities.

**Criterion.** If for every fixed k≥2, e_k(N)=o(N) (or the sufficient stronger ||A_k||_HS=o(√N); or ||A_k||_1=o(N)), then all local factorial correlation tests of the common-origin output in unfolded units converge to those of unit Sine₂, with uniform integrability of original finite-order output counts and hence weak Sine₂. The k=1 condition holds identically for any input. The normalization is N, independent of fixed k, despite ambient exterior dimension binom(N,k). In the case where the conditional DPP is a central Jacobi rank-one reflected spectrum, the earlier backward theorem and exact interlacing transfer original weak Sine₂ and pair UI; for the literal BGS this gives the canonical J₂ conclusion if these estimates actually hold. Repeated inputs require continuity or an additional exact collapsed-gap treatment; this criterion directly applies to distinct arrays (can approximate repeats by shifts o(1/N) only if the resulting kernel estimates are proved for those approximants).

## 1. Exact averaged exterior structure and off-band charge

K acts as identity on P H and has range therein: K=P+P K(I−P). Thus after taking exterior powers and averaging,

    Kbar_k = P_k + A_k,      A_k=P_k A_k (I−P_k).              (3)

In particular Kbar_k is still an idempotent (though an average of projections need not usually be one); fixed range and identity there force it. Translation averaging in centered Fourier basis leaves exactly coefficients from an exterior column subset B⊂Z of size k to row A⊂S of size k with

    Σ_(a∈A) a = Σ_(b∈B) b.

Inside band K has identity, and if only one member of B lies outside S, all other columns must be members of A for a nonzero minor. Balance then forces the missing row to equal the outside column, impossible. More generally with any outside columns, nonzero balanced terms require at least one outside frequency above h and at least one below −h: after removing all common columns, the remaining inside row count equals outside column count, and one-sided outside frequencies have strictly larger/smaller sum than those inside. In particular k=1 A_1=0 exactly. This is the actual single-origin balance, not independent translations of each slot.

An explicit algebraic formula for the interpolation coefficients is available. If k′∈S and ℓ≠0, set P_old(z)=∏_j (z−e(x_j)) and let R_ℓ(z) be the remainder of z^(ℓ+h) modulo P_old, degree<N (negative powers in quotient are well-defined since P_old(0)≠0). Then the centered trig interpolant of e_ℓ at the old nodes is z^-h R_ℓ(z). Its derivative divided by 2π iℓ has the prescribed gap integrals by endpoint matching; uniqueness (1) gives

    K_(k′,ℓ) = (k′/ℓ) [z^(k′+h)] R_ℓ(z),    ℓ≠0,
    K e_0=e_0.                                                (4)

Thus all nontrivial balanced exterior coefficients are exact signed minors of a differentiated characteristic-polynomial interpolation matrix, not a random independent old phase ansatz. Formula (4) includes ℓ inside S, where it is identity. It is another exact bridge to actual characteristic polynomial coefficients or physical Krylov records, not an estimate of those minors.

## 2. Positive-part defect controls both microscopic norms

Decompose ∧^k H into P_k range and complement. In the block decomposition (3), H_k = [[I,A/2],[A*/2,0]]. On every nonzero singular mode of A with singular value s, the two real eigenvalues of H_k are (1±sqrt(1+s²))/2. Remaining eigenvalues are 1 or 0. Consequently

    e_k(N)=Σ_(s>0) (sqrt(1+s²)−1)/2.                          (5)

For 0≤s≤1, this summand is ≥c s², and for s>1 it is ≥c s, with a universal fixed c>0. Split the operator A into small and large singular modes A_< and A_>. It follows

    ||A_<||_HS ≤ C sqrt(e_k(N)),   ||A_>||_1 ≤ C e_k(N).       (6)

It is also exact that ||A||_HS=o(√N) suffices for e=o(N) since sqrt(1+s²)−1≤s²/2; likewise ||A||_1=o(N).

## 3. Correct local trace pairing; the sqrt N and N scales

Fix bounded compactly supported nonnegative line test functions f_1,…,f_k; take their periodizations at microscopic scale on T. For all sufficiently large N there is no overlap between periodized copies. Let W_N(θ_1,…,θ_k) be the symmetrization of

    ∫_(X∈T) ∏_(j=1)^k Σ_(l∈Z) f_j(N(θ_j−X+l)) dX.

It is a symmetric, nonnegative multiplication operator on the tensor product preserving ∧^k H. Its supremum is O_f(1/N), since one test constrains X to a bounded union of length O(1/N). Its support lies in the O_f(1/N) tube about the simultaneous diagonal, of volume O_f(N^(-(k−1))). Thus

    ∫_(T^k) W_N² dθ ≤ C_f N^(-(k+1)).                         (7)

This uses a single uniform root, not k independent X_j. The exterior projection P_k has kernel (1/k!)det[P(θ_i,θ_j′)]; its diagonal ≤N^k/k! by Gram/Hadamard. Consequently

    ||W_N P_k||_HS² = Tr P_k W_N² P_k ≤ C_f/N,
    ||W_N||op ≤ C_f/N.                                       (8)

The kth factorial test expectation of the unweighted output equals k! Tr(Kbar_k W_N) (equivalently Tr((∧^k K)W_N), since W_N commutes with simultaneous translations). For finite N trace identity holds by finite-rank kernels and integration; test symmetrization does not change it. The CUE reference is k! Tr(P_k W_N).

Because A=P_k A(I-P_k), when trace pairing with W_N only the off-band part (I-P_k) W_N P_k appears. Equations (6),(8) give

    |k! Tr(A_k W_N)| ≤ C_f[ sqrt(e_k(N)/N) + e_k(N)/N ].        (9)

The same proof directly yields C_f ||A||_HS/√N or C_f ||A||_1/N, respectively. All constants here may depend on fixed k and test supports, not input array, gaps or N. This is the sublinear threshold independent of exterior dimension. No estimate on ||K||op or on local gaps has been used.

## 4. Weak law and UI from all the factorial tests

The finite CUE correlation densities in unfolded units converge to Sine₂ determinants, uniformly on compact sets, with Hadamard bound one. Equations (7)-(9) therefore give factorial moment convergence for any products of the above compact tests, even interval indicators (bounded, endpoints almost surely null for stationary simple limits). The output local laws are tight since the common-origin intensity equals one. For each fixed bounded interval, convergence of every factorial moment implies convergence of every ordinary count moment, including uniform integrability of each lower moment by the next. Sine₂ counts are moment determinate, for example their factorial moments bounded by |I|^k via Hadamard imply an exponential moment. A joint count-vector moment version follows by dominated total-count higher moments on the union of intervals and determinacy of the multivariate law from the exponential moment bound. Any weak subsequential output law therefore has the same joint counts on all rational bounded intervals as Sine₂: counts at endpoints are a.s. continuous under stationary finite-intensity limits, and moments pass by the UI just obtained. Thus all output laws converge Sine₂, with ordinary pair UI.

If the actual cyclic Jacobi central reflecting model is used, its conditional gap law can be evaluated at the genuine initial literal fixed model's angles; independent origin is already part of W_N. By the one-step range theorem (including π) its Sine output forces original Sine. Count interlacing also transfers local square UI from output to original; then the maintained pair/J₂ transfer applies in the literal canonical normalization. Establishing (2) sublinear negative mass for actual gap interpolation, or an equivalent signed estimate for its off-band balanced Fourier minors in (4), is the central new task. The result is a structural sufficient criterion, not a proof of its native premise. 

## Adverse diagnostic: global negative mass is likely too demanding even for reference arrays

Exploratory finite nonnative controls `diagnostic_exterior_negative_mass.py` / `.json` truncate exterior k=2 outside Fourier indices to |ℓ|≤3N. For N=5,9,13,21,31,41, the median (five independent CUE samples per N) of the truncated e_2/N is .014,.058,.039,.100,.114,.178; the exact rigid-clock model gives .015,.034,.053,.090,.136,.181. Independent higher-cutoff exploratory controls corroborate the increasing trend. This is not a rigorous asymptotic lower bound, but suggests that the global sufficient condition may be much stronger than actual universality even for Haar arrays. Do not treat it as the preferred native target without a theoretical calibration: the exact signed trace pairing (9) before any absolute-norm bound, and centered balanced minors (4), are the more promising central direction. No inference about the literal BGS from these nonnative finite controls.
