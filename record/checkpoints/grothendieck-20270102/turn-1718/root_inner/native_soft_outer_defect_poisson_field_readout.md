# First non-inner correction of the soft occupation determinant reads the original microscopic Poisson field

**Native/general scoped theorem.** Keep a632c443 and the same exact positive soft C, r=Na, u=e^-s/r, normalized analytic determinant F_C,s. Let B=C(I−C), b=Tr B/N, with b/a bounded in [0,1] and asymptotically positive for the admitted half-plateau aperture. Suppose the strengthened relative time-average defect of both observables satisfies
    σ²=a^-2(||K_T(C)−aI||²_{2,N}+||K_T(B)−bI||²_{2,N}), 
    σ²/a→0,    T/r→0.
The actual native moving soft ball has these premises by f7fe6cd5 and the maintained short-time calculation. Let x_j=N(θ_j−Θ)/(2π) use principal differences (and the periodic lift on the local line). Then for fixed s>0,
    r log |F_C,s(e^-iΘ)|
      − s(b/a) Σ_{j=1}^N s²/(s²+4π² x_j²) →0
in probability, and in L¹ of the same single common origin under the stated trace and count estimates below. This is a first-order **outer-modulus readout** of the original microscopic positive Poisson field. It is not a law for the field, or a proof of its intensity UI.

## 1. Exact positive Cayley defect and tail control
At boundary z let κ_j=x_j^C+iy_j be the algebraic eigenvalues of K_C=I−C+iH_C, so 0≤x_j^C≤1. Formula (2) of a632c443 gives with h=(1−u)/(1+u),
    r log|F| = 2rh Σ_j x_j^C h² y_j²/(1+h² y_j²) + O(N/r²).
Here 2rh→s, N/r²→0. The universal dimension-free count fef07bd1 gives E #|κ|≥t≤Cr/t for t≥2. Hence for fixed ε>0, the total expected summand from |y_j|≤εr is O(N/r²)+O_s(ε) (integrate the derivative of h²t²/(1+h²t²), using the weak count for t≥2). The contribution from |y_j|≥M r is ≤C/M in expectation. Thus we may use smooth cutoffs to reciprocal windows ε≤|y|/r≤M with arbitrarily small limiting L¹ tails. The original Cauchy kernel sum has the same tail bounds for reciprocal coordinate d_j=1/(π x_j) by exact unit intensity: original |x_j|<1/M gives expected O(1/M), and |x_j|>1/ε gives O(ε).

## 2. Real loss asymptotically constant on large reciprocal modes
Fix a reciprocal window as above. Choose R→∞ slowly with Rσ²/a→0 and TR/r→0. Take the original near-phase list |θ_j−Θ|≤2πR/r and matrix M=a^-1/2 C^1/2 Ψ as in 08984e0f. On this list the exact time-average multiplier controls the two Gramians:
    E(||M*M−I||²_HS + ||M*(I−C)M−(b/a)I||²_HS)≤C Rσ²/a→0.
If both good in operator norm, every unit vector in Ran M has I−C quadratic value b/a+o(1). A unitary Schur vector v_j of K_C with |y_j|≥εr has ||(H_C−y_j)v_j||≤3 by f7fe6cd5 and is at distance O(1/(εR))+O(1/r) from Ran M (project the H_C residual onto its orthogonal complement; far cot op≤Cr/R). Its real diagonal loss is exactly ⟨v_j,(I−C)v_j⟩, so x_j^C=b/a+o_P(1), uniformly over these high modes. This proves the claimed replacement in probability since the number of such modes is O_P(1) by weak count.

For L¹ replacement without moment UI, use Gram surgery. Take good eigenspaces of each Hermitian Gram within tolerance δ_N→0 chosen slowly (relative to their expected squared Frobenius errors), and intersect them. The bad codimension d_bad has E d_bad≤C Rσ²/(a δ_N²)→0. The good image M_g is injective and its relative I−C quadratic deviation is O(δ_N) on all unit vectors. For high Schur vectors,
    |x_j^C−b/a|≤C[δ_N+1/(εR)+1/r+||P_(Ran M ⊖ M_g)v_j||].
The sum of the last norms over high j is at most sqrt(high count) sqrt(d_bad) by orthonormality; expected value tends zero by Cauchy–Schwarz and the uniform weak expected high count. Thus replacing all x_j^C on the window by b/a has vanishing expected absolute error, no extra pair-count assumption.

## 3. Reciprocal-position matching in L¹ (avoid hidden count UI)
The direct matching 08984e0f gives spectral count comparison in probability; here we need an L¹ version for a compactly supported Lipschitz function f(y) in the reciprocal window. First compare the complex Cayley imaginary parts to eigenvalues of H_C: the Schur identity of 9086103b gives squared matched error Σ_j |y_j−h_j|²≤Tr C²≤r. Dividing by r, the error is bounded in normalized sum of squares by 1/r. Only pairs with at least one endpoint in an enlarged reciprocal window can change f, except pairs with displacement ≥a fixed enlargement margin, whose count is O(1/r). The expected count of high y_j is bounded by the weak count; the expected high h_j count follows from this same matching and Chebyshev. Hence Cauchy–Schwarz over active pairs bounds the expected f-sum error by O(r^-1/2), with no second count moment.

For H_C/r compare to the near diagonal operator M diag(d_{N,j}) M*, d_{N,j}=(1/N)cot((θ_j−Θ)/2), plus far operator of norm C/R. First omit near indices with |x_j|<η (η fixed small). This deletion changes H_C/r by rank at most #such labels, of expected ≤2η; a rank-d Hermitian perturbation changes the trace of a compact piecewise C¹ test f by at most d·∫|f′|, by spectral count interlacing. Now all retained diagonal coefficients are uniformly bounded O(1/η). Apply the same Gram good-subspace surgery to retained columns: compression away from the bad codimension alters M diag(d) M* by rank at most 2d_bad (write D−P_good D P_good as the sum of two terms of rank ≤d_bad), and similarly changes the original diagonal list by rank≤2d_bad after zero-padding the compression. On the good image, polar normalization changes the compressed diagonal operator by op O(δ_N/η), since its good Gram is within δ_N of the identity. Add the far op error O(1/R). Weyl Hermitian eigenvalue matching for this op perturbation gives trace f-error bounded by Lipschitz(f) times the small op error times the number of eigenvalues in a slightly enlarged reciprocal window. This number has uniformly bounded expectation: the original list has unit intensity, and the rank changes have expected O(η)+o1. Thus expected error tends zero at fixed ε,M,η; let η→0. The formula d_{N,j}→1/(π x_j) on bounded x_j away from zero is uniform, and the same truncation controls edge errors. This establishes L¹ comparison for all such reciprocal-window tests. It uses first-intensity bounds only, not uniform square moments.

## 4. Finish and exact mean
Apply §2–3 to the compactly cut off profile h²y²/(1+h²y²), remembering h r→s/2, and remove ε↓0,M→∞ by §1. The limiting expression is
    s(b/a) Σ s²/(s²+4π² x_j²),
as stated, since y/r≈1/(π x_j). In fact the exact Jensen mean of log|F| is log(u^r det D_(1/u)) with the modulus phase known from the degree-N factor. Taylor of log D_(1/u) gives
    r E log|F| = s² b/(2a)+o(1),
matching the Poisson-field expectation using ∫ s²/(s²+4π² x²) dx=s/2. This equality of means is not new count UI: rare clusters may still carry finite mass. The point of the theorem is the explicit first-order outer-defect readout from a truly soft signed occupation determinant on the fixed native U.

The law of this positive field and its multi-probe joint distribution remains to be determined. If actual UI for scaled outer defects were obtained, it would transfer to corresponding original Poisson counts through this L¹ equivalence in the usual asymptotic sense. No such UI is inferred from nearly-inner normalization alone. No Sine₂ or J2 value is claimed.
