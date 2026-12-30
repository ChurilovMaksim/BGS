# Stationary Hermitian determinantal processes: magnetic gauge classification and a single radial pair rigidity test on the line

**Scope.** This is a general structural theorem for continuous Hermitian determinantal kernels on Euclidean space, followed by a sharp scalar extremal and stability result on the line. In particular stationarity of the law, rather than a priori convolution structure of a kernel, is enough in dimension one. It gives a conditional alternative to the mixed marked Ward identification for the original fixed common-origin native problem. We do not prove that the actual native weak limits possess a continuous Hermitian determinantal kernel, nor the required native positive pair upper bound. The conditional Hardy dressing mixture is not such a kernel without an additional argument.

## 1. Statement

Let a stationary point process on R^d of finite strictly positive intensity ρ admit a jointly continuous Hermitian correlation kernel K, acting as a positive contraction on L²(R^d) with locally trace-class restrictions. All determinants of distinct labelled sites are its correlation densities. Then there exist a continuous w:R^d→U(1), a real alternating bilinear form B on R^d, and a continuous κ:R^d→C with κ(0)=ρ, κ(−x)=conj κ(x), such that
\[
 \overline{w(x)} K(x,y) w(y)=e^{i B(y,x)}\kappa(x-y).                 \tag{1}
\]
Conversely such a kernel satisfying the positive-contraction/local trace-class conditions has stationary determinantal law. In dimension one B=0, so stationarity forces convolution up to a continuous scalar gauge, with Fourier symbol \(0\le\varphi\le1,\ \int\varphi=\rho\). The result permits zeros of K far from its diagonal, degenerate form B, and kernels not themselves translation invariant. For intensity zero the process is empty, and a positive continuous kernel vanishes by Cauchy–Schwarz.

On R, at intensity one and any fixed a>0 define \(c_a(x)=2a/(a^2+4\pi^2 x^2)\), \(X_a=\int c_a(x)\,d\Xi(x)\). Then
\[
 E X_a^2\ge 1+\frac{1-e^{-2a}}{2a^2}.                              \tag{2}
\]
Equality at just one fixed a is equivalent to Sine₂. The Fourier symbol of the gauged kernel admits some unit interval I with
\[
 \|\varphi-\mathbf1_I\|_1\le C_a\sqrt{E X_a^2-1-(1-e^{-2a})/(2a^2)}; \tag{3}
\]
the exponent is sharp. The compact Laplace functional distance to Sine₂ is O_{a,g}(sqrt excess). Analogously the cubic minimum and sharp stability of the preceding quantile theorem (source aff4b912…) apply without an additional translation-invariant-kernel postulate.

**Credit.** Gauge invariance of correlation determinants is classical (e.g. Cunden, Mezzadri, O'Connell, *Free Fermions and the Classical Compact Groups*, J. Stat. Phys. 171 (2018), §2, equation (2.2) and following discussion, DOI 10.1007/s10955-018-2029-6). Induced-cycle principal-minor reconstruction for finite real symmetric DPP kernels appears in Urschel, Brunel, Moitra, Rigollet, *Learning Determinantal Point Processes with Moments and Cycles*, PMLR 70 (2017), 3511–3520, §2–3, https://proceedings.mlr.press/v70/urschel17a.html ; see also Stevens, *Equivalent symmetric kernels of determinantal point processes*, arXiv:1905.08162v2, Proposition 4.1 pp.5–6 (chordless determinant split), §5 p.7 (path potential), Theorem 1.5 p.2, for symmetric kernels. The multiplier reduction is the standard abelian projective-representation phenomenon (Baggett–Kleppner, JFA 14 (1973), 299–324, DOI 10.1016/0022-1236(73)90075-X). Digernes–Varadarajan, arXiv:math/0409299v2, Lemma 3(1)–(3), p.6 gives the continuous multiplier facts. Baake–Kösters–Moody, arXiv:1405.4255, Remarks 3.3 and 3.6, pp.6–7 discuss invariant modulus, the Ginibre obstruction and convolution density criterion. We give explicit proofs rather than require any classification theorem from those sources. The relevant synthesis here is the continuous translation path removing the complex-conjugation ambiguity of chordless cycles, yielding the magnetic gauge directly from stationarity of all correlation densities. No priority claim is made for elementary graph, Bochner, or multiplier facts.

## 2. Recovering complex cycle holonomies from stationary principal minors

Stationarity gives translation invariance of every correlation density almost everywhere, for each fixed translation. Joint continuity extends the equality to every tuple, including tuples of distinct sites, separately for every translation t. In particular K(x,x)=ρ, and the two-site determinant shows |K(x,y)| depends only on x−y. Continuity and ρ>0 guarantee K(x,y)≠0 whenever |x−y|<δ for a single δ>0. Form the undirected graph on all points of R^d with an edge between distinct x,y iff K(x,y)≠0. The graph is connected by finitely subdividing any straight segment. A translation preserves its edges and nonedges.

For a simple cycle \(C=(x_0,\ldots,x_{n-1},x_n=x_0)\) let
\[
 H_C=\prod_{j=0}^{n-1}\frac{K(x_j,x_{j+1})}{|K(x_j,x_{j+1})|}\in U(1).
\]
If the cycle is chordless, the determinant on precisely its n vertices is the sum over fixed points, disjoint neighboring transpositions, and the two opposite full cycle permutations. Indeed a permutation cycle of length ≥3 uses a graph cycle, and in a chordless cycle graph the only such possibility is the full cycle; n=3 is included. Each term other than the two full cycles uses only diagonal values and edge squared moduli. Their sum is invariant under translation. The two remaining terms sum to \(2(-1)^{n-1}\prod |K(x_j,x_{j+1})|\operatorname{Re}H_C\). Stationarity hence fixes Re H_C. As t varies continuously the translated H_C is continuous, lies in the possible two-point set {H_C,conj H_C}, and equals H_C at t=0. Connectedness of translation space fixes the **complex** holonomy, not just its real part. For a chorded simple cycle split at any chord into two shorter oriented cycles. Their normalized products multiply to the original because the chord phases are inverse. Induction proves every cycle holonomy invariant; backtracks cancel, and breaking repeated vertices into smaller closed walks proves the same statement for all finite closed walks. This proof includes arbitrarily sparse nonlocal edges and does not divide by zero.

Thus for each t the unit edge ratio \(q_t(x,y)=K(x+t,y+t)/K(x,y)\) has product one around every closed walk. Define u_t(x) as the product of q_t along any oriented finite graph path from x to 0; independence of path follows by the closed-walk fact. Then
\[
 q_t(x,y)=u_t(x)\overline{u_t(y)},\qquad u_t(0)=1,\qquad u_0(x)=1.    \tag{4}
\]
Joint continuity in (t,x) holds locally: near any fixed x₀ use the one short edge from x to x₀ followed by one fixed finite path to 0. For x=x₀ set q_t(x₀,x₀)=1 consistently by continuity and K(x₀,x₀)=ρ.

## 3. Translation multiplier: explicit real splitting

For every edge the successive-translation ratio telescopes exactly; comparing the gauges in (4), using connectedness and evaluating constants at 0, gives
\[
 u_s(x+t)u_t(x)=m(s,t)u_{s+t}(x),\quad m(s,t)=u_s(t).                \tag{5}
\]
Here m is continuous, equals one on either coordinate zero, and composition of three translations gives
\[
 m(s,t)m(s+t,r)=m(t,r)m(s,t+r).                                     \tag{6}
\]
For explicit verification expand u_s(x+t+r)u_t(x+r)u_r(x) in the two orders using (5). As R^{2d} is simply connected, m has a continuous real lift \(m=e^{iF}\), F(0,0)=0. Its restriction to either axis is zero by continuity. The defect in the additive version of (6) is in 2πZ and continuous on R^{3d}, hence vanishes identically since it vanishes at zero.

For a continuous normalized real cocycle F on this additive group, the central extension law
\[
 (s,\alpha)(t,\beta)=(s+t,\alpha+\beta+F(s,t))
\]
is associative by (6), and its commutator is central with second coordinate A(s,t)=F(s,t)−F(t,s). Products of commutators with central values give additivity of A in each variable (or expand (6) algebraically). Continuity makes A real bilinear, alternating. Put B=A/2. Then F−B is a symmetric normalized real cocycle.

Here is a self-contained continuous coboundary argument, avoiding differentiability assumptions on F. On a single R axis let f denote the symmetric cocycle restriction, g(s)=∫₀¹f(s,u)du, and write δg(s,t)=g(s)+g(t)−g(s+t). By integrating its cocycle identity,
\[
 h(s,t)=f(s,t)-\delta g(s,t)=\int_t^{t+1}f(s,u)du-g(s).
\]
It is continuously differentiable in t. Differentiate its cocycle identity in the third variable at zero, with d(v)=∂₂h(v,0), obtaining ∂₂h(s,t)=d(s+t)−d(t). If D(t)=∫₀ᵗd(v)dv, h(s,t)=D(s+t)−D(s)−D(t), since h(s,0)=0. Hence f=δ(g−D). For a symmetric cocycle on R^d the central extension is commutative. On each coordinate axis the just established identity f_j=δb_j furnishes a continuous homomorphic section (t e_j,−b_j(t)); multiply these d commuting sections to get a continuous homomorphic section (x,−b(x)) on all R^d. Its defining homomorphism equation yields F−B=δb, with b(0)=0. No differentiation in multiple variables is needed.

Set v_t(x)=e^{-ib(t)}u_t(x), and w(x)=v_x(0). From (5) and F=B+δb,
\[
 v_s(x+t)v_t(x)=e^{iB(s,t)}v_{s+t}(x),\qquad
 v_t(x)=e^{iB(t,x)}\frac{w(x+t)}{w(x)}.                            \tag{7}
\]
The latter takes (s,t)=(t,x) and base point zero in the former. Since the scalar e^{-ib(t)} cancels in (4), define \(K'(x,y)=\bar w(x)K(x,y)w(y)\). Substituting (7) gives
\[
 K'(x+t,y+t)=e^{iB(t,x-y)}K'(x,y).
\]
Taking translation −y proves (1) with κ(z)=K'(z,0). Hermiticity and ρ give claimed properties; conjugation by unit multiplication preserves positive contraction and local trace class. Conversely for (1) conjugating finite site matrices by the diagonal phases e^{iB(t,x)} proves translation invariance of every correlation density. Local factorial moment bounds by Hadamard, ≤ρ^k, ensure the compact Laplace functions are their absolutely convergent determinant expansion, so the law is stationary. In d=1 B necessarily zero. In higher dimensions the magnetic term genuinely cannot generally be dropped, e.g. the planar Ginibre (Bargmann-Fock projection) kernel with its nontrivial magnetic phase (no such obstruction claimed on the line).

## 4. Scalar Fourier and extremum on R

For d=1, continuous positive definite κ (finite site PSD follows from operator positivity by testing approximate delta functions) has a finite positive Fourier measure μ of mass ρ by Bochner. For Schwartz f, the operator upper bound gives \(\int|\widehat f|^2d\mu\le\int|\widehat f|^2d\xi\) in the standard transform e^{-2πixξ}; Fubini uses |κ|≤ρ and f∈L¹. Taking arbitrary smooth compact Fourier tests and approximating nonnegative indicators implies μ≤Lebesgue. Thus μ=φ dξ, φ∈[0,1] and ∫φ=ρ. No support diameter assumption.

At ρ=1 the ordinary factorial two-point formula and \(\widehat c_a=e^{-a|t|}\) give
\[
 E X_a^2=1+1/a-\iint\varphi(x)\varphi(y)e^{-2a|x-y|}dxdy.          \tag{8}
\]
Indeed ∫c_a²=1/a, and the subtracted term is the Fourier representation of the squared kernel integrated against c_a(x)c_a(y); all integrals absolutely convergent. Let Q be the quantile of φ dx. The cumulative law is continuous 1-Lipschitz, hence for 0<u<v<1, Q(v)−Q(u)≥v−u. Consequently the double integral is maximized at Q(u)=u+c. Direct integration yields at the interval
\[
 2\int_0^1(1-h)e^{-2ah}dh=1/a-(1-e^{-2a})/(2a^2).
\]
Strict decrease of the exponential shows equality of (8) precisely iff Q(v)−Q(u)=v−u for almost all pairs, i.e. iff Q(u)−u is constant a.e. This is the shifted unit interval symbol, giving Sine₂ (frequency translation is scalar phase gauge).

For stability let E denote the excess in (2), A(u)=Q(u)−u nondecreasing. Exact difference in (8) gives
\[
 E=2\int_{u<v}e^{-2a(v-u)}(1-e^{-2a(A(v)-A(u))})du,dv
   \ge 2e^{-2a}(1-e^{-2a})J,
\]
where J=∫_{u<v}min(A(v)−A(u),1)dudv. With A₀=A(1/2), integration over u<1/2<v gives ∫₀¹ min(|A(u)−A₀|,1)du≤4J (bound the two halves separately). For I=[A₀,A₀+1], outside mass φ(I^c)≤2ε+4J/ε for 0<ε≤1 by quantile coupling; ||φ−1_I||₁=2φ(I^c). Choose ε proportional sqrt E or use trivial bound 2 for larger E. Sharpness: φ_ε=1_[0,1−ε]+1_[1,1+ε] has best unit interval L¹ discrepancy 2ε (if both components intersected, gap length ε is necessarily inside), and only pairs that straddle the quantile split of length ε have increment ε in A. The exact gap has order ε². Finally uniform kernel difference after gauge ≤||φ−1_I||₁, and a k×k determinant difference is bounded by k k^{k/2} times the entry difference by row telescoping and Hadamard. Summed against compact Laplace tests with denominator k!, this yields the stated O_g(sqrt E) bound.

## 5. Native conditional consequence, not a determinantal assumption hidden in dressing

For the fixed actual N-root spectrum, the common-origin laws have exact intensity one and are tight. If every weak subsequential limit has a continuous Hermitian determinantal kernel, and for some fixed a>0
\[
 \limsup_N N^{-2}\sum_{m\ge1}e^{-2am/N}|\operatorname{Tr}U_N^m|^2
       \le (1-e^{-2a})/(4a^2),
\]
then the actual weak Sine₂ limit follows. The single positive finite Poisson second moment equals 1 plus twice this sum; hence bounded and preserving first moments through joint weak passage of the positive field (uniform far tails from first mean). Every subsequential intensity is then exactly one, by stationarity and ∫c_a=1. Fatou and (2) force equality; the limit is Sine₂. Equality of positive second moments then supplies square UI of X_a and fixed counts (positive kernel lower bound on compact windows), hence the existing pair transfer also gives canonical J₂=−4/3 on the required sequence. This replaces any assumption of an already translation-invariant kernel by the strictly weaker continuous-Hermitian determinantal-law hypothesis. Neither this latter hypothesis nor the actual upper estimate is established by the model-space dressing, by averaged kernels, or by the full projected matched primitive sector. Those distinguish arbitrary origin mixtures from determinant laws; no actual unmatched interference is computed here.
