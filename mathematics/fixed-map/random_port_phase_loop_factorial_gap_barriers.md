# Random-port phase loops, universal factorial bounds, and a classically expanding non-sine comparator

**Registry:** BGS-TRACE-1574 (phase loop and factorial bounds), BGS-TRACE-1575 (expander comparator). **Status.** Three finite-dimensional/exact or asymptotic statements for general unitary sequences. None proves or refutes the pinned native BGS target. The last statement refutes a proposed *general* implication from independent uniform static diagonal phases and a uniform classical singular gap of the deterministic scattering matrix. It does not assert a counterexample to a quantum-graph theorem with additional geometric constraints. No claim of external priority.

## 1. Rank-one monodromy and a void-probability lower bound

For an arbitrary unitary U of dimension N and rank-one projection P=aa*, ||a||=1, put U(t)=exp(itP)U, 0<=t<=2pi. Let theta_j(t) be the piecewise analytic lifted eigenangles with multiplicity, p_j(t)=theta_j'(t). Hellmann–Feynman gives p_j=|<a,psi_j>|^2 a.e. Decompose the space into the cyclic subspace C=span{U^k a:k in Z}, dimension n, and its orthogonal complement. U(t) restricts to the fixed U on C-perp; its N−n corresponding branches have p_j=0. On C the initial eigenangles alpha_1<...<alpha_n<alpha_1+2pi=alpha_{n+1} are distinct, and the spectral weights w_j all strictly positive.

The rank-one determinant lemma applied in C gives, at a new eigenangle theta, the secular equation

    sum_j w_j cot[(theta-alpha_j)/2] = cot(t/2).

On every active cyclic gap the left side decreases continuously from +infinity to −infinity, and the right side does the same as t increases from 0 to 2pi. Consequently each active branch is simple, strictly increasing, and goes from alpha_j to alpha_{j+1}; stationary inactive branches may cross it only at finitely many t. Thus

    integral_0^{2pi} p_j(t) dt = alpha_{j+1}−alpha_j  (active branch).

Put h_j=N(alpha_{j+1}−alpha_j)/(2pi), so sum_j h_j=N. The exact centered L1 path estimate is

    integral_0^{2pi} sum_{j=1}^N |p_j(t)−1/N| dt
    >= (2pi/N)(sum_{j=1}^n |h_j−1| + N−n)
     = (4pi/N) sum_{j=1}^n (h_j−1)_+.

The last sum divided by N is the exact probability of an empty circular interval of unfolded length 1 when the origin is Haar and one retains only C's active eigenangles. Deleting stationary eigenvalues can only increase the void probability. Therefore universally

    integral_0^{2pi} sum_j |p_j(t)−1/N| dt >= 4pi V_U(1),             (1)

where V_U(1) is the void probability of the full U spectrum under uniform origin and unit-intensity unfolding. In the cyclic case, Cauchy–Schwarz similarly gives integrated L2 defect >= (2pi/N)*(1/N)sum_j(h_j−1)^2.

Sine_2 has strictly positive unit-length void probability: the Fredholm determinant of the restricted sine kernel is positive because the finite-interval restriction is trace class, with no eigenvalue 1 (a nonzero band-limited function cannot be supported on a bounded interval). Hence any common-rotation approximation requiring the LHS of (1) to be o(1) on an entire coordinate phase loop is incompatible with a sine_2 limit. Moreover, for U(phi)=diag(e^{i phi_a}) S with uniform independent phases, applying (1) on every coordinate circle with all other phases fixed and averaging the basepoint yields, for every port a,

    E_phi sum_j ||<e_a,psi_j(phi)>|^2−1/N| >= 2 E_phi V_{U(phi)}(1).

This implication does not exclude law-level couplings unrelated to pathwise common rotation. Mean gap L1 rigidity alone also does not determine the unbounded canonical BGS high-window statistic, absent local-pair uniform integrability.

## 2. Exact full static phase averaging gives all microscopic factorial upper bounds

Let U(phi)=D(phi)S with fixed arbitrary unitary S and iid uniform phases on the circle. Let X count eigenangles in a fixed arc I, q_a=<e_a,1_I(U)e_a>. Then sum_a q_a=X. Conditional on the other phases, the exact flow in Sec. 1 gives

    E_{phi_a} q_a = |I|/(2pi),

because active branches tile the circle once and p_j dt=dtheta_j; stationary branches have zero weight. Rank-one unitary interlacing implies for an independent replacement phi_a', X(U)−1 <= X(U^{a'}). For k>=1, using falling factorials (x)_k, on X>=1,

    (X)_k = sum_a q_a (X−1)_{k−1}
           <= sum_a q_a (X(U^{a'}))_{k−1}.

At X=0 both sides of the claimed inequality are zero since all q_a=0. Average the original phi_a conditionally on the other phases and phi_a'; q_a alone carries this coordinate. The refreshed U^{a'} has the original law, so induction yields

    E X = N |I|/(2pi),     E(X)_k <= (N |I|/(2pi))^k.              (2)

All-scale conditional forms hold for a subset A of independently randomized ports if one can prove a uniform aperture q_A := sum_{a in A}q_a >= c |A| X/N; then E(X)_k <= (N|I|/(2pi)c^{-1})^k. This is a separate hypothesis, not a consequence of native delocalization or nonzero spectral weights. Full averaging supplies tightness but not sine_2. The pin-to-average transfer remains open; (1) blocks one specific common-shift method.

## 3. Uniformly classically expanding static random-phase unitary ensemble need not have sine_2

Let G_N be any sequence of bounded-degree simple d-regular connected expander graphs (N tends to infinity along the chosen sizes), with combinatorial Laplacian gap at least gamma>0 and d>=3 fixed. Let A=A_N be Hermitian, A_ii=0, supported on adjacency, |A_ij|=1 on edges. Real adjacency is allowed; complex magnetic edge phases are also allowed. Thus ||A||<=d. Choose epsilon>0 a sufficiently small fixed constant independent of N, and

    S=(I+i epsilon A)(I−i epsilon A)^{-1},
    U=D(phi)S,  D(phi)=diag(e^{i phi_j}), phi_j iid uniform [0,2pi).

### 3.1 Classical singular gap

S is unitary. Norm ||S−I||<=2 epsilon d and expansion S=I+2i epsilon A+E, ||E||<=2 epsilon^2 d^2, follow from the inverse norm <=1. Therefore for fixed sufficiently small epsilon, P_ij=|S_ij|^2>=epsilon^2 on edges and P_ii>=3/4. The stochastic matrix P is doubly stochastic, and P*P is symmetric stochastic with (P*P)_ij>=P_ii P_ij>=(3/4)epsilon^2 on edges. Its Dirichlet form dominates (3/4)epsilon^2 times the graph Laplacian. Thus on the orthogonal complement of constants,

    ||P||^2 <= 1−(3/4)epsilon^2 gamma.

This is stronger than an absolute eigenvalue gap. One may choose magnetic flux around a cycle not in {+1,−1}, so no diagonal gauge makes A real (nor symmetrizes its Cayley S by unitary diagonal conjugation); no assertion about every conceivable antiunitary symmetry is needed.

### 3.2 Exact pole-free Hermitian pencil transfer

Put V=diag(tan(phi_j/2)), whose entries are independent standard Cauchy variables (density rho(v)=1/(pi(1+v^2))). All entries are finite a.s. Write H=V+epsilon A and B=I+epsilon^2 A^2. For t=tan(theta/2), the equation det(U−e^{i theta}I)=0 is equivalent to

    det(H−t(I−V epsilon A))=0
    iff det(H−tB(I+t epsilon A)^{-1})=0,                       (3)

when |t|epsilon d<1. To see the first equality, multiply the characteristic numerator D(I+i epsilon A)−e^{i theta}(I−i epsilon A) by (1−it)(I−i V) on the left. The result is 2i[H−t(I−V epsilon A)]. The following identity gives the second:

    H−t(I−V epsilon A)=H(I+t epsilon A)−tB.

The Hermitian F(t)=tB(I+t epsilon A)^{-1} has F'(t)=B(I+t epsilon A)^{-2} strictly positive definite. For theta endpoints ±4L/N at any fixed L>0, t±=±tan(2L/N). For sufficiently large N, F(t+)>= (3L/(2N))I and F(t−)<=−(3L/(2N))I, by scalar functional calculus and ||A||<=d. Thus each ordered eigenvalue branch of H−F(t) corresponding at zero to an eigenvalue of H in [−L/N,L/N] crosses zero in (t−,t+). Strict monotonicity and the analytic determinant identity count multiplicities correctly (at crossing, F'>0 on the kernel gives determinant-zero order equal to kernel dimension). Consequently

    X_U([−4L/N,4L/N]) >= X_H([−L/N,L/N]).                    (4)

### 3.3 Elementary fractional resolvent bound at zero

Choose any s in (0,1), and C_s=sup_{b in R} E|V_j−b|^{−s}<infinity by splitting |V_j−b| at 1 and using the bounded density. For every induced subgraph K, H_K is invertible almost surely since its determinant is a nonzero polynomial in independent continuous diagonal entries. Let G_K=H_K^{-1}. The one-site Schur complement has G_K(x,x)=(V_x−b)^{-1}, b real and independent of V_x, hence conditional E_x|G_K(x,x)|^s<=C_s. For x!=y in K,

    G_K(x,y)=−G_K(x,x) epsilon sum_{u adjacent x in K\{x}} A_xu G_{K\{x}}(u,y).

Use |sum z|^s<=sum|z|^s and condition V_x, then iterate deleting visited vertices until reaching y. Number of length-l paths is at most d^l; each contributes C_s^(l+1) epsilon^(sl). With q=d C_s epsilon^s<1, using original graph distance,

    E|G_K(x,y)|^s <= C_s q^{dist(x,y)}/(1−q).                (5)

This proof requires neither compact support nor known localization theorem. All deleted graphs inherit the upper degree bound. Choose epsilon small enough also that dq<1 and −log q>2s log d.

### 3.4 Pair resonance lower bound via trial vectors

Fix a,b with graph distance >= R=floor(log N/(2 log d)). Such pairs are all but O(N^{3/2}) of the total unordered pairs. For Q the deletion of a,b, independent of V_a,V_b, define

    z_i = epsilon H_Q^{-1} A_{Qi},
    Sigma_ij = epsilon^2 A_{iQ} H_Q^{-1} A_{Qj},  i,j in {a,b}.

The inequality ||z_i||_2^s <= epsilon^s sum_{x in Q}sum_{u adjacent i in Q}|G_Q(x,u)|^s follows by s-subadditivity and ell^s domination of ell^2. Applying (5) and counting distance shells gives E||z_i||_2^s <= C epsilon^s uniformly in N and i, for epsilon small with dq<1. Consequently epsilon can be chosen so that the event both ||z_i||<=1/10 has probability >=0.9. The constants stay bounded as epsilon decreases. The offdiagonal obeys by (5)

    E |Sigma_ab|^s <= C epsilon^(2s) q^{R−2}.

At fixed L>0, Markov bounds P(|Sigma_ab|>L/(10N)) <= C epsilon^(2s) (10N/L)^s q^{R−2} ->0, uniformly in the chosen pairs. With probability at least 0.8 for large N, the Q-dependent event thus has both small norms and small offdiagonal. On this event |Sigma_ii| <= epsilon sqrt(d)/10, and A_ab=0. Conditional on Q, the independent Cauchy variables V_a,V_b fall in the intervals |V_i−Sigma_ii| <= L/(10N) with probability >= c(L/N)^2 (for fixed small L<=1 and large N), using the density lower bound on a fixed compact.

Embed z_i in full space, let u_i=e_i−z_i. Then H u_i is supported on {a,b} with values (diag(V_a,V_b)+epsilon A_{ab block}−Sigma)e_i, so ||H u_i|| <= sqrt(2)L/(10N). Put P_I=1_{[-L/N,L/N]}(H). The spectral theorem gives ||(I−P_I)u_i|| <= sqrt(2)/10 and hence ||(I−P_I)e_i|| <= (1+sqrt(2))/10 <1/4. The positive 2x2 compression of I−P_I to a,b has trace <1/8, so the 2x2 principal minor of P_I has determinant >= (7/8)^2. For every far pair we conclude

    E det (P_I)_{ab,ab} >= c_1 (L/N)^2.

By Cauchy–Binet (or the trace identity for a projection), summing principal minors over pairs yields E[X_H(X_H−1)]>=c_2 L^2 for all sufficiently large N at each fixed L<=1. Constants independent of L.

### 3.5 Convert to probability and contradict sine_2

Hermitian rank-one interlacing and spectral averaging similarly to Sec. 2 give E(X_H)_k <= (N ||rho||_infty |I|)^k. In detail the one-coordinate spectral measure averaged over V_a has mass <=||rho||_infty|I| by rank-one spectral averaging, with all other coordinates fixed; replace that coordinate independently and use the counting inequality X−1<=X' from min-max interlacing; induction as before. In particular E(X_H)_3 <= (2||rho||_infty L)^3. For nonnegative integer X, (X)_2<=2*1_{X>=2}+(X)_3. Hence for sufficiently small fixed L>0,

    liminf_N P(X_H([−L/N,L/N])>=2) >= c_3 L^2.

By (4), the same holds for X_U on [−4L/N,4L/N]. The unfolded length of this interval is 4L/pi. The ensemble is rotation invariant because the phases are jointly invariant under adding a common angle. If the microscopic process converged to sine_2, its probability of >=2 in this interval would converge to the sine_2 probability (no boundary atoms), which is at most its second factorial moment divided by two. The sine_2 pair density 1−[sin(pi x)/(pi x)]^2 is O(x^2) at the origin, so this probability is O(L^4). Taking L sufficiently small contradicts the preceding lower bound. This proves non-sine_2 despite the uniform singular classical gap. We make no claim of full Poisson law.

## Primary literature boundary

- Pluhar–Weidenmuller, https://arxiv.org/abs/1407.1148, assume a specific graph scattering construction and rationally independent bond lengths; wave-number average becomes exact phase averaging in that model. Their massive-mode field expansion is not a quantitative transfer to the single deterministic native map.
- Gnutzmann–Altland, https://arxiv.org/abs/nlin/0402029, and Tanner, https://arxiv.org/abs/nlin/0104014, are ensemble/sigma or conjectural gap approaches, not a pinned norm-transfer result.
- Geisinger, https://arxiv.org/abs/1406.1608, proves local Poisson approximation for Hermitian Anderson models on finite bounded-degree graphs with bounded-support bounded-density disorder and sufficiently fast fractional moments; we do not invoke his theorem for unbounded Cauchy or infer Poisson. Secs. 3.3–3.5 give a separate elementary lower-bound proof.
- Adhikari–Lemm, https://arxiv.org/abs/2201.00851, use a random starting orbit point and matrix entries sampled at specified lacunary doubling dates, not a single pinned deterministic semiclassical quantum map.

## Suggested independent audits

1. Sec. 1: rank-one secular sign, inactive repeated eigenspaces, exact void formula, and lower bound after averaging coordinate-circle basepoint.
2. Sec. 2: rank-one arc interlacing (cyclic count difference <=1), conditional spectral averaging, falling-factorial inequality including X=0, conditional aperture distinction.
3. Sec. 3: pencil determinant identity for complex Hermitian magnetic A, strictly monotone inertia/zero multiplicities; singular gap from P*P; conditional-deleted fractional moment recursion at real energy; q exponents and uniform far-pair count; trial projection minor; Cauchy-Binet; third factorial bound; sine_2 contradiction quantifier order (fix epsilon sufficiently small, then fixed L sufficiently small, then N→infinity).
4. Check no accidental assertion that the native pinned map has a classically expanding DS ensemble representation whose averaged process can be transferred; none is proved. Exact monodromy excludes only the specified vanishing pathwise relative-velocity method.
