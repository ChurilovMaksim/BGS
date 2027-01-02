# The soft Schur return admits an asymptotically inner determinant, equivalent to the original bounded spectral criterion

## General theorem: remove the nonnormal soft boundary defect without hardening
Let U_N be unitary and 0≤C_N≤I, with r=Tr C=Na (r need not be integral), r→∞, a^-1=o(log N), and r²/N→∞. Suppose the soft open A=(I−C)U has spectral radius <1. Use the same analytic contractive S(z)=z C^(1/2)U(I−zA)^−1 C^(1/2) as 08984e0f. For fixed s>0 set u=e^−s/r and
    F_C,s(z)=u^(r−N) det[(uI−S(z))(I−u S(z))^−1].
Then F_C,s is analytic on the closed disk, F_C,s(0)=e^−s, and as N→∞
    || |F_C,s|²−1 ||_{L¹(T)}→0.
More strongly, let B_C,s be the finite inner Blaschke factor of F_C,s (unit phase chosen by the positive outer factor at zero). Its degree is exactly N, and
    ||F_C,s−B_C,s||_{L²(T)}→0,      |B_C,s(0)|→e^−s.        (1)
Thus the ordinary nonnegative Fourier coefficient squared masses of the normalized soft analytic determinant differ in total variation by o(1) from a genuine inner degree probability. This holds despite S(e^{iΘ}) not generally unitary. No spectral count UI, hard projector replacement, or random secondary origin is assumed.

## 1. Exact determinant and outer defect
By the exact Schur occupation characteristic identity of 08984e0f, writing D_w=(I−C)+wC,
    F_C,s(z)= u^r det(I−z D_(1/u) U)/det(I−z D_u U).
The denominator has no zero on the closed disk: D_u U is a contraction, and equality of norm for a modulus-one eigenvector forces C Uψ=0, hence a forbidden dark eigenvector of U in ker C. Similarly D_(1/u) U has minimum singular value≥1, and a modulus-one eigenvalue would force the same forbidden dark vector. Thus all its eigenvalues have modulus strictly >1, and the numerator has N zeros inside the disk. In particular F has exactly an inner factor of degree N, with zeros the eigenvalues of (D_(1/u)U)^−1. Also
    |F_C,s(z)|≤u^(r−N)
on |z|≤1 by contractivity of S and the operator disk automorphism: the singular values of (uI−S)(I−u S)^−1 ≤1 follows by multiplying out its defect using I−S*S≥0. This bound is harmless since u^(r−N)=exp[O_s(1/a)]=N^o(1).

On the unit circle outside the original finite poles let κ_j=x_j+i y_j be the eigenvalues (algebraic multiplicity) of the exact Cayley K_C=I−C+iH_C, so 0≤x_j≤1 and Σ x_j=N−r. Put h=(1−u)/(1+u)=O_s(1/r). By rational spectral mapping,
    log |F_C,s| = (r−N)log u + Σ_j log |(1−hκ_j)/(1+hκ_j)|.
The scalar logarithm is −atanh(2h x/[1+h²(x²+y²)]), whence uniformly for all real y and x∈[0,1],
    log |(1−hκ)/(1+hκ)| = −2h x/(1+h² y²)+O(h³).
Also log u=−2h+O(h³). Exact subtraction of the real-part baseline gives the key positive defect identity up to a uniform algebraic error:
    log |F_C,s| = 2h Σ_j x_j·h² y_j²/(1+h² y_j²) + O(Nh³). (2)
In particular the negative log part is at most O(Nh³). This subtraction fails if the soft nonnormal Cayley term I−C is discarded.

Use fef07bd1 dimension-free weak count for the SAME nonnormal Cayley:
    E_Θ # {|κ_j|≥t} ≤ C r/t, t≥2.
Since |y_j|≤|κ_j|, integrate the scalar derivative of h²t²/(1+h²t²) from 2 to infinity and use the trivial N count below 2. This gives
    E Σ_j h² y_j²/(1+h² y_j²) ≤ C(Nh²+rh),
    E |log |F_C,s|| ≤ C_s (Nh³+rh²) = O_s(N/r³+1/r).
The uniform pointwise upper bound on |F| plus (2) and the elementary Lipschitz bound for the exponential on this bounded log range imply
    E ||F|²−1| ≤ N^o(1) O_s(N/r³+1/r)→0.
All means here use one common uniform Θ. No L² count estimate was needed.

Factor F=B O with O outer analytic zero-free, O(0)>0. Then log O(0)=∫log|F|→0, so O(0)→1; and ||O||²₂=||F||²₂→1. Consequently ||O−1||²₂=||O||²₂+1−2O(0)→0. Since B inner, ||F−B||₂=||O−1||₂→0. This proves (1); Fourier squared mass total variation follows by Cauchy–Schwarz and Parseval. The scalar c=F(0) is exact, even when r noninteger.

## 2. Actual scalar-damping eigenmatching, hence bounded full weak law transfer
Suppose additionally there exists T=T_N satisfying T²/(Na²)→0 and
    σ_N = a^-1 ||T^-1 Σ_{t<T} U^-t C U^t − aI||_{2,N}→0.
For the actual soft moving ball C of 9cb55550/f7fe6cd5 these follow from admitted short-time Egorov and classical mixing; a inverse iterated-log, T=c logN (a smaller sublog is also admissible). Notice the condition is the ordinary relative QE, not the stronger σ²/a→0 used in the direct Cayley matching theorem.

The zeros of B_C,s are eigenvalues of U* D_(1/u)^−1, similar to e^{−B_N/N}U* with B_N=N log D_(1/u) Hermitian. Taylor in s/r gives
    B_N=(s/a) C+O_op(N/r²),
    N^-1 Tr B_N=s+o(1),
    ||B_N||≤C_s/a,
    ||T^-1 Σ_{t<T} U^-t B_N U^t − s I||_{2,N}=o(1).
Thus exactly the general weak-damping spectral matching theorem c3d1e08e applies (it permits growing M_N provided T² M_N²/N→0). Zeros λ_j of B_C,s and original U eigenangles θ_j admit a matching with
    N^-1 Σ_j (N dist_cyc(arg λ_j,−θ_j))²→0,
    N^-1 Σ_j (−N log |λ_j|−s)²→0.                         (3)
This is a nonnormal eigenvalue comparison under actual soft damping, not a naive trace telescope over Heisenberg periods.

Let B_orig,s be the ordinary degree-N inner Blaschke function with zeros e^-s/N e^-iθ_j (as used in the maintained native positive integer Blaschke-Schur criterion). For any disk zero λ_j, its contribution to angular phase derivative is the ordinary Poisson kernel P_λ. Under (3), the normalized field N^-1Σ P_λj of B_C,s differs in L¹ of the uniform angular coordinate from that of B_orig,s by o(1). Indeed for radial exponents in [s/2,2s] the normalized L¹ shift/radial Lipschitz bound of the periodic Poisson kernel is C_s min(1, |N angle difference|+|radial exponent difference|), by differentiating its elementary scaled profile; outside this range simply bound the difference by 2 (both kernels have unit normalized integral). The exceptional fraction goes to zero by (3), Cauchy controls the rest. No finite spectral spacing hypothesis is required.

Consequently for any fixed physical shift t/N and any finite list of fixed microscopic probe shifts and integer powers, the shifted autocorrelations of the products of B_C,s converge to those of the corresponding products of B_orig,s. The proof is the exact integrated angular phase derivative identity along each shift arc and the inequality |e^{i x}−e^{i y}|≤min(2,|x−y|), followed by the uniform mean L¹ field error, times bounded finite shifts. No assertion about absolute global phases is made.

By (1), replacing B_C,s by F_C,s is valid for one-copy autocorrelations immediately. For fixed positive integer products of F at finitely many shifts, the same replacement holds in L² using the deterministic bound |F|≤N^o(1) and the quantitative bound above ||F−B||²₂=O(N^o(1)(Nh³+rh²))=N^−1+o(1); ordinary product telescoping costs only finitely many subpower factors. The Fourier probability tests (normalize their vanishing norm error) of these actual soft determinants therefore have exactly the same weak limits as the original full integer-positive Blaschke family. By the maintained native_positive_integer_blaschke_schur_ward_and_convex_clock_floor.md criterion, they characterize the complete original common-origin weak point-process law at one fixed s. This is an actual soft analytic occupation-determinant realization of the all-order bounded criterion, not merely a local count transfer.

## Scope
The positivity defect, outer factor, and scalar damping comparison join the literal original spectrum to an actual analytic soft occupation polynomial ratio. They do not evaluate the resulting Fourier probabilities. One still needs native signed phase covariance at the bounded determinant level; no J2 or weak Sine₂ closure follows from asymptotic innerness. In particular the rigid or clustered scalar-aperture comparator has the same asymptotic innerness.
