# Exact flux-continuous positive Gaussian relative Weyl mark and critical all-clock interlevel correlation

**Working, unnumbered.** This is a stronger replacement of the *Gaussian* part of the preceding centered-Dirichlet working mark, not a new BGS closure. Use the original signed pair at coprime positive odd N>M (especially N=n+2, M=n−2 for odd n), with no phases added to the physical operators. It yields an exact common-mark correlation of all integer clocks with no ordering error, at every Gaussian aperture above the exact effective relative Planck area. At the smallest such Gaussian mark the operator has rank at most N−M. At the same level it also gives exactly positive marks, with the same coefficients, because the relative Weyls commute. No estimate of the resulting marked long-time trace is asserted.

## 1. Exact signed relative Weyl representation, independent of the physical kick

Put D=NM and K=N−M (positive even). Use the geometric signed ordinary Weyls of the exact signed difference-level coproduct (SHA97c4e97d4dd7c8bd73b03f78105aca2b7c1117c684bab9a397dfef99516d8e68). In the source pair H_N tensor conjugate H_M define

T_(k,l)=W_N(k,l) tensor conjugate W_M(k,l).

These have ordinary Weyl product with effective signed parameter Δ=1/N−1/M=−K/D. This is not a new physical negative-level model. Since N,M coprime, the actual source position coordinates (j_N,j_M) are permuted bijectively to j=M j_N−N j_M modulo D by CRT. Under this permutation, the exact operator on functions of j is

(T_(k,l) f)(j)=e(k(j−Kl/2)/D) f(j−Kl).

Indeed on both factors the geometric shift is +l, including on the conjugated Weyl, and the conjugated modulation subtracts its M phase. One gets exactly the displayed phase and shift with no modular-half substitution. Since K is even, T is periodic in both integer labels modulo D. The normalized trace of T_(k,l) is zero unless D divides both k and l: the shift first forces l modulo D=0 because gcd(K,D)=1, and then the modulation character forces k modulo D=0. In that case T is the identity, including its half phase. This gives an elementary exact relative representation without invoking finite Stone–von Neumann.

## 2. Positive Gaussian, including critical exact rank bound

For real γ>0 put
G_γ= sum_(k,l in Z) exp(−γ(k²+l²)) T_(k,l),
C_γ=(sum_(k in Z) exp(−γk²))².
These series converge absolutely in operator norm. We show G_γ≥0 if γ≥π K/(2D)=π|Δ|/2. For γ in this range, E_γ=G_γ/C_γ is an exact positive contraction (the upper norm bound follows from unitary terms and total positive coefficient C_γ).

Write j,j' for any integer lifts of two relative position labels. From the displayed Weyl formula the kernel of G_γ is

sum_(l: j−Kl≡j' mod D) exp(−γl²) sum_(k in Z) exp(−γk²) e(k(j−Kl/2)/D).

Let j''=j−Kl. By ordinary Gaussian Poisson summation the inner sum is
sqrt(π/γ) sum_(p in Z) exp(−π²(j+j''−2Dp)²/(4γD²)).
Set x=j−Dp, y=j''−Dp. As (p,l) varies with the congruence, these are exactly all integer pairs x≡j mod D, y≡j' mod D, x≡y mod K, ONCE each: p=(j−x)/D and l=(x−y)/K are unique. Thus the exact kernel is

G_γ(j,j')=sqrt(π/γ) sum_(x≡j(D), y≡j'(D), x≡y(K))
                exp(−a(x−y)²−b(x+y)²),
a=γ/K², b=π²/(4γ D²).

The admitted γ means a≥b>0. On integers x,y the Gaussian kernel factors as
exp(−(a+b)x²) exp(−(a+b)y²) sum_(h≥0) (2(a−b))^h x^h y^h/h!.
This is a positive-semidefinite kernel on every finite set (sum of real rank-one Gram kernels with nonnegative coefficients). The restriction x≡y mod K is a block decomposition into K classes, hence also positive. For any finite cutoffs on x,y, its pushforward under x→j mod D is positive. Taking both cutoffs to infinity preserves positivity because the Gaussian quadratic form is bounded below by 2 min(a,b)(x²+y²), giving absolute convergence in every entry. This proves G_γ≥0, not just approximate positivity.

At γ=γ_min=π K/(2D) one has a=b; only h=0 remains. Thus exactly
G_γmin= sqrt(π/γ_min) sum_(rho mod K) f_rho f_rho*,
f_rho(j)=sum_(x≡j(D), x≡rho(K)) exp(−2a x²).
In particular rank G_γmin≤K. This is an explicit coherent-state finite-rank mark on the physical signed pair (via the source CRT permutation), no limit, approximate product sector, or low-rank truncation made. A more precise rank equality is not claimed.

The trace is exactly
Tr E_γ = D (sum_(r in Z) exp(−γ D² r²))² / C_γ.
For fixed K and D→∞, with γ≥γ_min and γ→0, the numerator multiplier tends to one exponentially since γD²≥π KD/2. Poisson summation at zero gives C_γ=(π/γ)(1+O(exp(−π²/γ))), so Tr E_γ~Dγ/π. In particular at γ_min the trace tends to K/2 (compatible with the rank bound and positive contraction). At γ=c/n, fixed c>0 and N=n+2,M=n−2, Tr E_γ~cn/π, while relative aperture is of order sqrt(γ)~n^−1/2.

## 3. Exact whole-clock correlation and equal-level comparator

Let Q=U_N tensor conjugate U_M, z_(k,l)(N,m)=Tr(W_N(k,l)U_N^m), and similarly for M. Absolute convergence and finite tensor trace factorization give exactly, for every integer m and every γ>0 (positivity under the range above),

Tr(E_γ Q^m) = C_γ^−1 sum_(k,l in Z) exp(−γ(k²+l²)) z_(k,l)(N,m) conjugate(z_(k,l)(M,m)).

In particular no estimate on trace statistics or exchange of a derivative with a large-N limit is used. This is the exact Gaussian analogue of the critical Fejer mark, with ZERO ordering remainder also when γ is as small as γ_min rather than the previous critical mesoscopic choice.

At equal levels N=M=n, the actual system T_(k,l)=W_n(k,l) tensor conjugate W_n(k,l) is commuting and exactly periodic modulo n; it is positive for EVERY γ>0: simultaneously diagonalize the two unitary generators, then the Gaussian Fourier series factors into two positive periodized Gaussian values by Poisson summation. Exactly
Tr E_γ = n² (sum_(r in Z) exp(−γ n² r²))² / C_γ,
which is not the previous unequal-level trace formula with period D. At γ=c/n this is asymptotic cn/π, matching the unequal levels; at γ=c/n² the n-period aliases need not be negligible and are retained exactly. The same marked trace formula at equal levels is a nonnegative weighted sum of |z_d(n,m)|², including |p_m(n)|²/C_γ.

The coefficients of this Gaussian mark therefore specify a common signed Gram observation with unchanged positive weights across the adjacent and the same-level theory, and an exact positive relative operator even at the effective phase-space cell scale. In the equal-level case, γ→0 at fixed n approaches the rank-one identity-Choi projector because the residue coefficient weights become uniform; the weighted trace tends to one for any original unitary and clock. This follows either from Parseval in the n² ordinary Weyl basis, or from the even Gaussian Fourier periodization and the unique common invariant relative character. It demonstrates why the smallest mark alone is not sensitive to the desired microscopic pair law: nonzero Gaussian aperture or additional clock/dimension structure is indispensable.

No assertion is made that the adjacent marked signed correlation is close to the same-level nonnegative sum. Both the exact rank-K coherent-state cross echo and the aperture-expanded trace remain true long-time quantities of the original map. The present result is an exact native observable and its positive, flux-continuous realization; merely bounding |Tr E_γ Q^m| by Tr E_γ would give order n at γ=c/n rather than the needed bounded value or signed compensation. The pair BGS/Sine₂ target remains open.

No novelty claimed for Gaussian Fourier summation, Gram kernel identities, the finite CRT or the general coherent-state positivity of the Gaussian on a Heisenberg group. The result here combines them in the actual unequal-level signed Weyl code and fixes its exact residue/ordinary phase and aperture normalization.

## 4. Actual approximate uniform-marginal joint spectral coupling

On the original unequal coprime source pair, normalize the positive mark to a density operator rho=E_γ/Tr E_γ. Let B= (sum_(r in Z) exp(−γ D² r²))² ≥1. Then exactly
rho=(DB)^−1 sum_d exp(−γ|d|²) W_N(d) tensor conjugate W_M(d).
Partial trace over M kills every label except d∈M Z² by ordinary Weyl trace orthogonality. For the latter the normalized M trace is a scalar of modulus one (the ordinary half-phase sign is allowed), and each surviving W_N(d) is unitary. Therefore
||Tr_M rho − I_N/N||_1 ≤ |B^−1−1| + B^−1 sum_(q∈Z²\{0}) exp(−γ M² |q|²).
Since D=NM and B−1 is bounded by the latter sum (D²≥M²), this is at most twice that sum. The analogous bound for Tr_N rho uses N². For γ=c/n, fixed c>0 and comparable neighboring N=n+2, M=n−2, both are O(exp(−c' n)). Even at the minimum admissible gamma the bounds are O(exp(−π K M/(2N))) for comparable levels, with a universal implied constant when K≥2 and M/N bounded below; if K increases while the levels remain comparable, this vanishes exponentially in K. The trace bound is on the normalized density, not an unnormalized operator norm.

For any orthonormal eigenbases (including when eigenvalues repeat), put
pi_(i,j)=<psi_(N,i) tensor conjugate psi_(M,j), rho (psi_(N,i) tensor conjugate psi_(M,j))>.
This is an exact nonnegative probability array. Its two marginal l1 distances from uniform are bounded by the just displayed trace-norm estimates, using diagonal measurement contraction (or direct triangle inequality in the spectral basis). Moreover its angular difference characteristic function at every integer m equals Tr(rho Q^m), the exact signed Gaussian mark formula divided by Tr E_γ. Thus the original spectral measures admit this explicit native joint coupling with exponentially uniform marginals at aperture n^−1/2, and a finite-rank construction at the exact minimum aperture. No conclusion that this coupling places angles close together, or that its difference characteristic function is small, follows from the uniform marginals. That weighted dynamical question, not the existence of a formal coupling, is the next real issue.

## 5. Sharp effective aperture and asymptotic exact coherent rank

At gamma_min the Gram matrix of the K vectors f_rho has entries

<f_rho,f_sigma> = sum_(x≡rho(K), y≡sigma(K), x≡y(D)) exp(−π(x²+y²)/(KD)).

Write y=x+D l. Completing the square gives
x²+(x+D l)²=2(x+D l/2)²+D²l²/2.
Uniformly in any real shift of the residue-class Gaussian sum over x≡rho(K), its value with the first quadratic term is O(sqrt(D/K)) when D/K≥1 (by Poisson summation or the one-dimensional Gaussian integral bound). Thus all l≠0 total O(sqrt(D/K) exp(−πD/(2K))) uniformly over rho,sigma; the additional sigma congruence can be dropped for this upper estimate. The l=0 term is absent if rho≠sigma, and for rho=sigma is exactly
sqrt(D/(2K)) sum_(p in Z) exp(−π D p²/(2K)) e(p rho/K)
by one-dimensional Poisson summation. Consequently every Gram entry differs from sqrt(D/(2K)) delta_(rho,sigma) by O(sqrt(D/K) exp(−πD/(2K))). The matrix operator norm relative error is O(K exp(−π D/(2K))). In particular for fixed K and D→∞ (also comparable growing N,M), the Gram matrix is strictly positive for all sufficiently large D, so the exact rank is K. The nonzero eigenvalues of G_gamma_min are those of this Gram matrix multiplied by sqrt(π/gamma_min)=sqrt(2D/K); after dividing by C_gamma_min~2D/K they tend uniformly to 1/2. Thus the critical positive contraction is asymptotically half the orthogonal projection onto the explicit rank-K relative coherent subspace, even though no invariance of that subspace under Q is assumed.

The positivity threshold is sharp in its natural proportional asymptotic sense. Fix t with 0<t<π/2. For γ=t K/D take coprime comparable levels with D/K→∞, and let y_D be a positive multiple of K nearest sqrt(KD), so y_D/sqrt(KD)→1 and y_D/D→0. In the exact kernel formula consider rows and columns j=0 and j'=y_D. After dividing by sqrt(π/γ), the principal two-by-two matrix differs by o(1) from the unperiodized kernel at the two integer points 0,y_D. Indeed the primary lifts satisfy the common residue condition, and at least one nonprimary lift has absolute value ≥D/2 for all sufficiently large D. Since
a=t/(KD), b=π²/(4t KD),
the total of those other lifts is O_t(exp(−c_t D/K)) by bounding the kernel by exp(−2 min(a,b)(x²+y²)) and summing the Gaussian tails along the D-periodic lifts, ignoring the residue restriction. The limiting primary matrix is
[[1, exp(−t−π²/(4t))],
 [exp(−t−π²/(4t)), exp(−π²/t)]].
Its determinant is exp(−π²/t)−exp(−2t−π²/(2t))<0 precisely for t<π/2. Thus for each fixed such t, the actual finite G_gamma is not positive for sufficiently large D/K. This is a lower threshold statement only in the stated proportional limit, not a sharp condition for every small finite N,M or every γ depending arbitrarily on them.

## 6. Exact uniformization of the minimum-aperture spectral coupling by microscopic relative displacements

The exponentially small marginal defect at mesoscopic gamma can also be removed exactly at the minimum gamma, without spreading the relative displacements to macroscopic size. This is a concrete native state construction, not a claim that the resulting spectra can be matched at microscopic angles.

For rho the positive trace-one Gaussian mark at any admitted gamma, let a,a' be independent uniform over the ordinary N×N integer label square {0,...,N−1}², and b,b' independent uniform over the M square. Define the positive trace-one state
rho_unif = average_(a,a',b,b') T_w rho T_w*, w=a−a'+b−b'.
This is just a finite convex sum of the explicitly known original source Weyl conjugations; it introduces no phase into the physical Q. Its coefficient of T_d is the corresponding coefficient of rho multiplied by
chi(d)=|N^-2 sum_a e(Delta omega(a,d))|² |M^-2 sum_b e(Delta omega(b,d))|²,
which belongs to [0,1] and is nonnegative. Here conjugating T_d multiplies it by e(Delta omega(w,d)) by exact Weyl multiplication.

In the M-partial trace, only labels d=M q survive. Their first average is the sum of an N-character with exponent −K omega(a,q)/N; by gcd(K,N)=1 this is zero unless q∈N Z². Thus only d∈D Z² remain; on those labels the Weyl operator is identity, chi(d)=1, and summing the retained coefficient mass gives exactly I_N/N by normalization. The other marginal is exactly I_M/M by the identical argument. Hence measurement in the physical spectral eigenbases produces an exact uniform-marginal joint spectral coupling. Its all-clock difference characteristic is the same exact Gaussian cross-mark formula, now with the additional known nonnegative coefficients chi(d) (and the same normalization by the trace). The relative character shift for each conjugation is the torus vector Delta Jw (the integral symplectic coordinate relabeling J), of max norm at most |Delta|(N+M) before reducing modulo one. For comparable levels and fixed K this is O(K/N), a genuinely microscopic displacement in relative coordinates. The original state has aperture of order sqrt(gamma_min)~sqrt(K)/N, and the conjugations do not move the centers outside a microscopic neighborhood. No small rank of the averaged rho_unif is asserted: it is a finite mixture, and rank can grow. Nor is angular proximity of the coupled eigenvalues asserted.

The remaining native task is to estimate the coherent cross-echo Tr(rho Q^m), or the exact uniformized version, on clocks of order N. The equality of marginal distributions and the exact positive Fourier weights do not bound it, and even a single evaluated adjacent correlation cannot identify the same-level norm without additional dimension information. These constructions specify actual coherent source states and a possible cross-level observable rather than supplying a same-level trace limit.
