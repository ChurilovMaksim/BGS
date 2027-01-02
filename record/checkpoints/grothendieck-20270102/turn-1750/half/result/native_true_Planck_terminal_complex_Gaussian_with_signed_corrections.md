# Native true Planck terminal complex Gaussian and finite signed differential corrections
This extracts the actual **leading geometric phase** of the Planck coherent terminal mark, not a phase-averaged or bare trajectory approximation. It builds on 372b4edc's finite independent-date algebra, 38142284's single exceptional Weyl step, and 5e55c374's strengthened pure-state trace reconstruction. The leading kernel is a complex Gaussian determined by the true stable/unstable tangent projections; retaining three correction orders in N^-1/2 yields O(N^-1) error for the complete signed coherent return at proportional clocks. This is a genuine local phase-space mark mechanism, not a proof of interference cancellation of its coherent root sum.

## 1. Exact cubic connector remainder and linear terminal covector
Retain the finite cyclic relative displacement w_j(v) in the independent-date A'_m, with Σ||w_j||≤C|v|. Uniform analytic derivatives of the actual periodic Hamiltonian map in this Banach algebra follow from the finite Fourier ODE coefficient estimates used in 372b4edc. Taylor along the straight connector gives
    b_j(t)=F(X_j+t w_j)−F(X_j)=t DF(X_j) w_j+E_j(t),
    ||E_j(t)||≤C t²||w_j||², ||∂_tE_j(t)||≤C t||w_j||².
The full linear self-wedge σ(t DF w,DF w) is exactly zero in the commutative algebra, not just its bare linear part. Hence the exact connector area C_j=(1/2)∫σ(b_j,b'_j) is O(||w_j||³), including complex v sufficiently small. Summing gives
    ||A(v)||=||Σ C_j||≤C |v|³.
Thus the ribbon contributes no quadratic terminal phase.

Let S_m(X)=D_v w_0(0) in this same algebra. Differentiating the finite cyclic relative equation shows
    ||S_m−(L^m−I)^-1||_ρ≤10^-15
as a conservative bound: the bare cyclic Green inverse norm≤3, the perturbing Dg_τ norm<10^-20, and the difference of the two inverse linear solutions is bounded by the usual Neumann resolvent difference (at most C·10^-20). On the TRUE ordinary periodic orbit, implicit differentiation of F^m(x_v)−x_v=v plus the fixed deck gives exactly
    S_m(X_x)=(DF^m(x)−I)^-1.
In the genuine stable/unstable eigenline splitting, write P_s(x) and P_u(x)=I−P_s(x) for the corresponding oblique tangent projections. If Λ_m(x) is the cyclic expanding multiplier of the actual Anosov map, then
    S_m(X_x)=P_u(x)/(Λ_m(x)−1)+P_s(x)/(Λ_m(x)^-1−1)
             =−P_s(x)+O(exp[−(H−δ_τ)m]).
The last bound uses the uniform near-bare cone separation and multiplier estimate, so it remains uniform at every root. This is why the leading quadratic chirp uses the **true** tangent projection rather than an arbitrary fixed classical chart.

## 2. Analytic Planck expansion, controlling the full signed phase
Put ε=N^-1/2, K=k/√N, so v=ε J K. After removing the original e(k·X_0) factor, the exact finite terminal ratio from TRACE1524 and 372b4edc is
    exp[iπ K·w_0(ε JK)/ε −2πi A(ε JK)/ε²
                       +L_amp(ε JK)+ε² ΔB(ε JK)].
Here L_amp and ΔB denote the same half-density log/feedback difference as in 38142284; all are analytic and vanish at v=0. Factor its leading part exp(iπ K·S_m(X) J K). The remaining exponent is analytic in ε at zero and vanishes there, because w_0(v)−S_m v=O(|v|²) and A(v)=O(|v|³). On the ε disk of radius ρ_K=c/(1+|K|)^3 (fixed sufficiently small c) every term of this residual exponent has bounded Wiener norm, uniformly m,N. The exponential's Taylor expansion consequently has
    1+Σ_(j=1)^J ε^j B_(j,m,N)(K;X)+rem_J,
    ||rem_J||_ρ≤C_J [ε(1+|K|)^3]^(J+1)
whenever ε(1+|K|)^3≤c/2. The B_j are polynomials in K of degree≤3j, with uniform fixed-order A'_m coefficients: at exponent order j the phase terms have degree at most j+2 (from the extra ε^-1 or ε^-2), amplitude degree≤j, feedback degree≤j−2, and all start at j≥1. Exponentiation partitions of j therefore have degree≤3j.

The leading phase's bare part exp(iπ K·(L^m−I)^-1 J K) is a constant unit scalar for real K. Factoring it out leaves the A'_m bound
    ||exp(iπ K·S_m J K)||_ρ≤exp(10^-13 |K|²)
by §1 (fixed coordinate constants absorbed). This tiny bound, rather than a rough exp(C|K|²), is crucial: a real leading phase of order one does not cost exponential growth in the Fourier algebra except for its literal tiny nonlinear change.

Apply the peeled single external Weyl trace-class step argument of 38142284: for any such Fourier coefficient, extracting date0 costs at most CN exp(C|k|/√N)=CN exp(C|K|), and all other independent-date modes are paid by the fixed A'_m weight. The trace bound is thus uniform for arbitrarily large individual k with this explicit linear factor, not exp(ρ|k|). Consequently the coherent gaussian sum of the Taylor remainder is a signed whole-root error of order N ε^(J+1) after summing the polynomial moments, as proved below.

## 3. Exact coherent Fourier weights and leading complex Gaussian
Use the actual periodized finite Gaussian seed ψ_0 of TRACE556 and its ordinary Weyl translates ψ_x, with the physical center x identified by the exact Weyl conjugation character exp(−2πik·x) of the projector coefficient. Write
    a_(N,x,k)=N^-1 ⟨ψ_x,W_k^*ψ_x⟩ .
For |k|≤C sqrt(N logN), the ordinary half Weyl convention gives
    a_(N,x,k)=N^-1 exp(−2πik·x) exp(−π|k|²/(2N))+O(N^-1 exp(−cN)),
uniformly x. Here is the elementary Gaussian calculation: the seed in integer positions is proportional to Σ_n exp(−π(j+nN)²/N); ordinary W_(a,b) uses the exact midpoint j+a/2 in its character. In the covering sum the term with equal period images reduces by completing the square to
    exp(−π a²/(2N)) Σ_(j∈Z) exp(−2π(j+a/2)²/N) exp(2πib(j+a/2)/N).
Poisson summation gives the leading sqrt(N/2) exp(−π b²/(2N)), and all nonzero reciprocal images are exponentially small uniformly in the stated range. The unequal period-image terms have displacement a±N etc and are likewise exponentially small. Normalization is the same computation at a=b=0. The sign of x is defined by the exact ordinary Weyl character, so there is no replacement of the physical midpoint with a raw modular midpoint.
The same periodized Gaussian estimate for all centered k gives a bound C/N times the periodized Gaussian exp(−c|k|²/N). Thus the tail |k|>C sqrt(N logN) can be made O(N^-M) in ℓ¹ for any fixed M by choosing C large.

At a true root y, by §1 replace S_m by −P_s(y) in the leading phase. This replacement costs O(|K|² exp(−(H−δ_τ)m)) pointwise for real K, including the polynomial corrected terms; its absolute root summation remains exponentially small because the absolute half-density grows only exp((H+δ_τ)m/2). Define
    Q(y)=sym[P_s(y)J],    A_y=(1/2)I+i Q(y).
Then the leading coherent terminal kernel is exactly the periodized complex Gaussian
    K_(N,y)(d)
      = N^-1 Σ_(k∈Z²) exp(−π k^T A_y k/N +2πik·d)
      = (det A_y)^−1/2 Σ_(ℓ∈Z²) exp[−π N(d−ℓ)^T A_y^-1(d−ℓ)] .
The square root is chosen continuously from positive real part; Re A_y=I/2 and the complex Gaussian Fourier transform follows by analytic continuation from real positive matrices (or direct completing square). The uniform real cone bounds make Re A_y^-1 uniformly positive, so this is a genuinely Planck-local complex kernel. Its physical evaluation is at d=y−x.

There is an exact geometric invariant: det Q(y)=−1/4 for every true stable projection. In fact P_s=s l^T with l^T s=1 and Q is the symmetrization of the rank-one matrix s(l^T J). In two real dimensions det(sym[u v^T])=−(det(u,v))²/4, while |det(s,J^T l)|=|l·s|=1. Hence det A_y=1/2+(i/2)tr Q. This leading covariance has explicit stable/unstable geometry and does not arise by choosing a positive isotropic substitute for the signed action.

## 4. Corrected local kernel and signed O(N^-1) coherent trace
Write B_j(K;X)=Σ_(|ν|≤3j) B_(j,ν)(X) K^ν. With derivatives in d holding A_y fixed, put
    D_N^ν=(2π i sqrtN)^(-|ν|) ∂_d^ν,
    K^corr_(N,m,x)(y)=K_(N,y)(y−x)
       + Σ_(j=1)^3 N^-j/2 Σ_(|ν|≤3j)
                     B_(j,ν)(X_y) (D_N^ν K_(N,y))(y−x).
These coefficient evaluations retain the finite actual orbit-relative graph data of §2. The kernel and its derivatives have gaussian Planck localization; the coefficient norms are fixed-order bounded. No claim is made that the complete corrected scalar is a positive weight.

Using the exact coherent Fourier weights in the terminal ordinary-root sum, the signed Taylor error at J=3 is ≤C N ε^4=C/N. Indeed each kept k's whole signed error is bounded by
    C N exp(C'|K|+10^-13|K|²) ε^4 (1+|K|)^12,
by §2's peeled trace bound, and its coefficient is at most C N^-1 exp(−π|K|²/2). The rescaled two-dimensional lattice sum N^-1 Σ_k exp(−π|K|²/2+C'|K|+10^-13|K|²)(1+|K|)^12 is uniformly finite. The Taylor condition ε(1+|K|)^3≤c/2 holds throughout |K|≤C sqrt(logN). The actual quantum/coherent tail outside that window is negligible by the Gaussian weight and trivial |Tr W_k U^m|≤N; the leading and corrected Gaussian root marks can also restore all integer Fourier modes because the same peeled estimate, tiny nonlinear leading phase factor and polynomial coefficient bounds give exponentially decaying Gaussian tails. The finite S_m-to-true P_s replacement in these restored marks is done on real root evaluations afterward, with the exponential absolute cost of §3. Aliases in the high integer tails are harmless since they are treated as genuine physical real Fourier multipliers in TRACE1521, not as changes of centered physical translation representatives.

Finally 5e55c374 gives the O(N^-1) actual pure-state quantum-to-terminal-root error on C_0 logN≤m≤BN. Combining proves the complete signed return
    ⟨ψ_x,U_N^m ψ_x⟩ = Σ_(Fix F^m) β_(N,m)(y) K^corr_(N,m,x)(y) + O_B(N^-1)
uniformly over all finite-grid coherent centers and these clocks. This is an actual Planck complex local kernel with genuine stable/unstable covariance and explicit finite higher action corrections. The signed error does not multiply the huge unsigned root entropy: it is paid by the complete real marked trace theorem, with only the exponentially small true-projection replacement paid absolutely.

The kernel representation is now fine enough for actual Planck coherent positive windows, scalar optical cross fields and signed close encounters. It does not evaluate the long signed ordinary-root product in such tests; the central native stationarity and Sine₂/J₂ remain open. No random phase, fake independent root model, or positive Gaussian replacement of the complex phase is asserted.
