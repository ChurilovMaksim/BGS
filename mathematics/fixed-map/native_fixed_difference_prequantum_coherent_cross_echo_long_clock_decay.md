# Actual fixed-difference-level coherent cross echo: prequantum section limit and all-long-clock mean-square decay

**Result and scope.** Fix an even integer K>0. Let N>M=N−K run through original positive odd coprime levels tending to infinity. Use the actual U_N,U_M at the literal fixed kick and the critical positive Gaussian relative mark rho_N of aperture gamma_min=π K/(2NM), normalized to trace one, from the independently audited exact positive Gaussian relative Weyl source SHA751d94876f99a5f2d421701659cd1f9fad9c39b139d8d371370693b869764274. Also allow its exact microscopic Weyl-uniformization rho_N^u (same source §6), with exactly uniform spectral marginals. Put Q_N=U_N tensor conjugate U_M and, for either state, C_N(m)=Tr(rho_N Q_N^m) at integer clocks. We prove that every shrinking angular interval carries vanishing mass in the actual difference-angle probability of either state, uniformly in its center. In particular for every sequence of positive integers T_N→∞,

sup_(A in Z) (1/T_N) sum_(m=A+1)^(A+T_N) |C_N(m)|² → 0.      (1)

This includes all linear Heisenberg bands, and bounded signed clock-weighted averages of C_N likewise tend to zero by Cauchy--Schwarz. This is not a pointwise trace bound at an arbitrary long clock; no propagation approximation at a linear time has been used. It is an actual all-long mean-square coherent cross-echo estimate derived from a fixed-difference prequantum limit and its absence of eigen-sections. The exact uniform-marginal state couples the original eigenangles, and disperses angular differences rather than claiming angular proximity. Neither state is the unmarked same-level pair or its canonical J₂ sector. No same-level BGS/Sine₂ claim is made.

## 1. Dense smooth section space and original rectangular sampling

Use signed ordinary Weyls of the exact signed difference-level coproduct SHA97c4e97d4dd7c8bd73b03f78105aca2b7c1117c684bab9a397dfef99516d8e68. The geometric position indices of the actual positive sources are j∈{0,...,N−1}, k∈{0,...,M−1}. In source tensor coordinates the conjugation on the second Hilbert space is entrywise ordinary complex conjugation. In this section d is the *integer position-index difference*, not a Weyl label.

Define the Hilbert space of functions f(q,d), q∈R, d∈Z, with twist f(q+1,d+K)=f(q,d) and squared norm ∫_0^1 sum_d |f(q,d)|² dq. Its dense smooth domain consists of f smooth in q, uniformly rapidly decreasing in |d| on q∈[0,1] with every q derivative, and satisfying the twist with all derivatives. Equivalently under the isometric Fourier representation

F(q,p)=sum_(d in Z) f(q,d) e(dp), e(u)=exp(2πiu),

the domain is smooth sections with F(q,p+1)=F(q,p) and F(q+1,p)=e(Kp)F(q,p). This is the degree-K nontrivial Hermitian line bundle on the torus in its explicit gauge. We use its smooth unitary connection

∇=differential − 2π i K q dp.                                 (2)

The Fourier series of smooth sections and their derivatives have rapid decay; in the opposite direction rapid f gives the smooth section. Smooth sections are dense by local smooth approximation with partition of unity, or by Fourier approximation on gauge charts.

Define the actual source vector by
(R_N f)(j,k) = N^(-1/2) sum_(d≡j−k mod M) f(j/N,d).           (3)

The twist and N−M=K ensure the expression is periodic under j→j+N (change d→d+K modulo M), and under k→k+M. No artificial boundary twist of the original quantum sources is being imposed.

For smooth f,g, summing over k gives exactly
<R_N g,R_N f> = N^(-1) sum_(j=0)^(N−1) sum_(d≡d' mod M) conjugate(g(j/N,d)) f(j/N,d').
The terms d=d' give the ordinary Riemann sum for <g,f>; the aliases d≠d' have at least one |d|≥M/2 or |d'|≥M/2, so the sum of their absolute values is O_A(M^(1−A)) by rapid decay for arbitrary fixed A>1. The Riemann error is O(N^−1) by the uniform q derivative of the absolutely summed product. In particular
<R_N g,R_N f> = <g,f> + O(N^−1),                              (4)
uniform on bounded sets of sufficiently many smooth seminorms, and ||R_N f|| is uniformly bounded in terms of such seminorms. More explicitly one may bound it by C max_(q in [0,1],d) (1+|d|)^2 |f(q,d)|. Fixed K is essential for all constants in this proof.

## 2. Strong finite-to-prequantum consistency of the actual fixed kick

Use W_s(u,l) at a positive or negative signed level s as in the exact coproduct, with geometric shift l/s and ordinary half phase. Let g_(u,l) be the original finite corrected real-symbol Fourier coefficients. The exact physical tensor kick on the source pair is exp(i tau H_N), with
H_N = N A_N tensor I − M I tensor conjugate A_M
    = sum_(u,l) g_(u,l) [N W_N(u,l) tensor I − M I tensor W_(-M)(u,l)].
Here conjugate A_M=sum g_(u,l) W_(-M)(u,l) since the symbol is real. In the following formulas u,l are the Weyl labels and d is still the index difference.

The two exact sampled actions under (3) are
(W_N(u,l) tensor I) R_N f = R_N[e(u(q+l/(2N))) f(q+l/N,d+l)],
(I tensor W_(-M)(u,l)) R_N f = R_N[e(u(q+(Kq−d−l/2)/M)) f(q,d+l)].
In the second formula k/M may be replaced by (Nq−d)/M since the residue differs by an integer, and the modulation label is integral. Both output functions respect the twist. The first shift through the q boundary uses precisely f(q+1,d+K)=f(q,d). Thus these are equalities, not approximations.

Expanding the first phase and q shift to first order, and the second phase to first order, reveals a finite limiting differential operator H_K on smooth sections:
(H_K f)(q,d) = sum_(u,l) g_(u,l)e(uq)
  [K f(q,d+l)+l ∂_q f(q,d+l)+2π i u(d+l−Kq) f(q,d+l)].       (5)
For each fixed finite label, Taylor's theorem on the real arguments bounds the residual after multiplication by N or M by O(N^−1) times finitely many q derivatives and polynomial weights in |d| of degree at most two. The first Taylor takes place across only a bounded q extension and uses the twist; the phase derivative bounds hold for every integer d (no bounded-d restriction). The finite Fourier sum and uniform sampling norm just proved therefore give
||H_N R_N f−R_N H_K f|| ≤ C_K N^−1 ||F||_(C^s)                (6)
for some fixed sufficiently large s, where a C^s norm in finite line-bundle gauge charts controls the needed weighted Fourier seminorms.

In the Fourier section gauge above, write g_*(q,p)=sum g_(u,l) e(uq−lp), the reflected original real symbol. The shift d+l gives e(−lp), the d+l factor gives ∂_p/(2π i), and (5) becomes
i H_K F = X F + i K(g_*−q ∂_q g_*)F = ∇_X F+iK g_* F,
X=(-∂_p g_*, ∂_q g_*)/(2π).
This is a globally defined first-order operator on the section bundle. Its smooth evolution P_t is weighted pullback by the flow h_t of X, with unit-modulus phase from the displayed scalar. This evolution descends through the twist (or follows from the global connection expression) and is unitary on L² because h_t preserves area. It preserves the connection: in the gauge (2) put A=−2π i K q dp. Then
Lie_X A = iK( (∂_p g_*) dp − q differential(∂_q g_*))
         = differential[iK(g_*−q ∂_q g_*)].
Thus differentiating the pullback of A and the logarithmic phase yields the equality of connections; equivalently the propagated parallel transport along a curve equals parallel transport along its image, conjugated by the fibre maps. All statements for P_t follow from the explicit smooth flow, not an asserted domain of a self-adjoint unbounded generator.

For fixed |t|≤tau the P_t action is bounded on every fixed smooth norm. Differentiate e^(i(t−u)H_N) R_N P_u f along the smooth path; by (6) and unitarity, integration gives
||e^(it H_N) R_N f−R_N P_t f|| ≤ C_K N^−1 ||F||_(C^s).        (7)
This is a strong approximation in the full original pair Hilbert norm.

## 3. Bare metaplectic: exact finite word and strong limit of its elementary factors

For odd n define elementary finite unitaries
(C_n(c)v)(j)=e(c j²/(2n))v(j), c even;
(F_n v)(j)=n^(-1/2) sum_y e(jy/n)v(y).
Their Weyl conjugations on ordered modulation/plus-shift labels (u,l) are exact (direct substitution):
C_n(c): (u,l)→(u−c l,l),  F_n: (u,l)→(−l,u).
The even c ensures periodic chirps with the ordinary half phase. For the actual bare M_n, the exact metaplectic covariance of its ordinary plane comb (odd trace source in dependencies) gives label transformation
S=[[3,2],[4,3]].
Equivalently the physical L=[[3,−4],[−2,3]] acts on the plane translation (−l,u), giving (−(4u+3l),3u+2l). The ordinary sign is retained because L is identity modulo two. In terms of U(b)=[[1,b],[0,1]], V(c)=[[1,0],[c,1]], one has
S=−V(2) U(−2) V(2).
Thus the exact finite word
D_n = F_n² [F_n C_n(2) F_n^(-1)] C_n(2) [F_n C_n(2) F_n^(-1)]
has the same covariance as M_n. The ordinary Weyls span the full n×n matrix algebra, so M_n=eta_n D_n for a scalar |eta_n|=1. This is sufficient: the results (1) and shrinking-arc nonconcentration are invariant under rotating the actual difference-angle probability by the exact relative scalar eta_N conjugate eta_M. No physical phase is changed or averaged, and we need not identify this scalar explicitly.

The paired even chirp action on R_N f multiplies its lift by
e(c [Nq²−(Nq−d)²/M]/2).
Periodicity is exact for each input lift because c is even. This tends to e(c(qd−Kq²/2)) with phase error bounded by C_K N^−1(1+|d|²) on q∈[0,1]. Consequently the corresponding norm error is O_K(N^−1) on sufficiently many smooth seminorms. In Fourier p its limit is the unitary pullback
(C_K(c)F)(q,p)=e(−cK q²/2)F(q,p+cq).                         (8)

For the paired positive Fourier transform use the source lifts j_M=j−d, j'_M=j'−d'. The finite scalar product with sampled g is exactly
1/(N sqrt(NM)) sum_(j,j'=0)^(N−1) sum_(d,d' in Z)
  conjugate(g(q,d)) f(q',d') e(jj'/N−(j−d)(j'−d')/M),
q=j/N,q'=j'/N.
The lifts are legitimate because the source Fourier phase is periodic in both integer positions. The exponent equals
−(N/M)K q q' +(N/M)(q d'+q' d)−d d'/M,
differing from −K q q'+q d'+q'd by O_K((1+|d|)(1+|d'|)/N). Absolute summed errors are O(N^−1) by rapid decay, and the resulting two-variable Riemann sum has O(N^−1) error by the first q,q' derivatives, still absolutely summed. The prefactor relative to N^-2 is sqrt(N/M)=1+O_K(N^−1). Hence the limiting section transform is
(F_K f)(q,d)=∫_0^1 sum_(d' in Z) e(−Kqq'+qd'+q'd) f(q',d')dq'.
Taking Fourier in d (or the elementary periodic Fourier coefficient formula) gives exactly
(F_K F)(q,p)=e(Kqp) F(−p,q).                                  (9)
The quasi-periodic boundary phases agree: q→q+1 yields e(Kp), and p→p+1 cancels its extra factor by the twist. This is a smooth-section unitary. By (4), the finite unitarity and the just computed matrix elements with g=F_K f, we obtain
||(F_N tensor conjugate F_M)R_N f−R_N F_K f||² = O_K(N^−1)||F||_(C^s)^2.
Thus the norm error is O_K(N^−1/2), also for its inverse by unitarity applied to F_K^−1 f. For some sufficiently large fixed s all these estimates hold with C^s norms: Fourier decay of the q derivatives to any selected finite polynomial weight follows by finitely many extra p derivatives on the compact charts, and (8),(9) act boundedly on every fixed smooth norm.

The limiting bare word is B_K built from (8),(9) in the same order as D_n. Its base pullback is L: its action on e(uq−lp) is dictated by the computed label transformation S, yielding q'=3q−4p,p'=−2q+3p. Each factor preserves the connection (2). For the chirp, h(q,p)=(q,p+cq), h*A−A=−2π i K c q dq is precisely the logarithmic derivative of its scalar in (8). For the Fourier, h(q,p)=(−p,q), h*A−A=2π i K(p dq+q dp), again the logarithmic derivative of its scalar in (9). Inverse factors preserve it as well.

Let P=P_tau B_K be the resulting limiting unitary on sections. Its base pullback is L∘h_tau. With the reflection (q,p)→(q,−p), L is the conjugate of physical L^−1 and h_tau is the conjugate of the reverse physical Hamiltonian flow. Thus the base is the reflected inverse of the actual physical map F=C_tau L (as in the repository's corrected prequantum source). In particular it is area preserving, C^∞, Anosov and ergodic by the actual literal tiny-perturbation hyperbolicity and classical Anosov theorem. Alternatively L∘h_tau itself is the explicitly C^1-small area-preserving perturbation of L, with the same derivative bounds. No separate random or dynamical ensemble is used.

Writing chi_N=eta_N conjugate eta_M, combining the finite word and (7) gives the strong one-step estimate on smooth sections
||Q_N R_N f−chi_N R_N P f|| ≤ C_K N^−1/2 ||F||_(C^s).
By unitarity, telescoping yields, for every integer m,
||Q_N^m R_N f−chi_N^m R_N P^m f|| ≤ C_K N^−1/2 b_K^|m| ||F||_(C^s)    (10)
for some constant b_K>1. Indeed P and its inverse are fixed smooth weighted composition maps bounded on a fixed C^s norm; sum the geometric bound of successive substituted smooth test sections, and for negative m use the same one-step inverse estimate. This gives a quantitative logarithmic-time corridor with O(N^−c) error for sufficiently small |m|/log N. It is deliberately NOT used to approximate linear-time propagation.

## 4. Critical rank-K Gaussian states and exact uniformization in the section limit

For the critical gamma_min, the previously proved explicit coherent vectors in relative CRT coordinates j_rel=M j−N k mod NM are (write D=NM)
v_rho(j_rel)=sum_(x≡j_rel(D),x≡rho(K)) exp(−π x²/(KD)).
In original source coordinates, x=N(d−Kq), where d≡j−k modM and q=j/N; varying such d gives every lift once. Its rho congruence is N d≡rho modK. Since gcd(N,K)=1, relabel r=N^-1 rho modK. The exact resulting vector is
v_rho = sqrt(N) R_N f_(r,beta_N), beta_N=N/M,
f_(r,beta)(q,d)=1_(d≡r modK) exp(−π beta (d−Kq)^2/K).
At beta_N→1 these converge in every fixed smooth section seminorm at rate O_K(N^−1) to f_r=f_(r,1). The K limiting vectors are mutually orthogonal by the disjoint residue classes. Their common norm squared is 1/sqrt(2K), as the intervals [d−K,d] for d≡r partition the real line and the Gaussian integral gives K^-1 ∫ exp(−2π x²/K)dx. Denote the unit vectors by fhat_r.

The critical trace-one mark is exactly the mixture of the unnormalized v_rho outer products divided by the sum of their squared norms (the common scalar cancels). Thus (4),(10) give, for every fixed m,
chi_N^(-m) C_N(m) → (1/K) sum_r <fhat_r,P^m fhat_r>.          (11)
The comparison has error O_K(N^−1/2 B^|m|) for some B>1 by the same smooth norm estimates, with constants fixed on this finite Gaussian family.

For the exact uniformized state from the Gaussian source, let T_w=W_N(k,l) tensor conjugate W_M(k,l), w=(k,l). With q,d as in (3), a further exact sampled identity is
T_w R_N f = R_N[e((k/M)(d−Kq−K l/(2N))) f(q+l/N,d)].
Both geometric shifts are +l, so d remains fixed in common lifts, and the correct twist handles all wraps. The phase follows by subtracting q_M+l/(2M) from q+l/(2N), with q_M=(Nq−d)/M modulo one. If s=k/N,t=l/N vary in a fixed compact set, the limiting unitary on sections is
(T_(s,t)^∞ f)(q,d)=e(s(d−Kq−Kt/2)) f(q+t,d),
or in Fourier gauge e(−K s(q+t/2)) F(q+t,p+s).
For such compact s,t the sampled norm error is O_K(N^−1) uniformly on bounded smooth seminorms: k/M=(N/M)s differs from s by O_K(N^−1), with phase error O((1+|d|)/N); the shift is exactly t, and all twists remain exact. The family of limiting sections from the f_r is smooth with uniformly bounded seminorms on that compact parameter set.

The finite uniformization w=a−a'+b−b', from independent uniform integer source N and M label squares, has w/N supported in a fixed compact box, and its deterministic mixing measure converges by Riemann sums to a probability nu on R², the law of the sum of two independent differences of uniform unit-square points (M/N→1). This is precisely the finite convex state mixture specified in the earlier source, NOT extra randomness in either Q or origin. Applying (10) to the just bounded smooth family, and then the Riemann sum limit, gives for the uniformized state in place of (11)
chi_N^(-m) C_N^u(m) → (1/K) sum_r ∫ <T_(s,t)^∞ fhat_r,P^m T_(s,t)^∞ fhat_r> dnu(s,t).
Each fixed-clock passage is justified uniformly on the compact parameter family, and hence also the Gaussian normalization. The limiting right side is a probability spectral measure of P averaged over unit sections. No pointwise linear-time echo approximation is used.

## 5. The prequantum unitary has no L² eigen-sections at nonzero degree

We give the elementary connection-holonomy version of the Hopf/Lusin argument; it avoids invoking any unproved Ruelle resonance gap on L². The classical inputs are the absolute continuity and local product structure of stable/unstable foliations of a C² area-preserving Anosov diffeomorphism and its ergodicity (Anosov--Sinai, primary locator below). We apply them only to the actual base above.

Write P as a unitary fibre pullback R_x from the fibre at h(x) to the fibre at x, covering its area-preserving Anosov base h, with the connection covariance proved above. Suppose Ps=lambda s for a nonzero L² section s. Necessarily |lambda|=1. Its norm is base invariant; ergodicity makes |s| constant almost everywhere, so normalize |s|=1. Let C be a compact Lusin set of volume >1/2 on which s is continuous as a section. Choose a full-volume set G on which the eigen-relation holds for all forward and backward iterates, |s|=1, and both forward and backward visit frequencies of C equal vol(C) (Birkhoff).

If x,y∈G lie on the same local stable leaf, let c be the stable leaf arc joining them. There are infinitely many common forward iterates h^m x,h^m y both in C because each orbit visits C with frequency >1/2. Their image arc h^m c has length tending exponentially to zero. On these common visits the continuous section values differ, after parallel transport along h^m c, by a norm tending to zero. But the connection covariance of the fibre maps and the eigen-relation at both ends imply that this norm equals exactly ||s(y)−P_c s(x)||, where P_c is connection parallel transport along c: the two factors lambda^m are common unit scalars and the fibre maps are isometries. Thus s(y)=P_c s(x) for all such points of G. The same relation on every local unstable leaf follows by negative iterates and the same Lusin set. This uses actual connection preservation, not an assumed regularity of s.

On a local stable/unstable product rectangle, volume has the measure class of the product of the two plaque-coordinate measures, by absolute continuity of both foliations. Use coordinates (u,v) with the u-constant plaques stable. Since G has full volume, fix u0 such that (u0,v)∈G for almost every v and choose v0 with x0=(u0,v0)∈G. For almost every y=(u,v) the intermediate (u0,v) is also in G. The stable-then-unstable holonomy product from x0 through (u0,v) to y then equals s(y). This product, applied to the fixed value s(x0), defines a continuous nowhere-zero section on the entire product rectangle: local leaf plaques and their tangents vary continuously, and ordinary parallel transport along these local arcs depends continuously on them. On the full-measure set just described it agrees with s. Such continuous representatives on overlapping rectangles must coincide everywhere since they agree almost everywhere and volume has full support. They therefore give a global continuous nowhere-zero section of the degree-K bundle.

This is impossible for K≠0 directly from its explicit twist. In the Fourier gauge such a section defines a continuous unit-circle-valued F on the unit square with p-periodic boundary and F(1,p)=e(Kp)F(0,p). By homotopy in q, the winding numbers of p↦F(0,p) and p↦F(1,p) must be equal, whereas the twist increases the winding by K. Contradiction. Consequently P has no eigenvectors at any point of the unit circle. By the unitary spectral theorem, its spectral measure on every vector has no atoms (an atom would be the spectral projection to an eigenvalue). The finite mixture and the compact-parameter probability mixture in §4 therefore also have atomless limiting measures.

## 6. From a fixed-clock atomless limit to the true all-long-clock estimate

For the actual mark, let mu_N be the probability measure of eigenphase differences of Q_N weighted by rho_N (or rho_N^u). Its integer Fourier coefficients are precisely C_N(m). The phase-rotated measures with coefficients chi_N^(-m) C_N(m) converge weakly by (11) and its uniformized analogue, since trigonometric polynomials are dense in the continuous circle functions. Their limiting probability mu is atomless by §5. It follows that for any epsilon_N→0,
sup_theta mu_N({angle distance to theta <= epsilon_N}) →0.     (12)
Indeed if not, along a subsequence choose centers for the rotated measures converging to some theta_*. For any fixed delta>0 the shrinking arcs eventually lie inside the fixed closed delta arc about theta_*; weak convergence bounds their limsup mass by that fixed arc's mu mass. As delta↓0 this tends to zero by the lack of atoms. Scalar rotations do not change the supremum or the conclusion.

For an arbitrary starting integer A and positive length T, the exact positive probability spectral measure gives
(1/T) sum_(m=A+1)^(A+T)|C_N(m)|²
 = ∫∫ exp(i A(θ−φ))[(1/T)sum_(j=1)^T exp(i j(θ−φ))]dmu_N(θ)dmu_N(φ),
with angles in radians.
The absolute value of the averaged exponential is bounded by min(1,2/(T|1−exp(i(θ−φ))|)), independently of A. Split at circular angular distance T^-1/2: the near contribution is bounded by the supremum in (12), and the far contribution is O(T^-1/2) by the elementary chord-distance inequality. Thus for any T=T_N→∞ the bound tends to zero, uniformly in A, proving (1). Cauchy--Schwarz also gives (1/T_N)sum |C_N(m)|→0 uniformly in A, hence all bounded weighted signed averages. For the exact uniformized state this proves that the true joint spectral coupling with exactly uniform marginals has vanishing mass of angular differences in *any* shrinking interval, even centered where desired. It is not a spectral closeness statement. The unnormalized critical mark echo obeys the same conclusion for fixed K because its trace tends to K/2.

No Heisenberg-time limit of a full finite transfer was substituted and no pointwise long-time estimate inferred from (10). The rank-K mark's coherent average is the actual quantity controlled, not the full cross trace p_m(N) conjugate(p_m(M)), not an expanded aperture with parameters escaping every fixed smooth family, and not the same-level form factor. These distinctions are essential.

**Primary references/credit and exact dependencies.** The ordinary original bare covariance and its physical scalar are from `odd_trace_and_algebraic_rigidity.md` §§2–3 (source SHA ec642c6527ba0de1a6cc916172962f7a16345872b36a7f7188cab0d61949d73f in the frozen signed coproduct), and original hyperbolicity/symbol conventions from `physical_native_corrected_prequantum_bridge.md` SHA04603021ce98b993302c9eefa7ae7907b41869e7eaf74c185ab8796190892bd1. Critical positive Gaussian states and uniformization are the independently audited SHA751d94876f99a5f2d421701659cd1f9fad9c39b139d8d371370693b869764274. Classical absolute continuity, local product and ergodicity: D. V. Anosov and Ya. G. Sinai, *Some smooth ergodic systems*, Russian Math. Surveys 22:5 (1967), 103–167, DOI 10.1070/RM1967v022n05ABEH001228, primary English PDF https://www.mathnet.ru/links/a4ab6e92acdf1bb7ca49da9e76d20f7d/rm5792_eng.pdf, Lecture 4 Theorem 4.5 (Hedlund–Hopf, printed p.145) and Lecture 5 pp.146–163 (in particular pp.147–149 conditional measure/Fubini). The explicit Hopf/Lusin holonomy proof here is in that classical tradition, not a novelty claim about measurable Livšic regularity. Prequantization is classical (Kostant–Souriau); the same-map prequantum transfer theory is developed by Faure–Tsujii, arXiv:1206.0282, but no anisotropic resonance theorem from that work is used here. The substantive new result is the actual unequal-level finite rectangular sampling at fixed difference, the critical-state and exact uniformization spectral limits, and the all-long coherent mean-square consequence; all statements respect the original ordinary half phases.
