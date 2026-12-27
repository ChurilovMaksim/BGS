# Native Heisenberg coherent joining and one-coordinate diagonal criterion

Registered scope: **BGS-TRACE-950**.

A pointwise estimate at the four upper clocks is not proved here. The exact Hilbert–Schmidt packet construction turns the scalar suppression target into absence of a diagonal atom in a native coherent joining. The literal dynamics also rule out any nondiagonal joining mass with equal physical position, so a one-coordinate Fejér test would be sufficient. Ordinary density-one control does not determine the isolated upper arithmetic clocks.

## Coherent packet measure and exact diagonal-frequency criterion

Scope: fixed literal native \(U_N\), \(\tau=10^{-80}\), and \(V_N=U_N^{m_N}\), in particular the four upper clocks \(m_N=jT\), \(T=5N/41\), \(j=11,12,13,14\). Fixed-time semiclassics gives rigorous joining geometry and a concrete sufficient native one-coordinate test. It does NOT prove that test at the four clocks. A density-one statement below has no such exceptional-clock or canonical-band conclusion.

## 1. Exact probability and fixed-time joining

Use the mesh \(X_N=(N^{-1}\mathbb Z/\mathbb Z)^2\) and the TRACE-747 compact triangular packets: normalized \(\psi_0\) supported in a cyclic coordinate interval of length \(O(\sqrt N)\), with \(\|\psi_0(\cdot+1)-\psi_0\|_{\ell^2}=O(N^{-1/2})\); \(\psi_x=D_{\gamma(x)}\psi_0\) has Weyl center \(x\), \(\gamma(x)=N Jx\) in the convention that \(D_v\) translates the center by \(-Jv/N\). All formulas use ordinary normalized Hilbert--Schmidt/trace conventions, \(\operatorname{tr}_N=\operatorname{Tr}/N\). Weyl irreducibility, or direct modulation and translation summation, gives \(\sum_{x\in X_N} |\psi_x\rangle\langle\psi_x|=NI\) exactly. Write \(P_x=|\psi_x\rangle\langle\psi_x|\).

For any unitary \(V\) define the empirical measure on pairs of mesh points by
\[
  \mu_{V,N}(x,y)=N^{-3}|\langle\psi_y,V\psi_x\rangle|^2.
\]
Each marginal assigns \(N^{-2}\) to each point, by the two exact resolutions and unitarity, so this is a probability. The anti-Wick map \(A_N(a)=N^{-1}\sum_x a(x)P_x\) is unital and contractive, and the product test equals
\[
 \int a(x)b(y)\,d\mu_{V,N}
   =\operatorname{tr}_N[A_N(b)V A_N(a)V^*].
\]
For a fixed torus Fourier character \(e_\ell(x)=\exp(2\pi i\ell\cdot x)\), Weyl covariance makes \(A_N(e_\ell)\) exactly a scalar multiple of the corresponding Weyl operator. Taking its normalized Fourier coefficient shows that the scalar is the packet expectation of the Weyl (up to conjugation), \(1+O_\ell(N^{-1/2})\) by the TRACE-747 generator-marker bounds. The character is fixed while N grows, so no high-frequency representative is inferred. Approximate a smooth observable by its fixed truncated Fourier series, using contractivity of \(A_N\) and the absolutely summable ordinary Weyl coefficients. This proves \(\|A_N(a)-\operatorname{Op}_N(a)\|=o(1)\) for fixed smooth \(a\).

For the native time convention \(U_N^*\operatorname{Op}_N(a)U_N=\operatorname{Op}_N(a\circ F)+o_{\mathrm{op}}(1)\) at fixed time, fixed Egorov and the last estimate give the same with \(A_N\). The inverse convention yields the same invariance. Since \(V_N\) commutes exactly with \(U_N\), simultaneous conjugation in the displayed product test shows that every weak limit \(\mu\) is \(F\times F\)-invariant with area marginals. Finite sums of smooth product tests suffice by uniform approximation. There is NO growing-time Egorov step. As area is ergodic for the actual Anosov map, the measure restricted to the invariant diagonal is \(a\,\operatorname{diag}_*(\mathrm{area})\), \(a=\mu(\Delta)\): its projected marginal is invariant and dominated by area, so its density is constant.

## 2. A persistent scalar trace forces actual coherent diagonal mass

Let \(E_{x,r}=N^{-1}\sum_{d(x,y)\le r}P_y\), a positive contraction. For \(r=K/\sqrt N\), with \(K\) exceeding a fixed constant, one has
\[
 \langle\psi_x,(I-E_{x,r})\psi_x\rangle=O(K^{-2})
\]
uniformly in x. Here is an exact packet proof. By covariance take \(x=0\). The q-displacement range with nonzero self-overlap is \(O(N^{-1/2})\) by compact coordinate support. If \(a,b\) are the corresponding integer position and momentum offsets, the overlap, up to a scalar of modulus one, is the discrete Fourier transform in \(b\) of \(f_a(j)=\overline{\psi_0(j)}\psi_0(j+a)\). Discrete Parseval gives
\[
 N^{-1}\sum_{a,b}|e^{2\pi i b/N}-1|^2
       |\langle\psi_0,D_{(a,b)}\psi_0\rangle|^2
 =\sum_{a,j}|f_a(j+1)-f_a(j)|^2
 \le 4\|\psi_0(\cdot+1)-\psi_0\|_2^2=O(N^{-1}).
\]
The bound splits the product difference into two normalized-factor sums; cyclic shifts do not change either norm. Since \(|e^{2\pi i b/N}-1|\ge4|b/N|_{\mathbb T}\), the claimed tail follows; a fixed change of metric constants may enlarge \(K\).

Resolving the normalized trace on packets and using \(0\le E_{x,r}\le I\) gives
\[
\begin{split}
 \left|\operatorname{tr}_N(V)\right|
 &\le N^{-2}\sum_x|\langle\psi_x,V\psi_x\rangle| \\
 &\le N^{-2}\sum_x\left(\langle V\psi_x,E_{x,r}V\psi_x\rangle^{1/2}
                     +\langle\psi_x,(I-E_{x,r})\psi_x\rangle^{1/2}\right)\\
 &\le \mu_{V,N}\{d(x,y)\le K/\sqrt N\}^{1/2}+O(K^{-1}).
\end{split}
\]
The second inequality uses Cauchy with \(E_{x,r}^{1/2}\) and \((I-E_{x,r})^2\le I-E_{x,r}\), the last Jensen. The estimate is valid for any unitary \(V\), uniformly in \(m_N\) on taking \(V=U_N^{m_N}\). Take any diverging \(K=K_N=o(\sqrt N)\). For a subsequence where \(z_{m_N}=\operatorname{tr}_NV_N\to z\) and \(\mu_{V_N,N}\rightharpoonup\mu\), use the fixed closed tube \(\{d\le r\}\) and Portmanteau, then \(r\downarrow0\), to get
\[
                      \mu(\Delta)\ \ge\ |z|^2 .
\]
This need not be equality: packet phases can cancel. The measure here is an operator/coherent joining and is not identified with a Gaussian orbit-pair mask in the physical W6 expansion.

There is also an exact displacement convolution. Write \(V=\sum_v a_v D_v\), \(a_v=\operatorname{tr}_N(D_v^*V)\), \(\sum_v|a_v|^2=1\). Let \(\nu_{V,N}=\sum_v |a_v|^2\delta_{-Jv/N}\) and \(\rho_N(d)=N^{-1}|\langle\psi_d,\psi_0\rangle|^2\). The pushforward of \(\mu_{V,N}\) under \(y-x\) equals \(\nu_{V,N}*\rho_N\) exactly on the finite mesh. Indeed conjugating \(V\) by \(D_{\gamma(x)}\) expresses \(\langle\psi_{x+d},V\psi_x\rangle\), up to a common unit scalar, as \(\sum_v a_v\chi_v(x)\langle\psi_d,D_v\psi_0\rangle\). Averaging \(x\) kills all \(v\ne v'\) by finite character orthogonality; Weyl covariance translates the remaining self-profile. The preceding tail bound applies to \(\rho_N\).

## 3. One-coordinate native sufficiency and the exceptional-clock barrier

Fix one primitive coordinate vector \(e\), and put
\[
 E_N(k,m)=\operatorname{tr}_N(U_N^m W_{ke} U_N^{-m} W_{-ke}),
 \qquad
 S_{N,Q}(m)=Q^{-1}\sum_{|k|<Q}(1-|k|/Q)E_N(k,m).
\]
For a fixed \(k\) this is, up to \(o(1)\) from fixed anti-Wick substitution, the displacement Fourier mode \(\int e^{2\pi i k\,e\cdot(x-y)}d\mu_{U_N^m,N}\), uniformly in \(m\). It is also EXACTLY the corresponding character of \(\nu_{U_N^m,N}\) by Weyl conjugation, not an inserted scalar trace. Thus \(S_{N,Q}\) is nonnegative. For each fixed \(Q\), it tests the normalized Fejér peak \(Q^{-2}|\sum_{k=0}^{Q-1}e^{2\pi i k t}|^2\) on \(t=e\cdot(x-y)\), with \(o(1)\) error. This peak is in \([0,1]\) and tends pointwise to \(\mathbf 1_{\{t=0\bmod1\}}\). A genuinely sufficient target at any designated \(m_N\) is
\[
 \lim_{Q\to\infty}\limsup_{N\to\infty} S_{N,Q}(m_N)=0.
\]
It implies that every limiting joining has no mass even on equality of this ONE coordinate, hence the unmarked normalized scalar vanishes at those designated clocks by section 2. Vanishing of each nonzero fixed \(E_N(k,m_N)\) is a stronger sufficient criterion. To seek this target may require actual unmeasured Heisenberg Weyl spreading. Fixed powers of compressed transition kernels, a physical trace with an inserted Weyl, or a full-compatible-Bloch average do not estimate this same-clock correlation.

There IS a literal density-one statement, not an assertion at particular \(jT\). For any fixed \(k\ne0\), diagonalize \(U_N\) with angles \(\theta_a\) in turns and put \(\nu_{k,N}=N^{-1}\sum_{a,b}|(W_{ke})_{ab}|^2\delta_{\theta_a-\theta_b}\) on the circle. This is a probability and \(E_N(k,m)\) is its Fourier coefficient at \(m\). Fixed-time Egorov proves convergence of each fixed Fourier coefficient to the corresponding area correlation, which tends to zero as time tends to infinity by mixing of the actual map and mean zero of \(e_{ke}\). The unique limiting probability is atomless (e.g. fixed Fejér convolution followed by increasing its order). Compactness then implies that the largest \(\nu_{k,N}\)-mass of an interval of length \(1/N\) is \(o(1)\): any violating interval sequence has a subsequential center, giving a positive atom by Portmanteau on every fixed closed interval about it. At a long Fejér order \(M\asymp N\) large enough for a fixed positive macroscopic band, the Fourier weights on the band are bounded below. Its kernel is bounded by \(CM(1+M|t|_{\mathbb T})^{-2}\); summation in shells of width \(1/N\) against the atomless-approximation occupancy bound gives row integrals \(o(N)\). Therefore
\[
     N^{-1}\sum_{m\text{ in the band}}|E_N(k,m)|^2=o(1).
\]
Markov's inequality and diagonalization over fixed \(k\) remove \(o(N)\) clocks so that every fixed nonzero mode vanishes along any remaining sequence. Its one-coordinate displacement weak limits are uniform. The original four arithmetic clocks may ALL lie in the exceptional set. This estimate gives neither their value nor the order-one canonical sum.

## 4. Why the extra property is genuinely missing

Bistochasticity and diagonal \(F\times F\) invariance permit the diagonal area joining exactly. An additional independent second-shore invariance under a translation of infinite order would exclude it: the diagonal is moved onto infinitely many disjoint graphs, each with the same mass, contradicting total mass one if that mass is positive. One irrational coordinate shift suffices; no such invariance follows here. Alternatively, ergodicity of each limiting joining plus a single certified mismatch ruling out the pure diagonal would suffice; joining ergodicity is also unproved. A product-system half-entropy lower bound at the shared marginal entropy level does not exclude the diagonal, whose entropy is that of an area trajectory. Even a strict bound on TOTAL entropy above the diagonal value need not exclude a diagonal component in a nonergodic mixture. No eigenvector QUE assumption is made.

A precise nonnative falsifier of any inference from leading fixed-time Egorov and the upper clock arithmetic alone: round each eigenangle of the ACTUAL \(U_N\) to its nearest \(T\)-th root of unity, \(T=5N/41\), keeping its eigenspaces. The resulting \(\widetilde U_N\) has \(\|\widetilde U_N-U_N\|\le\pi/T=O(1/N)\), commutes with \(U_N\), and preserves every fixed-time leading Egorov identity by the unitary telescope. In fact the telescope is \(o(1)\) for words with a total \(o(N)\) unitary factors and either contractive insertions or a fixed number of uniformly bounded insertions. But \(\widetilde U_N^{jT}=I\) at all four clocks, with diagonal area joining. This changes the native kick and does not preserve precise subprincipal phase information. It is not a counterexample for the literal fixed-\(\tau\) map. At present there is no verified native independent symmetry or one-coordinate Fejér bound at those four clocks.

## Rigidity of the single position coordinate at the literal coupling

Literal physical map F=C_tau L, tau=10^-80, L=[[3,-4],[-2,3]], lambda=3+2 sqrt(2). This note does not prove N^-1 Tr(W_w^* U_N^m W_w U_N^-m)=o(1) at upper clocks. It proves partial statements for the exact associated classical phase-space joining and identifies why an empty-stationary-set proof fails.

## 1. Two exact primitive Fourier witnesses in the structural conjugacy

Use the near-identity equivariant structural conjugacy H satisfying F H = H L, lifts H(x)=x+h(x). The bounded stable/unstable Green inverse applied to
 h(Lx)-Lh(x)=g_tau(x+h(x))
with F(x)=Lx+g_tau(x) gives h=tau h_1+O_C0(tau^2) uniformly. Indeed g_tau=tau g_1+O_C0(tau^2) with bounded derivative O(tau), the Green operator has fixed norm, and ||h||=O(tau). Uniqueness of the small solution identifies it with the structural conjugacy (alternatively the fixed point orbit coordinates are shadows). In adapted vectors e_u=(-sqrt(2),1), e_s=(sqrt(2),1), as in TRACE-938,
 h_{1,u}(x)=-sum_(j>=0)lambda^(-j-1) g_{1,u}(L^j x),
 h_{1,s}(x)=sum_(k>=0)lambda^-k g_{1,s}(L^(-1-k)x),
 g_1=(-a_p,a_q)∘L/(2 pi), up to a common harmless sign.

Use the actual Fourier modes e_1,e_2 of a=g, whose coefficients are 1/20-i/200 and (-3-4i)/1000 in the physical midpoint symbol (TRACE-942). At ell_i=L^T e_i, the unstable sum has only its j=0 term, since later terms would require L^(-jT)e_i in the kick support; the first backward iterates are (3,4),(2,3), and their positive cone thereafter grows in |p| past the symbol's |p|<=1. The stable sum has no term at ell_i: it would require a Fourier mode L^((k+1)T)e_i in the original symbol, whereas its first forward iterates (3,-4),(-2,3) and following have |p|>=3 and grow in their signed cones. Thus h_{1,q} has exact nonzero coefficients at (3,-4) and (-2,3), contributed by the unstable projection of (-e_{i,p},e_{i,q}) times a_hat(e_i), then its nonzero q coordinate. Both projection coefficients are nonzero and of fixed size. The explicit O(10^30 tau^2) allowance of the same stable/unstable Green/flow estimates in TRACE-938 (or the easier C^0 version) is negligible at the stated tau. Both actual h_q Fourier coefficients remain nonzero. The two frequencies span Z^2 and their p coordinates -4,3 already have gcd 1. Therefore h_q is not invariant under any nontrivial translation of the torus, in particular none of the form (0,eta_p).

## 2. Observable rigidity for all area-marginal invariant self-joinings

Let mu be any probability on T^2 cross T^2 invariant under F cross F and with both marginals normalized area. Then all of its mass on E={q(x)=q(y) mod 1} is diagonal.

For each fixed k>=1, Pi_k(x)=(q(x),q(F^k x)) is a real analytic finite covering of T^2. The ordinary vertical vector after one physical step is in the strict uniformly forward unstable cone: for the bare derivative L(0,1)=(-4,3), the adapted stable/unstable ratio is (3-2 sqrt(2))/(3+2 sqrt(2))<.03, and the actual derivative is uniformly tau-close. Use a cone of width .1. All following steps preserve it, so each partial_p q(F^k x) is bounded away from 0 for fixed k and has the nonzero sign of the bare q component. Thus Pi_k is a local diffeomorphism and compact covering. For completeness write its lift as B_k x+periodic, B_k with rows (1,0) and first row of L^k. The degree-one map induced by B_k^-1 Pi_k is itself an analytic local diffeomorphism, hence a global analytic diffeomorphism. It conjugates the finite deck transformations of Pi_k to the constant translations by elements of B_k^-1 Z^2 / Z^2. Consequently those transformations are analytic, q-preserving and isotopic to the identity, and their graphs exhaust all ordered pairs with Pi_k(x)=Pi_k(y).

Suppose mu(E minus diagonal)>0. Poincare recurrence (off-diagonal is invariant) gives k>=1 with positive mass on E intersect (F cross F)^(-k)E minus diagonal. A graph of some nonidentity analytic deck D above then has positive mu mass. Recurrence on that graph gives s>=1 such that its intersection with its s-th inverse iterate has positive mu mass, so the set on which D=F^-s D F^s has positive area by the first marginal. Two distinct real analytic torus maps have coincidence set of area zero (in local coordinate charts, a nonzero analytic coordinate difference has zero set of measure zero). Analytic continuation gives global equality: D commutes with F^s.

For any isotopic-id homeomorphism C commuting with L^s, its lift x+p(x), p periodic bounded, obeys p(L^s x)-L^s p(x)=n for a constant integer n. Subtract the constant (I-L^s)^(-1)n; iterating over all positive and negative k shows the remaining p vanishes because L^s is hyperbolic and the left-hand values stay bounded. Thus C is a translation. Apply this to H^-1 D H=T_eta. Since D preserves q, the lifted equality q(H(x+eta))-q(H(x)) is a constant integer. Upon integration eta_q is that integer, and h_q(x+eta)=h_q(x). Section 1 implies eta=0, contrary to D nontrivial. This proves the claimed joining rigidity. More generally the same proof handles any marginal absolutely continuous to area.

This does not show a particular weak quantum coherent joining has no diagonal atom; identity itself and any positive mixture of the diagonal with product area meet the joining assumptions. It shows the exact remaining obstruction for the one-coordinate Fejer cutoff is only actual diagonal return mass, not another vertical analytic graph.

## 3. Upper-clock low chord echo is exactly Hamiltonian and not identity

For fixed nonzero integer v, use the actual Weyl displacement delta=-Jv/N (sign immaterial for this statement). On N=41^n at any upper clock m=j*5*41^(n-1), j=11,12,13,14, the integer matrix L^m-I is divisible by N, so L^m delta=delta on the torus. Write F^m=K^(m) L^m, where K^(m) is the product of Hamiltonian kicks conjugated by the linear symplectic iterates, hence Hamiltonian. Then the classical echo
 E_delta=T_(-delta) F^m T_delta F^-m = T_(-delta) K^(m) T_delta (K^(m))^-1
is exactly a Hamiltonian diffeomorphism. Indeed conjugation of a Hamiltonian flow by a symplectic translation is generated by the pullback Hamiltonian; composition and inverse of Hamiltonian diffeomorphisms are Hamiltonian. The translation itself need not be Hamiltonian. A smooth endpoint reparametrization makes the generating Hamiltonian time-periodic. The [Conley–Zehnder torus fixed point theorem, recounted by Zehnder](https://arxiv.org/pdf/1906.08618v2), printed pp.12–13, therefore forces at least three real fixed points in dimension two, even without nondegeneracy, for these low chords; an all-empty-stationary-set argument is impossible. No assumption of fixed-point nondegeneracy or uniform stationary-phase summability here.

It is not the identity. Otherwise T_delta commutes with F^m, and H^-1 T_delta H=T_eta by the same lift centralizer argument. The equality H(x+eta)-H(x)=delta+n on compatible lifts forces eta=delta mod Z^2 on averaging, and h_q(x+eta)=h_q(x). Section 1 forces eta=0. This contradicts fixed nonzero integer v at all large N. Thus the literal maps have nonempty but nontrivial classical echo geometry, even though no quantum echo size follows.

## 4. Scalar cap reduction and what is missing

The normalized finite quantum trace norm satisfies the exact Weyl twirl inequality
 |Tr U_N^m|^2/N^2 <= || |S|^-1 sum_(a in S) W_a^* U_N^m W_a ||_(2,N)^2
                  = |S|^-2 sum_(a,b in S) c_(a-b,N)(m)
for a finite integer-label set S (possible overall conjugation on the sum). Thus c_w=o(1) for every fixed w!=0 at the four clocks would force their pointwise scalar cap to improve to o(N^2). The same-coordinate Fejer criterion is enough (indeed S may lie on one coordinate line), and section 2 identifies its coherent joining atom. This still would not calculate the canonical 8/3. Known uniform nonzero Weyl coefficient delocalization (TRACE-678 and its source) controls the largest nonzero coefficient of U^m and an average of c_w over suitable sparse arithmetic carrier orbits that reads out the SAME unknown scalar, not its fixed low-Weyl return. Known classical mismatch bounds (TRACE-787) yield pointwise quantum consequences only within their Ehrenfest packet window. Weak classical spectral measure convergence gives time-averaged information, not pointwise on these clocks. A native quantum bridge ruling out the diagonal atom remains missing.


### Explicit vertical deck lifts for section 2

Fix k>=1, set Q_k(q,p)=q(F_tilde^k(q,p)), with torus-periodic displacement in the lift. The above cone makes p->Q_k(q,p) strictly decreasing on R, since its winding is B=(L^k)_(12)<0; furthermore Q_k(q,p+1)=Q_k(q,p)+B, and Q_k(q+1,p)=Q_k(q,p)+(L^k)_(11). For each j=1,...,|B|-1 the unique equation
  Q_k(q,p+delta_(k,j)(q,p)) = Q_k(q,p)-j
defines real analytic 0<delta_(k,j)<1 by the strictly signed partial derivative. Both integer periodicities of Q_k imply delta_(k,j) is periodic separately in q,p, by uniqueness. The lift D_(k,j)(q,p)=(q,p+delta_(k,j)(q,p)) is precisely the j-th deck lift: it preserves q and q∘F^k modulo integers. Its derivative in p is partial_p Q_k(q,p)/partial_p Q_k(q,p+delta)>0 by differentiation, hence it has the explicit vertical isotopy (q,p+t delta_(k,j)) for 0<=t<=1, each lift monotone onto in p since derivative is a convex combination of 1 and this positive ratio. All pairs with equal q and equal q∘F^k either coincide or belong to one of these graphs. This gives the deck construction independently of the abstract covering classification.
