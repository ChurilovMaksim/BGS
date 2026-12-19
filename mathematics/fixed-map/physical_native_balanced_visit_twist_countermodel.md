# Same-θ coarse visit twisting: exact balance/rank barriers, not a native counterexample

Registered scope: **BGS-TRACE-947**.

Original target of TRACE-804 §3: for the literal fixed-coupling V_N (for example U_N or U_N^41), one true fixed-rank-fraction coarse sector projection P, and the prescribed Heisenberg clocks m, prove

    I_(N,m)=∫_0^(2π) |tr_N[(V_N e^(iθP))^m]|² dθ/(2π)=O(1/m).

This would force the corresponding literal unmarked scalar to vanish using the critical profile. This note does **not** solve that native estimate. It shows the precise failure of natural arguments based only on the fixed-lag hypotheses of TRACE-803/804, rank/Clark averaging, and even qualitative spectral regularity.

## 1. Balanced cycles with the genuine rank/characters

Take p=41, N=p^n, T=5p^(n−1), n≥2, and the actual commuting single-direction torsion generator W=D_(N/p)e in \(\mathbb C^N\), for a fixed primitive coordinate e. Its p character projections P_i all have rank N/p by exact Weyl trace orthogonality. Choose a basis in each true character space; the comparison unitary constructed here permutes chosen vectors and is deliberately **not** the physical V_N.

Partition positions into eight disjoint cycles of length T and one of length L=p^(n−1). Their total length is 8T+L=N and both lengths are multiples of p. Color every cycle with the p characters, exactly length/p times each, and identify its positions of color i bijectively with the basis vectors of P_i. Let V_N move each position forward by one, and choose P=P_i for any fixed i. Each full traversal of either cycle acquires phase e^(iθ·length/p) under the identical mark V_N e^(iθP). At each m=kT (in particular k=11,12,13,14), both lengths divide m, so the exact matrix identity is

    (V_N e^(iθP))^m=e^(iθ m/p) I,      I_(N,m)=1                            (A)

for every θ. Nothing is averaged per date; the same θ is used throughout. The rank, time scaling and coarse character values are exactly those of the native target. If using the blocked convention V=U^p and m=kT/p, begin with a permutation U with the displayed long/short cycle lengths, then color its pth-power cycles (lengths T/p or L/p, divisible by p for n≥3); the same argument applies to V and its blocked m. A fixed rank-two torsion resolution with p² characters also works by balancing both cycle lengths over p² for n≥3.

## 2. Deterministic colors matching the entire fixed-window coarse input

Existence of suitable colors is exact probabilistic-method bookkeeping, not a randomized model of the literal unitary. On a cycle of length ℓ, initially use a uniformly balanced permutation of the multiset with ℓ/p copies of every character. At s distinct fixed positions the probability of a prescribed color pattern, with color multiplicities m_i, is

    [(ℓ/p)_(m_1)⋯(ℓ/p)_(m_p)]/(ℓ)_s = p^−s+O_(p,s)(1/ℓ),

where parentheses denote falling factorial. For the empirical average of this pattern over cyclic translations of any fixed set of s distinct offsets, the variance is O_(p,s)(1/ℓ): two translated offset sets overlap for at most s² ℓ of the ℓ² ordered pairs, and disjoint sets have covariance O_(p,s)(1/ℓ) by the same falling-factorial computation at up to 2s positions. For n sufficiently large the fixed offsets remain distinct modulo each cycle length. Apply Chebyshev and a finite union bound for each fixed maximum offset and number of positions, then choose a diagonal sequence of deterministic realizations; there are only nine cycles. Thus every fixed distinct-position pattern has the iid uniform color limit, on each cycle, while the traversal counts remain exact. The same proof works with p² colors.

In particular tr_N(P_i V_N^t P_j V_N^−t)→p^−2 for each fixed t≠0. More importantly the actual sufficient echo hypothesis of TRACE-804 §1 also holds in this comparison. With color c_j at position j, W_b=W^b has diagonal e_p(b c_j), and E_(b,c)=V_N^* W_b V_N W_c has diagonal e_p(b c_(j+1)+c c_j). For fixed t≠0 their adjoint autocorrelation is the mean

    e_p(b[c_(j+t+1)−c_(j+1)] +c[c_(j+t)−c_j]).

For |t|≥2 all four positions are distinct once n grows. For t=1 the extreme coefficients are b at j+2 and −c at j; for t=−1 the extremes are c at j−1 and −b at j+1. If (b,c)≠(0,0), at least one independent color in this formula has a nonzero character, so the limit is zero. This also covers a rank-two torsion group with color vectors and nontrivial characters. The fixed-R Gram, block averaging and signed critical directed-mark theorem of TRACE-804 §2 consequently apply to this comparison verbatim. Hence the example reproduces the **full sufficient finite-lag coarse input** to that theorem, including complex signed transition marks, and nevertheless perfectly fails (3). It is not a counterexample to the physical fixed-coupling unitary or to any estimate relying on its additional oscillatory phase geometry.

## 3. Exact spectral averaging, rank-one gain, and the rank-d trace loss

For any unitary V, rank-d projection P, Q=I−P, W_θ=V e^(iθP), cyclic differentiation gives

    ∂_θ tr_N W_θ^m=i m tr_N(P W_θ^m).

Thus averaging the P-weighted eigenphase measure over θ is exactly the flat measure of mass d/N, by Fourier coefficients: every nonzero m integral vanishes by periodicity. This is a one-point weighted spectral averaging, not a statement on I_(N,m), which weighs two eigenphases at the **same** θ. It holds in (A) as well.

The exact Schur decomposition gives a sharper view of what rank reasoning does. Define on P

    B(w)=w PVP+w² PVQ (I_Q−w QVQ)^−1 QVP .

Then det(I−w V(Q+zP))=det(I_Q−w QVQ) det(I_P−z B(w)), for |w|<1, and B(0)=0. It is matrix inner: on |w|=1 away from the finite possible Q-block poles, solve x=w(QVPu+QVQx) for hidden x. Then wV(u,x)=(B(w)u,x), so norm conservation proves B(w) unitary on P. Taking the logarithmic determinant gives exact signed visit-count coefficients for j≥1,

    a_(m,j) = [z^j] tr_N[(V(Q+zP))^m]
            = (m/(Nj))[w^m] Tr_P(B(w)^j).

The constant coefficient is tr_N((QVQ)^m).

There is an exact Bessel gain at matrix level: the functions B(w)^j e_a (j≥0, a from an orthonormal port basis) are orthonormal in vector Hardy space. Indeed pair j>k reduces pointwise on the circle to B^(j−k), whose analytic constant coefficient is zero. Test the orthonormal system against w^m e_b and sum b to obtain

    Σ_j ||[w^m] B(w)^j||_F² ≤ d .

However extracting the **scalar trace** costs the second factor d via |Tr A|²≤d||A||_F². For the macroscopic j∼m required by TRACE-804, the resulting O(d²/N²) energy is O(1), not O(1/m), when d is a fixed fraction of N. The inequality is genuinely sharp at matrix-inner level: B(w)=w^ℓ I_d is the delay transfer of d identical ℓ-cycles, each with a single exposed port; at m multiple of ℓ the coefficient j=m/ℓ has trace d and all other positive counts vanish. This simplest delay example need not have the mixing input in §2; the balanced-cycle construction supplies that independent countermodel. Hence an argument for the literal problem must gain a full factor d from signed trace structure, not merely Hardy orthogonality/rank.

## 4. Optional robust obstruction to qualitative eigenphase branch arguments

The balanced-cycle example can also have simple spectrum for every θ, positive eigenphase velocities, and nonconstant analytic phase gaps, while preserving (A) up to o(1) uniformly in θ. Take a generic comparison unitary V'_N within δ_N=N^−3 in operator norm of V_N. At m≈N, ||(V'_N e^(iθP))^m−(V_N e^(iθP))^m||≤mδ_N=O(N^−2) by unitary telescope; I_(N,m)→1. Fixed-lag moments and echo decorrelation still hold.

Why the generic choices are available: the multiple-eigenvalue stratum of U(N) has dimension at most N²−3 (unitary orbit dimension plus distinct eigenangle count, with one doublet maximizing it). Its image under (W,θ)↦W e^(−iθP), adding one circle parameter, has dimension ≤N²−2 and measure zero, by smooth local parametrizations. Thus almost every V'_N in an open ball has no degeneracy for any θ. At θ=0 one may also require all simple eigenvectors to have P-Rayleigh quotients strictly between 0 and 1 and pairwise distinct: equality/unity/zero is a nontrivial real analytic constraint on the eigenbasis and hence Haar-null. An eigenvector in ker P or ran P at any other θ would already be an eigenvector of V'_N in the same subspace. Thus each analytic eigenphase velocity lies strictly between 0 and 1, and no two branch differences can be constant on an interval, since distinct derivatives at θ=0 and analyticity contradict this (extend labels along the real θ line without crossing).

Uniformly, however, these velocities are r_P+O(Nδ_N). Indeed on each unperturbed cycle the phase polygon has spacing at least 4/N in chord metric and every normalized eigenvector has flat coordinate intensity, hence P overlap exactly r_P. Around a perturbed eigenvalue select the unperturbed spectral subspace inside chord 1/N: at most one level per cycle. The perturbed eigenvector has complement norm ≤Nδ_N by residual inversion, and P compresses to r_P I on the selected subspace since different cycles are orthogonal P-invariant summands. Its Rayleigh quotient differs from r_P by O(Nδ_N), uniformly θ. The exact Feynman--Hellmann generator −iW_θ^*∂_θ W_θ=P identifies the quotient with the velocity. So qualitative simplicity, strictly monotone spectral branches, exact weighted averaging, and nonconstant gaps can still coexist with maximum equal-parameter energy asymptotically. An argument by phase velocities needs genuinely quantitative *relative* speed or phase cancellation that excludes almost parallel branches on the Heisenberg scale. These are comparison matrices only.
