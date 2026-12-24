# Exact unmatched secular-prefix Gram invariant and completion-excess slice representation

**Stable claim:** BGS-TRACE-1220

**Independently audited scoped theorem.** Literal W6 primitive determinant germ and triangular direct/reflected actual/matched representation (audited). This result is not another orbit case deletion: it identifies the actual unmarked mismatch through finite-dimensional secular PREFIX Gram matrices with a strict inertia constraint, and the exact cross-correlations at macroscopic completion degrees that must be controlled. It gives an exact per-clock slice formula and canonical kernel decomposition, not an estimate or assumed positivity. It applies to any finite unitary determinant with the stated exact primitive marker factorization.

## 1. Positive Gram structure before triangular projection

For actual D_U(z)=Σ_{j=0}^N c_j z^j, write 1/D_U(z)=Σ_{j>=0} a_j z^j as its analytic germ. Set F_p(T)=[z^p]D_U(zT)/D_U(z)=Σ_{r<=min(p,N)} c_r a_(p−r) T^r. For p>=1, F_p(1)=0 exactly. Define prefix polynomial A_p(T)=F_p(T)/(1−T), with coefficient
                 A_{p,r}=Σ_{j<=r} c_j a_(p−j)
for 0<=r<=p−1 (interpret c_j=0 for j>N). Its coefficients are zero once r>=min(p,N); set all indices outside 0..p−1 to zero. These are actual elementary/symmetric-power convolution prefixes, not arbitrary orbit phases.

Let κ=(k_γ>=0) denote a complete positive primitive marker multi-index of total period p=Σ d_γ k_γ>0. Finite count at each p. Positive primitive ratio germ gives polynomial F_κ(T)=Π P_{γ,kγ}(T^d), homogeneous clock power z^p, with F_κ(1)=0 since some k>0. Define its prefix polynomial A_κ(T)=F_κ(T)/(1−T), degree ≤p−1. Exact primitive product implies F_p=Σ_κ F_κ and hence A_p=Σ_κ A_κ. The negative side is coefficient conjugation. The unselected center ratio Z_actual and identical-primitive matched Z_match thus obey
 Z_actual−Z_match=(1−T)(1−T') Σ_{p>=1} x^p M_p(T,T'),
 M_p(r,s)=A_{p,r} conjugate(A_{p,s})−Σ_{κ:clock p}A_{κ,r} conjugate(A_{κ,s})
         =Σ_{κ≠κ':clock p} A_{κ,r} conjugate(A_{κ',s}),       (1)
with M_p(T,T')=Σ_{r,s} M_p(r,s) T^r T'^s. Every M_p is an EXACT p×p Hermitian matrix with **at most one strictly positive eigenvalue**, since A_p A_p* rank1 and second matrix PSD. In particular M_p is negative semidefinite on A_p-perpendicular, and
        ||M_p||_1 ≤ ||A_p||²+Σ_κ ||A_κ||².
No assertion that its other trace moments or entries have definite sign. This inertia is independent of primitive phases and survives arbitrary native monodromy transverse factors; it is a nontrivial algebraic constraint on the unmatched sector, not on the full form factor. It isolates distinct-primitive completion-prefix cross correlation, rather than separate orbit action gaps.

## 2. Exact triangular mixed derivative: one direct clock and three reflected completion-excess slices

Let K_un(m) be the actual unmarked minus selected triangular matched clock coefficient, as in prior audited notes. The unprojected difference (1) is passed through that exact represented projection, which is linear on monomials. For x^p T^rT'^s, direct retains r+s<=N at output m=p, derivative weight rs; reflected retains r+s<N at m=p+N−r−s, derivative weight (N−r)(N−s). Multiplication by (1−T)(1−T') is exactly a forward mixed difference on these test weights. Fix m>N, d=m−N, L=r+s. For direct portion p=m, define
 D_N(r,s)=1 if L<=N−2;
          −rs−r−s if L=N−1;
          rs if L=N;
          0 if L>N.
This follows by evaluating the four mixed-difference terms on rs·1_(L<=N). For reflected portion each shift (a,b)∈{0,1}² with sign (−1)^(a+b) requires p=d+L+a+b and L+a+b<N. Thus the exact unnormalized formula is
 K_un(m)=Σ_{r,s} D_N(r,s) M_m(r,s)
   +Σ_{L<N} (N−r)(N−s) M_(d+L)(r,s)
   −Σ_{L<N−1} [2(N−r)(N−s)−(2N−L)] M_(d+L+1)(r,s)
   +Σ_{L<N−2} (N−r−1)(N−s−1) M_(d+L+2)(r,s).             (2)
All M arrays zero outside their prefix degrees. Finite sums, real value by Hermitian symmetry and symmetric real test. This is an exact three-slice localization in completion excess p−r−s = d,d+1,d+2, plus the direct p=m covariance; reflected p<m automatically. Compare earlier renormalized wedge formula: that expression uses E=(Z_actual−Z_match)/R, whereas (2) uses raw prefix Gram M; both derive from same exact projection, no replacement of representation.

For bulk L<=N−3 all three reflected terms present. With a=N−r,b=N−s and q=d+L, combine as
 ab [M_q−2M_(q+1)+M_(q+2)](r,s)
 +(a+b)[M_(q+1)−M_(q+2)](r,s)+M_(q+2)(r,s).
Thus dependence is on second/first finite differences of the cross-correlation in completion excess, not arbitrary unmatched coefficients. Near numerator cutoff the exact missing terms are those in (2), no hand-waved seam. This describes concretely what micro/mesoscopic secular correlations are needed for the full native statistic.

## 3. Canonical integrated test: controlled bulk operator and explicit large seam

Let w be the actual canonical continuous tent-squared, support [5/4,7/4], piecewise quadratic with derivative jump only at peak, derivative Lipschitz on each smooth side and zero at support endpoints. Write w_j=w(j/N), extended by zero elsewhere. From exact monomial projection and the same mixed difference,
 V_un = N^-2 Σ_{p>=1} Σ_{r,s} H_{p,N}(r,s) M_p(r,s),
 H=Δ_rΔ_s [rs w_p 1_(L<=N)+(N−r)(N−s) w_(p+N−L) 1_(L<N)].       (3)
Only p<=7N/4 can enter (reflection clock>=p). Finite projection exact. In bulk L<=N−3, with a=N−r,b=N−s,q=p+N−L,
 H=w_p + ab[w_q−2 w_(q−1)+w_(q−2)]
       +(a+b)[w_(q−1)−w_(q−2)] + w_(q−2).
Away from the O(1) anti-diagonals whose second-difference interval crosses the cusp, this is O_w(1) uniformly (a,b<=N, second differences O(N^-2), first O(N^-1)). On cusp anti-diagonals entries O_w(N), each row has O(1) such entries. At L=N−1, direct plus reflected exactly gives
      H = (rs+N)(w_(p+1)−w_p)+w_p = O_w(N)
since (N−r)(N−s)=(r+1)(s+1)=rs+N. At L=N−2,
 H = H_bulk_extended − (N−r−1)(N−s−1) w_p;
 the same bulk formula extends there and is O_w(1) or O_w(N) on cusp. At L=N, H=rs w_p. At L>N zero.

Define explicit large seam matrix S_p supported exactly L=N and L=N−2:
       S_p(r,s)=w_p [rs 1_(L=N)−(N−r−1)(N−s−1)1_(L=N−2)].
The remaining H−S has ordinary operator norm O_w(N) uniformly p: O(1) entries on an O(N)-by-O(N) triangle, plus O(1) anti-diagonals of O(N) entries (cusp and L=N−1), bounded by row/column absolute sum. Restrict to actual p-dimensional arrays, no increase. Therefore the entire unmarked residual obeys exact decomposition
 V_un = N^-2 Σ_p Tr(M_p S_p) +(N^-2)Σ_p Tr[M_p(H−S)],
 |second term| ≤ (C_w/N) Σ_(p<=7N/4) ||M_p||_1.             (4)
Matrices symmetric so transpose pairing equals trace for Hermitian M. A sufficient, very strong condition for residual o(1) is Σ ||M_p||_1=o(N) and normalized large-seam trace sum o(1). This is NOT inferred; trace norms likely far too strong, so the useful target is the signed pairing in (3)/(4), or (2) at individual clocks. Even large ||M_p|| may cancel in these pairings. One-positive-inertia alone does not force either sign because the explicit Hankel/seam tests are indefinite. No bound on A_p or M_p at macro p from fixed-block estimates asserted.

Together with audited K_match=min(m,N)+O(1), (2)/(3) give exact observable criterion for native BGS: evaluate those macroscopic **secular prefix cross Gram** slices and their signed seam. All coefficients involve the literal spectrum/actual W6 primitive factors; no independent phase averaging or changed coupling. This is a structural invariant and exact localization of remaining action interference, not an actual proof of its smallness.


## 4. Uniform negative spectral-mass bound of actual unmatched prefix covariance

Let J_p^match=Σ_κ A_κ A_κ* PSD be the matched prefix Gram in (1). A genuine bound follows from the audited W6 matched light/heavy factorization in the direct compact plateau theorem: for every fixed B, all 1<=p<=BN,
                 Tr J_p^match <= C_B (p+1),
                 Tr (M_p)_- <= C_B (p+1).                    (5)
The positive eigenvalue (if present) is not bounded here except by ||A_p||². This limits all negative directions collectively, not just their number.

Proof. Put d_s=(1−T)(1−T'), J_match=(Z_match−1)/d_s=Σ_p x^p J_p^match(T,T'), J_R=(R−1)/d_s=x/[(1−x)(1−xTT')]. The ideal coefficient of J_R is identity on 0<=r,s<p, trace p. Write matched factor Z_match=R L exp H with the audited uniformly analytic light L, heavy H=Σ η_d x^d (1−T^d)(1−T'^d), |η_d|<=C_B/N² through d<=BN. Let F=L exp H−1. Throughout truncate x-degree at BN; total coefficient absolute norms of L,F and exp H are O_B(1) by fixed analytic radius and heavy ℓ1 O(1/N). Exact
                  J_match=J_R+F/d_s+J_R F.
At fixed p, diagonal absolute sum of J_R F <= p||F||_1=O_B(p), since J_R contributes one diagonal 0<=r=s<p−a at each x-degree p−a and convolution only diagonal shift of F hits diagonal.
For F/d_s split (L−1)/d_s ·exp H plus (exp H−1)/d_s. Both one-source margins of L−1 vanish, so its divided quotient is uniformly analytic on slightly smaller fixed tridisk (integrate mixed derivative along segments from 1 to T and 1 to T', bounded by Cauchy on larger radius). First factor thus has total coefficient norm O_B(1). For second factor use exact
 (exp H−1)/d_s = (H/d_s) Σ_(k>=1) H^(k−1)/k!,
 H/d_s=Σ_d η_d x^d(Σ_(r=0)^(d−1) T^r)(Σ_(s=0)^(d−1) T'^s).
At every fixed x-degree d<=BN and every integer offset l=r−s, absolute coefficient sum of H/d_s on that offset <=d |η_d|<=C_B/N. Multiplication by G=Σ H^(k−1)/k! (truncated total ℓ1 O(1)) bounds the diagonal absolute sum at fixed p by C_B/N: sum over coefficient G_(b,u,v) and use offset v−u in H/d_s at degree p−b. Hence F/d_s diagonal sum is O_B(1). This proves Tr J_p^match<=C_B(p+1), using its PSD Gram origin for nonnegative trace. For spectral negative projection P_- of M_p=A_p A_p*−J_p^match, Tr(M_p)_-=−Tr(P_- M_p)<=Tr(P_- J_p^match)<=Tr J_p^match. Coupled with the at-most-one-positive-direction invariant, this is actual quantitative negative-mass control. It does NOT make H_p in (3) positive, nor bound the sole possible positive eigenvalue; no full V estimate.

In fact (5) strengthens to **uniform ordinary operator norm** ||J_p^match||op<=C_B for p<=BN. View polynomial coefficient arrays at fixed p as matrices on nonnegative numerator indices extended by zero. Multiplication by a monomial x^a T^r T'^s shifts row and column indices by r,s independently, each an isometric embedding (or restriction after finite truncation); it never increases operator norm. Since [x^p]J_R is I_p, the convolution J_R F at any p has operator norm <=||F||_1=O_B(1), instead of its trace bound p||F||. Light divided quotient times expH has bounded total absolute coefficient norm, hence bounded matrix operator norm at each p. Each x-degree d matrix of H/d_s in previous proof is the rank-one d×d all-ones block times η_d, operator norm d|η_d|<=C_B/N. Convolution with G of total coefficient norm O(1) thus gives operator norm O_B(1/N) at any p. These exact bounds yield ||J_p^match||op<=C_B; in particular M_p=A_p A_p*−J_p^match >=−C_B I_p. Every negative eigenvalue of M_p is uniformly bounded individually, at most one positive eigenvalue unbounded by this argument. Trace bound (5) also follows by rank p. The test H_p remains indefinite and uncontrolled positive eigenvector, so no full statistical upper/lower bound follows from this invariant alone.

## 5. Toeplitz matched prefix bulk: a necessary extensive negative unmatched sector

The preceding upper negative-mass bound can be complemented by a **uniform trace-norm Toeplitz comparison with a strictly positive symbol**, giving a genuine obstruction to any absolute-matrix-smallness approach. Use the same light factor L_N of the audited matched tridisk factorization, and define
     ell_N(theta)=L_N(1,e^(i theta),e^(-i theta)).
Then there exist fixed 0<c<C such that c<=ell_N(theta)<=C uniformly N large and theta. Indeed finite small-period unlogged matched factors G on these real-conjugate arguments equal sums of squared absolute P coefficients, ≥1; bounded above by prior fixed-radius estimate. All remaining light exponents are real there: logs of positive G on large periods (principal branch near1), subtraction of their real first terms, real clipped weight errors times |1−e^(id theta)|², and finite real R reference correction. Their absolute sums uniformly bounded by the fixed analytic light construction. Thus product of finite positive factors times exponential of bounded real exponent supplies the asserted uniform positive lower and upper. No full Z_match convergence at x=1 used: only its independently isolated analytic light factor. Write l_(a,u,v) its coefficients, exponentially summable and supported u,v<=a. Let T_p(ell_N) on ranks 0..p−1 be Toeplitz matrix with entry Σ_(a,u−v=r−s) l_(a,u,v), Fourier coefficient of ell_N. Standard Fourier quadratic form gives c I<=T_p<=C I exactly.

For each fixed B and all 1<=p<=BN,
               ||J_p^match−T_p(ell_N)||_1 <= C_B .           (6)
Proof: J_match=J_R L exp H+(L exp H−1)/d_s, as in §4. For J_R L at degree p, one light monomial x^a T^u T'^v (u,v<=a) contributes a partial offset diagonal of length max(p−a,0) in p×p arrays, row u+i,column v+i, 0<=i<p−a, whenever a<p. These indices all within 0..p−1 and are a subset of full Toeplitz offset diagonal length max(p−|u−v|,0). If a<p, the missing rank is a−|u−v|<=a; if a>=p, no partial diagonal and full rank<=p<=a. The difference is partial isometry of precisely that missing rank (same matrix unit offsets), so its trace norm <=a. Summing |l_(a,u,v)| a gives uniform O(1), by fixed tridisk coefficient decay. This proves trace-norm comparison for light J_R L alone, no boundary regularity or asymptotic p needed.

The heavy extra term J_R L(exp H−1) has operator norm O_B(1/N) at each p, since each shifted identity has norm≤1 and total truncated extra coefficient ℓ1 O_B(1/N). Its rank≤p<=BN gives trace norm O_B(1). The divided quotient (L exp H−1)/d_s splits into analytic light quotient times exp H, with total coefficient ℓ1 O_B(1) (hence matrix trace norm O_B(1) at each p by triangle over matrix units), and heavy quotient H/d_s times exp-tail series, with coefficient matrix operator norm O_B(1/N) from the preceding rank-one d|η_d| estimate, thus trace norm O_B(1). This proves (6).

Consequences: by a direct Ky Fan/projection argument at most 2C_B/c eigenvalues of J_p^match can be below c/2: if P_bad projects onto that eigenspace, Tr[P_bad(T_p−J_p^match)]≥(c/2)rank P_bad but ≤trace norm in (6). Hence J_p^match has at least p−O_B(1) eigenvalues ≥c/2. Intersect their spectral span with A_p-perpendicular (losing at most one dimension), on which M_p=A_pA_p*−J_p^match has quadratic form ≤−c/2. Minmax proves M_p has at least p−O_B(1) eigenvalues ≤−c/2. Together with §§1,4, all but a bounded number of its directions are necessarily uniformly negative, at most one possible positive eigenvalue, and all negative eigenvalues bounded below by −C_B. In particular
               ||M_p||_1 >= (c/2)(p−O_B(1)).
This is a rigorous **impossibility of absolute smallness of the full unmatched prefix Gram** at macroscopic degree p. It is not evidence of failure of BGS: the actual canonical observable is the indefinite signed triangular kernel (2)/(3), so extensive negative Gram mass and at most one positive direction may cancel in that particular pairing. The necessary target is structured cancellation between Toeplitz matched background and the actual rank-one prefix aggregate in completion-excess/seam slices, not uniform trace-norm decay of all unmatched coefficient arrays. No total canonical estimate derived.

## 6. Limiting Toeplitz distribution and a strictly nonconstant native symbol

The positive Toeplitz symbol of §5 has a uniform limit ell_infty(theta), and for every sequence p=p_N→infty with p<=BN, every continuous function f on a compact interval containing the uniform spectra satisfies
 p^-1 Tr f(J_p^match) → (2pi)^-1 ∫ f(ell_infty(theta)) dtheta.    (7)
Indeed for fixed polynomial f, the trace-norm comparison (6) and uniform operator bounds give |Tr f(J_p)−Tr f(T_p)|=O_{B,f}(1) by telescoping products and trace ideal. For a monomial f of degree k, expand Tr T_p^k as sum over Fourier increments n_1,...,n_k with sum zero. The number of allowed starting indices differs from p by at most the sum |n_i| (range of cumulative increments capped at p); exponential coefficient decay of the fixed analytic annulus symbol yields O_k(1) error from p times full convolution zero coefficient, which is p∫ell_N^k/(2pi). Constants uniform N. Then divide by p and use uniform polynomial approximation for continuous f. This proves spectral distribution with ell_N until symbol convergence below.

For fixed classical primitive gamma its phase-free monodromy lambda^-d/2 product K_h converges in trace norm as N→infty to corresponding quadratic Gaussian product: actual GC §4.2, mathematics/spectral_research/proofs/research_continuation_2026_10_20/gaussian_cocycle_and_modulus.md, proves uniform trace-norm K_h→K_0. Its outside physical winding/Maslov phase depends on N but cancels exactly from G_gamma since P_{gamma,k} homogeneous of degree k in monodromy. Continuity of Fredholm determinants in trace norm and uniform small-marker radii thus give fixed-primitive G convergence on fixed smaller tridisk; every finite-period sum converges. The light/heavy split heavy coefficient tends zero at each fixed d; all large-period light correction sums controlled by the same uniform exp-decay majorants as in matched factorization (and finite small products converge). Therefore L_N→L_infty uniformly on a fixed sufficiently smaller tridisk, and ell_N→ell_infty uniformly. Positivity lower/upper from §5 persist. This completes (7), without assuming U_N eigenphase statistics.

**Nonconstant limiting symbol in the literal map.** We can in fact show ell_infty(0)=1 and log ell_infty''(0)<0 (second derivative in theta), by a direct tiny-kick classical trace argument. For each primitive d, the derivative of its local polynomial with respect to Y at 1 is P'_{gamma,k}(1)=−Tr T_gamma^k for k>=1: differentiate the Fredholm ratio at Y=1, obtaining −Tr[xi T_gamma/(I−xi T_gamma)]. In the phase-free Gaussian limit, GC §§9.1–9.4 gives for every repeat m=dk
                  |Tr T_gamma,0^k|²=1/|det(I−DF^m(x_gamma))|.
Thus the coefficient of theta² in log ell_infty is exactly
                    Σ_(m>=1)(D_m^0−m),                         (8)
where D_m^0=Σ_(d|m) d² Σ_(gamma:d)|Tr T_gamma,0^(m/d)|² is the full same-geometric Gaussian repeat weight. To justify differentiation: in the light construction large-period log errors uniformly exponentially summable in a fixed complex theta strip, as are light ε_d, and finite small-period factors analytic there. Each local matched log θ² coefficient is d²Σ_{k>=1}|Tr T_gamma,0^k|² since T=e^(i theta), T'=barT; its k=1 part was subtracted and replaced by 1/d in the reference, while for all fixed d heavy clipping vanishes in limit. The remaining repeated part is absolutely summable by primitive stability and exponential extra factor for k>=2. The reference subtraction contributes d²/d=d. This gives (8) with absolutely convergent sum, also verified by following trace/deficit estimate. ell_infty(0)=1 is exact source margin.

Write A_m^flat=Σ_{x:F^m x=x}1/|det(I−DF^m(x))|. Then
 D_m^0=m A_m^flat−I_m,   I_m=Σ_{x:F^m x=x}(m−leastperiod(x))/|det(I−DF^m(x))|>=0.
(The original note's inverse classical convention gives same fixed points and determinant absolute value, since symplectic.) Imprimitive stability gives I_m exponentially decaying: for proper d|m, d<=m/2, weight <=C Λ_gamma^(-m/d), count d rooted points, hence total <=C m Σ_(d proper)|d Σ_(gamma:d)Λ_gamma^-1| 5^{−(m−d)}<=C m²5^(-m/2), using the audited primitive stability sum. At m=2, at least one fixed point persists from the bare hyperbolic toral map by structural stability (indeed four). Literal DF norm<10 from fixed L norm<7 and tiny flow derivative bound, so its contribution to I_2≥1/(1+10²)²>9·10^-5.

We bound the possibly signed flat-trace correction uniformly. Use audited anisotropic ℓ1_w Koopman from mathematics/fixed-map/native_all_fixed_powers_every_chord_regularity.md §1. It is G=L Phi, conjugate to actual F, with T on zero-mean weighted Fourier modes and T0 bare. In normalized weighted coordinate basis their difference has column absolute norm bounded, for s=|u|_1>=1, by 2pi·10^9 τ s exp(−.0002 s) from the explicit strip contour/delta/lattice-sum bound there. Summing 4s labels per s gives a nuclear representation of T−T0 with rank-one norm sum <=10^24 τ (coarse bound Σ4s²e^(-.0002s)<10^13). Both ordinary weighted operator norms <=q=e^(−.0003)+10^-66<1−.0002. Telescoping T^m−T0^m yields nuclear norm <=m q^(m−1)10^24 τ. To see the absolute diagonal sum bound without invoking abstract Banach trace, each rank-one column decomposition term after left/right factors has sum of absolute diagonal entries <=product of ℓ1 vector norm and ℓ∞ functional norm, hence <=q^(m−1) times that term's original norm; sum. T0^m has zero diagonal on every nonzero Fourier mode (hyperbolicity no fixed nonzero lattice vectors). Thus the actual Fourier diagonal sum over nonzero u obeys that same bound. Diagonal entries independent of weighted scaling; they equal ∫ e(u·(G^m(x)−x)) dx. Add scalar Fourier u=0 contribution 1. Heat-kernel Fourier regularization e^(−epsilon |u|²) and absolute diagonal convergence recover exact flat trace A_m^flat: positive torus heat approximate identity composed with G^m(x)−x; finitely many nondegenerate zeros (Anosov), local inverse change of variables gives determinant reciprocal at each, outside their neighborhoods heat tends uniformly to zero. G and F smoothly conjugate, so fixed-point determinant sums equal. This proves
 |A_m^flat−1|<=m q^(m−1)10^24 τ,
 Σ_m m |A_m^flat−1| <=10^24 τ (1+q)/(1−q)^3 <3·10^−45.
With τ=10^−80 this cannot compensate even the single fixed-point deficit I_2. All I_m>=0. Hence the absolutely convergent (8) is strictly negative, indeed <−9·10^−5+3·10^−45. So log ell_infty''(0)<0 and ell_infty is nonconstant. No assumption on eigenphase equidistribution of actual U. This proves a genuine nontrivial classical symbol for the matched PREFIX covariance and, together with §5, a nonconstant negative bulk for unmatched prefix matrices up to one positive rank (and trace-norm O(1) ordinary boundary). It still does NOT give sign of triangular clock functional, which pairs an indefinite kernel with correlated rank-one/seam contributions. No full canonical bound.
