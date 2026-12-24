# Triangular Riemann–Siegel projection: exact native primitive-matched Abel derivative including the finite plateau cutoff

**Stable claim:** BGS-TRACE-1209

Literal fixed-tau U_N, actual exact W6 primitive operator determinant germ from independently audited the preceding exact W6 matched ratio theorem. For A=B=e^(−a/N), a>0 fixed, take exact self-inversive numerator representation by total degree j+k<=N direct and j+k>N jointly reflected, then select equal primitive multiplicities in each represented ratio term. Its normalized mixed source derivative at C=A,D=B is
     (1−e^(−2a))/(4a²)+O_a(N^-1).                         (A)
Equivalently the matched **triangular-projected** Abel derivative equals the finite CUE kernel derivative up to O(1/N), with the finite N plateau cutoff, not merely the infinite linear matched ramp. This solves the coefficient-projection gap of the earlier close-offset matched estimate **for this derivative and representation**. It is not a theorem on the complete physical Abel form factor: unmatched primitive interference under this projection remains uncontrolled.

## 1. Exact triangular self-inverse representation and derivative functional

D_U(z)=sum_{j=0}^N c_j z^j, c_j=c_N conjugate(c_(N−j)), |c_N|=1. Center-averaged physical ratio with A,C on positive z=e^(iφ) and B,D on negative z^-1, negative coefficients conjugate. For numerator degree (j,k) (actual 0<=j,k<=N), choose direct if j+k<=N. If j+k>N, reflect BOTH coefficients by self-inversive identity. Their exactly equal product equals the same represented coefficient pair at (j',k')=(N−k,N−j), with swapped inverse numerator variables (D^-1,C^-1) and exterior (CD)^N. Determinant phases cancel by |c_N|²=1 and center powers match since exterior z^N z^-N=1. Denominator variables (A,B) unchanged. The map of upper triangle is exactly j',k'>=0, j'+k'<N; direct lower triangle j,k>=0, j+k<=N contains only valid ≤N degrees. This partitions all numerator coefficients, including the odd seam, with no mixed singly-reflected region. Expand denominator and choose identical primitive multiplicity *in each representation*, then apply same direct/reflected degree filters. This defines a selected matched part, not equality to full center average. The primitive matched function in the represented variables is the earlier exact germ Z_match(A,B,C,D) (all-degree coefficientwise contraction). Its coefficient evaluation at fixed A,B as below is justified by absolute convergence of the primitive product on |C|,|D|<=e^-a/N (even absent close offsets), since e^-2ad/N dominates exp(Cd/N²). In reflected part, first extract finite triangular numerator polynomial, then substitute inverse sources, so no convergence outside the physical disk is used.

Write t=AB=e^(−2a/N), T=C/A,T'=D/B, and F(T,T')=Z_match(A,B,AT,BT')=sum f_jk T^j T'^k. Reflected variables correspond to (t^-1 T'^-1,t^-1 T^-1), exterior t^N (TT')^N. Thus normalized derivative ∂_T∂_T'/N² at T=T'=1 of the EXACT represented matched subset is the functional
 D_N F = sum_{j,k>=0} f_jk H_N(j,k),
 H_N(j,k)=N^-2[j k 1_(j+k<=N)
       + t^(N−j−k)(N−j)(N−k) 1_(j+k<N)].                (1)
Negative exponent in the reflected term never needed for retained indices. The full unselected functional gives exactly N^-2 Σ_{m>=1} t^m |p_m|² by differentiated determinant ratios and center average. Our result concerns only its selected matched part.

For the rational reference R=(1−t T)(1−t T')/[(1−t)(1−t TT')], identity
 R=1 + t/(1−t)(1−T)(1−T') Σ_{n>=0} t^n (TT')^n       (2)
holds. Its coefficient table has only diagonal and adjacent numerator entries. Under exact triangular representation all diagonal interior and adjacent entries retained/reflected with same values in original C,D variables; (N,N) gets (0,0) value after reflection, odd seam adjacent j+k=N assigned direct. Thus finite reference exactly 1+(A−C)(B−D)(1−(CD)^N)/[(1−AB)(1−CD)]. Its derivative
 D_N R = t(1−t^N)/[N²(1−t)²] = (1−e^−2a)/(4a²)+O_a(1/N).
This is the exact finite CUE Abel derivative; full physical unmatched terms not evaluated.

## 2. Uniform translation bound on projected reference derivative

For nonnegative shifts r,s let Φ_N(r,s)=D_N[R T^r T'^s]. By (2)
 Φ_N(r,s)=H_N(r,s)+ t/(1−t) Σ_{n>=0}t^n Δ_jΔ_k H_N(j,k)|_(j=r+n,k=s+n),  (3)
where forward double difference is H(j,k)−H(j+1,k)−H(j,k+1)+H(j+1,k+1). We prove
 |Φ_N(r,s)|<=C_a if r+s<N; <=C_a N if r+s=N; =0 if r+s>N,
 |Φ_N(r,s)−Φ_N(0,0)|<=C_a(1+r+s)/N if r+s<=N/2.       (4)

Bulk: if q=j+k<=N−2 use ideal H with both terms included even at total=N; at q=N−2 subtract correction described below. Direct double difference 1/N². Reflected ideal double difference is
 t^(N−j−k)/N² * [N−j−t^-1(N−j−1)] [N−k−t^-1(N−k−1)].
Each bracket bounded C_a for 0<=j,k<=N, so each bulk term O_a(N^-2), O(N) terms, prefactor t/(1−t)=O_a(N), uniform O_a(1).

Seam when r+s<N: if total q reaches N−2 then N at successive n0,n0+1, ideal q=N−2 bulk includes reflected double-endpoint at total N, but actual omits it; correction −P, where P=(j+1)(k+1)/N² (same product as (N−j−1)(N−k−1) since j+k=N−2). At next n q=N exact difference is +P, no bulk. Weighted combined correction in (3) is [t/(1−t)]t^n0(−P+t P)=−t^(n0+1)P, bounded. If total instead reaches N−1 at n0, only direct terms through increment one and reflected base survive; exact difference
  [(t−1)(j k+j+k)+t]/N²
since N−j=k+1, N−k=j+1. This is O_a(1/N), prefactor O(N) bounded. These cover all parities and r+s<N, including starts N−2,N−1. If r+s=N first q=N only, no preceding cancellation, exact Φ=H_N(r,s)/(1−t)=O(N). If >N all terms vanish. This proves uniform part (4).

For shift Lipschitz part r+s=L<=N/2, H_N(r,s)=e^−2a+O_a((L+1)/N). Compare bulk Riemann sum to limiting integral with x=n/N∈[0,1/2]. Uniformly each normalized bracket N−j−t^-1(N−j−1)=1−2a(1−x)+O_a((r+1)/N), similarly k; factor t^(N−j−k)=e^(-2a(1−2x))(1+O_a(L/N)), t^n=e^(-2a x), prefactor t/(1−t)=N/(2a)+O_a(1). Bulk upper endpoint differs from N/2 by O(L+1), so omission/shift error O_a((L+1)/N), each summand after prefactor O(1/N); smooth limiting integral Riemann error O(1/N). Limiting bulk independent of shifts:
 (2a)^-1∫_0^(1/2) e^(-2a x)[1+e^(-2a(1−2x))(1−2a(1−x))²]dx.
Even-seam correction above tends to −e^−a/4 with error O_a((L+1)/N), since n0=(N−L−2)/2, and P≈1/4 at seam up to O((L+1)/N). Odd-seam correction =−t^(n0+1)(jk+j+k)/N² + O_a(1/N), same limit/error. Thus entire Φ(r,s) has same common limit plus O_a((L+1)/N) as Φ(0,0), proving second (4) without evaluating integral separately. Seam parity exact at odd N. The exceptional shell L=N must not be ignored.

## 3. Coefficientwise light/heavy factor of actual matched error

Use previous W6 note's exact product and estimates. Write raw matched factor G_γ(T,T')=Σ_k f_{γ,k}(A,AT) f^*_{γ,k}(B,BT'), d=period. Ground magnitude ρ_γ≈Λ_γ^−1/2 exp(Cd/N²), uniform trace norm bound Cρ, Λ≥5^d and primitive stability sum Σ_{γ:d} dΛ^−1≤C. For large d, on fixed bidisk |T|,|T'|<=R0>1 (R0 sufficiently near1), marker Cauchy radius r_*/(ρ_γ R0^d) makes both |ξ A^d|||Tγ|| and |ξ(AT)^d|||Tγ|| ≤1/2, hence |f_k|≤C(ρ_γ R0^d/r_*)^k. Therefore |G_γ−1|≤Cρ_γ² R0^(2d), and subtracting the exact k=1 term, both higher k series and quadratic log error bounded Cρ_γ^4 R0^(4d), absolutely summable over all primitives if R0^4<5 and N large. Choose d0 fixed so large-d factors |G−1|≤1/2 on this full bidisk, allowing analytic logs there; sum of higher log errors uniformly bounded analytic function. For finitely many periods d<d0 do NOT log G (may vanish elsewhere on disk); use exact product of their analytic factors, uniformly bounded on bidisk since ||Tγ||≤.415^d and Cauchy marker radius 1.5 still works at R0 near1. Every G_γ(1,1)=1 exactly, higher log errors vanish there.

For d>=d0 the primitive matched weight Σ|Tr Tγ|²=1/d+ε_d, previous rigorous estimate
 |ε_d|<= C[θ^d/d+N^-1 d b_0^d+N^-2 exp(Cd/N²)], θ,b0<1.
Split ε_d=ε_d^L+η_d by clipping to heavy threshold ±C N^-2 exp(Cd/N²), all ε_d real; then |η_d| bounded by that threshold and |ε_d^L|<=C[θ^d/d+N^-1 d b0^d]. The light exponential weighted sum t^d ε_d^L(1−T^d)(1−T'^d) is uniformly bounded analytic on a fixed slightly smaller R0>1 with R0² max(θ,b0)<1. Include this, analytic higher log errors, and finite small-d exact product times exp(−sum_{d<d0} t^d/d (1−T^d)(1−T'^d)) in one light L_N(T,T'), uniformly bounded analytic on fixed bidisk >1, L_N(1,1)=1. We have exact factorization on unit bidisk:
     F=R L_N exp(E_H),
 E_H=Σ_{d>=d0} t^d η_d (1−T^d)(1−T'^d).                 (5)
No division by vanishing small-d factors, no full-circle close-offset estimate invoked.

The coefficient absolute shell masses of E_H obey h_0<=C/N, h_q<=C/N² exp(−c_a q/N) for q>=1: a shell q admits only d=q or 2d=q, from terms (T^d,T'^d,T^dT'^d); constant sum O(N^-2 Σ e^(-ad/N))=O(1/N). Hence total coefficient ℓ1 norm O(1/N). In the nonnegative majorant series h, the shell q>=1 of h^j is bounded by j(sup_{p>=1}h_p)||h||_1^(j-1), since at least one factor has positive degree; constant no issue. It follows exp(E_H)−1 has total ℓ1 O(1/N), each shell q>=1 O(1/N²), uniformly q. Light coefficients have uniformly bounded total and first degree moment, exponential shell tails by Cauchy on fixed R0>1. Multiplying L_N into exp(E_H)−1 keeps total ℓ1 O(1/N), and exceptional shell total degree N O(1/N²): positive-degree shells convolved with light total ℓ1, heavy constant O(1/N) times exponentially small light shell N.

## 4. Projected derivative bound

By linearity and (5),
 D_N F −D_N R = D_N[R(L_N−1)] + D_N[R L_N(exp(E_H)−1)].
Light error coefficient sum zero because L_N(1,1)=1. Subtract Φ_N(0,0) from its multiplier Φ_N(r,s); for total degree L<=N/2 use Lipschitz (4) and bounded first moment to give O(1/N); for >N/2 use exp coefficient tail and crude O(N) Φ bound (or 0 beyond N), same or smaller. Heavy error: degree <N multiplier O(1) × total ℓ1 O(1/N); degree N multiplier O(N) × shell O(1/N²); >N no contribution. Thus D_N F=D_N R+O_a(1/N), proving (A). All estimates uniform for fixed a in compact subinterval of (0,∞), if desired. This is a coefficient-level result, not projecting the earlier close-offset unprojected O(1/N) bound. It uses triangular direct/reflected seam cancellation and genuine W6 weight/trace class bounds. Unmatched distinct primitive interference after same representation is still unknown; do NOT infer native Abel or canonical convergence from selected matched result alone.
