# One bounded Hardy statistic sharply characterizes the Fermi interval among marked Fourier-multiplier processes

**Mathematical draft for review; separate from secular delay law.** This result is an extremum theory for a stated class of point processes. No limiting multiplier determinantal process is known for the literal BGS map. The unconditional native applicability is only bounded observable and stability of evaluating it from its actual matrix, in the companion note.

## 1. Statement

Use \(\hat f(\xi)=\int e^{-2\pi ix\xi}f(x)\,dx\). Fix \(0<a<b\), \(h(x)=(b^2-a^2)/(x^2+b^2)\); hence \(0\le h\le\kappa=1-a^2/b^2<1\), \(\hat h(v)=c e^{-\gamma|v|}\), \(c=\pi(b^2-a^2)/b,\gamma=2\pi b\).

A fixed finite number r of discrete marks is allowed, and all stability constants below are independent of r. A translation-invariant marked determinantal process on \(\mathbb R\times\{1,\ldots,r\}\) is specified by a measurable Fourier multiplier \(0\le P(\xi)\le I_r\) on \(L^2(\mathbb R;\mathbb C^r)\), with \(\rho=\int\operatorname{tr}P<\infty\). All expectations below concern the **unmarked** configuration: the product over all particles does not use a mark-dependent test. Define
\[
  D_{a,b}(P)=\mathbb E_P\prod_{\text{all points }x}(1-h(x)),\qquad
  F_{a,b}(\rho)=e^{-2\pi b\rho}
     \left[\cosh(2\pi a\rho)+\frac{a^2+b^2}{2ab}\sinh(2\pi a\rho)\right].
\]
The product is well-defined and positive almost surely since \(\int h<\infty\), \(\rho<\infty\), and h≤κ<1.

**Theorem M (single-lens sharp minimum).**
\[
 D_{a,b}(P)\ \ge\ F_{a,b}(\rho).
\tag{M1}
\]
Equality for \(\rho>0\) holds exactly at \(P(\xi)=1_J(\xi)vv^*\) a.e., where J is an interval of length ρ and v is a *single* constant unit mark vector; \(\rho=0\) is the vacuum. These extremizers give the unmarked Sine process of intensity ρ. Among mixtures of such multiplier processes, if the mean intensity is at most 1, \(E D_{a,b}(P)\ge F_{a,b}(1)\), with equality only if ρ=1 and almost every component is an extremizer; the carrier interval and unit mark vector may depend on the component. In particular the unmarked law at equality is exactly stationary Sine of intensity one.

**Quantitative stability, intensity one.** With constants independent of matrix dimension,
\[
 \inf_{\substack{|J|=1\\\|v\|=1}}
   \int_{\mathbb R}\|P(\xi)-1_J(\xi)vv^*\|_1d\xi
       \le C_{a,b}\sqrt{\log\frac{D_{a,b}(P)}{F_{a,b}(1)}}.
\tag{M2}
\]
Here \(\|\cdot\|_1\) is the matrix trace norm. The exponent \(1/2\) cannot be increased even in the scalar projection class. The inequality is meaningful near equality; for large deficit the left side is always ≤2.

At \(a=1/(2\pi),\ b=1/\pi\) the threshold is \((9/e-e^{-3})/8\); the corresponding finite native observable is the positive determinant-ratio Hardy norm in (6) of the companion note, with radius exponents 1 and 2. Thus **one scalar** at **one radial pair** suffices within this marked class. This also distinguishes the marked multi-band examples in TRACE1553 despite matching the post-Heisenberg plateau. No full-frequency plateau, moving limit of short-distance repulsion measurements, bounded-count moment of the native approximants, or restriction to a scalar Fourier symbol occurs in this conditional criterion. TRACE1553's earlier plateau/repulsion criteria and rearrangement facts, and the classical multiplicative functional, should be explicitly credited.

## 2. Proof of the exact bound and equality

Conjugate \(\sqrt h\,K_P\sqrt h\) to its positive \(AB/BA\) counterpart in frequency space, denoted \(\mathcal K_P=\sqrt P\,\mathcal C_{\hat h}\sqrt P\). It is positive trace class, \(0\le\mathcal K_P\le\kappa I\): factor using \(\sqrt{h(x)}\) and \(\sqrt{P(\xi)}\); the factor is Hilbert–Schmidt with squared norm \(c\rho\). The standard DPP multiplicative correlation identity, extended by increasing spatial truncations, gives
\[
 \log D_{a,b}(P)=-\sum_{m\ge1}\operatorname{Tr}(\mathcal K_P^m)/m.
\tag{M3}
\]
The series is absolutely convergent since \(\operatorname{Tr}\mathcal K_P=c\rho\), \(\|\mathcal K_P\|\le\kappa<1\). For \(m\ge2\), let \(T_m(P)=\operatorname{Tr}(\mathcal K_P^m)\). Kernel multiplication and cyclicity give
\[
 T_m(P)= c^m\int
     e^{-\gamma\sum_i|\xi_i-\xi_{i+1}|}
     \operatorname{tr}\!\left(\prod_i P(\xi_i)\right)\prod_i d\xi_i,\qquad
 \xi_{m+1}=\xi_1 .
\tag{M4}
\]
One can first truncate to bounded support and use finite simple multipliers, then use trace-norm convergence of the positive factorization and dominated convergence with the integrable majorant \(c^m\prod_i\operatorname{tr}P(\xi_i)\). The complex integrand need not be real or nonnegative pointwise for \(m\ge3\), so use its absolute value as an upper bound.

Let \(\lambda_j(\xi)\) be the decreasingly ordered eigenvalues of P. For PSD matrices \(A_i\), the (finite-dimensional) multiplicative singular-value inequality gives
\[
 \left|\operatorname{tr}\prod_i A_i\right|\le \sum_j\prod_i\lambda_j(A_i).
\tag{M5}
\]
Indeed \(|\operatorname{tr}A|\le\sum_j s_j(A)\); the norm bounds on each exterior power of the product imply that every partial product of its decreasing singular values is bounded by the partial product of the decreasing numbers \(\prod_i s_j(A_i)\). First assume all factors invertible: equality for the full product follows by determinants; take logarithms, apply majorization with the convex function exp, then sum. Approximation \(A_i+\eta I\) proves the singular case by continuity. This also proves the statement without incorrectly assuming commutativity of the marks.

For each j let \(\phi=\lambda_j\in[0,1]\), \(m_j=\int\phi\), \(\sum m_j=\rho\). If \(m_j>0\), its increasing quantile \(Q\) pushes Lebesgue measure on \((0,m_j)\) to \(\phi(\xi)d\xi\). Since the distribution function of this nonatomic measure is 1-Lipschitz, \(Q(t)-Q(s)\ge t-s\) for \(0<s<t<m_j\), apart from choices on null jump endpoints. Consequently each exponential edge in (M4), in the variables \(Q(t_i)\), is bounded by its value for the interval variables \(t_i\). Apply (M5) then this bound to obtain
\[
 T_m(P)\le\sum_j T_m(1_{[0,m_j]})\le T_m(1_{[0,\rho]}).
\tag{M6}
\]
For the last inequality, partition [0,ρ] into adjacent intervals of lengths \(m_j\); a cycle entirely inside each gives the corresponding scalar integral, and all cycles visiting more than one such interval have strictly positive integrand. \(T_1=c\rho\) is fixed. With (M3), (M6) proves (M1): the scalar interval determinant is (5) in the companion note, by a self-contained Volterra 2-by-2 calculation.

If (M1) is equality, the sum of its nonnegative trace deficits in (M3) vanishes, in particular the \(m=2\) deficit vanishes. The interval-partition step then forces at most one positive \(m_j\). With only the first eigenvalue layer, equality for the scalar quantile forces \(Q(t)-Q(s)=t-s\) a.e., as every positive pair integrand is strictly decreasing in distance. Hence \(\lambda_1=1_J\) a.e. (shift of Lebesgue on an interval). On J, \(P(\xi)=u_\xi u_\xi^*\) and \(\operatorname{tr}P(\xi)P(\eta)=|\langle u_\xi,u_\eta\rangle|^2\); equality in (M5) at m=2 forces the projectors to coincide a.e. by Fubini, giving a constant line. Conversely all steps are equal for such a multiplier. Its kernel is the Sine kernel times a spatial phase change and a fixed rank-one mark projector, which on summing the marks gives the usual unmarked determinantal correlations.

For the mixture extension put \(A=(a+b)^2/(4ab)\), \(B=(b-a)^2/(4ab)\), \(u=2\pi(b-a)>0,\ v=2\pi(b+a)>u\). Then \(F(\rho)=Ae^{-u\rho}-Be^{-v\rho}\), \(Au^2=Bv^2\) and \(Au>Bv\). Thus F is strictly decreasing and strictly convex (second derivative positive on ρ>0). Jensen, \(\mathbb E\rho\le1\), and the previous equality criterion prove the mixture claim, including intensity loss. This is a statement about processes which are mixtures of the specified multiplier DPPs. It is not assumed that every stationary determinantal process admits such a translation-invariant multiplier or that any particular deterministic sequence does.

## 3. Proof of dimension-free stability

Use
\[
 \epsilon=\frac{T_2(1_{[0,1]})-T_2(P)}{c^2}
 \le\frac{2}{c^2}\log(D_{a,b}(P)/F_{a,b}(1)).
\tag{M7}
\]
Each of the three steps in (M6), and the mark-trace inequality, has nonnegative deficit. The disjoint subinterval contribution loses all cross pairs of area \(1-\sum_jm_j^2\), on which the normalized squared Fourier kernel \(e^{-2\gamma|\xi-\eta|}\) is at least \(e^{-2\gamma}\). Hence \(1-m_1\le 1-\sum m_j^2\le e^{2\gamma}\epsilon\). Assume ε sufficiently small that \(m=m_1\ge1/2\); otherwise enlarge the constant and use the trivial bound two.

For \(\phi=\lambda_1,Q\) its quantile, \(A(t)=Q(t)-t\) is nondecreasing. Its scalar normalized two-cycle deficit is at most ε. Write \(a_0=A(m/2)\), using any monotone representative (median jump values cause no problem). For \(t\) in \(L=\{A(t)<a_0-\delta\}\), pair with \(s\) in the top half \([m/2,m]\). Each unordered pair's integrand loss is at least \(e^{-2\gamma}(1-e^{-2\gamma\delta})\); the ordered integral includes both orientations. Hence \(|L|\le e^{2\gamma}\epsilon/[m(1-e^{-2\gamma\delta})]\). The same estimate holds for \(\{A>a_0+\delta\}\) by pairing with the lower half. Outside these exceptional sets and the two boundary strips of total length \(2\delta\), \(Q(t)\in[a_0,a_0+m]\). Take \(\delta=\sqrt\epsilon\) and enlarge the interval to any length-one J containing it. We have
\[
 \int_{\mathbb R\setminus J}\phi=O_\gamma(\sqrt\epsilon),\quad
 \|\phi-1_J\|_{L^1}=(1-m)+2\int_{\mathbb R\setminus J}\phi
       =O_\gamma(\sqrt\epsilon).
\tag{M8}
\]

Choose measurable leading eigenvectors \(u_\xi\) where \(\phi>0\) (ties can be resolved measurably; no pointwise spectral gap is used). The mark deficit integrated with kernel \(e^{-2\gamma|\xi-\eta|}\) is at most ε. Expanding pair traces in eigenbases, the total integrated contributions with at least one layer other than the first are at most \(1-m^2\le2(1-m)\), since the overlap modulus is at most 1 and the kernel at most 1. Therefore
\[
 \int e^{-2\gamma|\xi-\eta|}\phi(\xi)\phi(\eta)
       (1-|\langle u_\xi,u_\eta\rangle|^2)\,d\xi d\eta
       \le\epsilon+2(1-m).
\tag{M9}
\]
On \(J^2\) the kernel is at least \(e^{-2\gamma}\). By (M8), \(\int_J\phi\ge1/2\) for sufficiently small ε; by averaging (M9), some unit vector \(v=u_\xi\) gives \(\int_J\phi(\eta)(1-|\langle u_\eta,v\rangle|^2)d\eta=O_\gamma(\epsilon)\). Apply the rank-one projector trace-norm formula \(2\sqrt{1-|\langle u,v\rangle|^2}\) and Cauchy–Schwarz. The omitted other eigenvalues have total integrated trace norm \(1-m\). Combining with (M8) proves (M2). All constants are independent of mark dimension.

**Sharp exponent.** Let \(0<\eta<1/2\), \(E_\eta=[0,1-\eta]\cup[1,1+\eta]\), \(P=1_{E_\eta}\) scalar. Every interval of length one misses at least η mass, and [0,1] attains that value, so the optimal L1 distance is \(2\eta\). The quantile on (0,1) translates only the top η segment by η. In each cycle the relative decrease is at most \(\gamma\eta\) times the number of edges crossing between the two pieces, by \(1-e^{-z}\le z\). There are at most twice as many such edges as variables in that top segment. Let K denote \(c e^{-\gamma|x-y|}\) on [0,1]. For fixed m the lost trace is bounded by
\[
 2\gamma\eta m \int_{1-\eta}^1 (K^m)(x,x)\,dx
   \le 2\gamma c\,m\,\eta^2\,\kappa^{m-1}.
\]
The second inequality follows from \(0\le K^m\le\|K\|^{m-1}K,\ \|K\|\le\kappa\); equivalently compress this operator inequality to the top η slice and take traces, avoiding a diagonal-representative issue. Sum divided by m to obtain \(\log[D(P)/F(1)]=O_{a,b}(\eta^2)\). With the nonzero \(2\eta\) left side this excludes every exponent greater than 1/2. ∎

## 4. Guardrails and conditional finite-spectrum consequence

For a deterministic unitary sequence whose common-origin spectral laws have only subsequential weak limits that are mixtures of the above classes (some finite r per component, without a common bound), the rational lens mean of the companion note converges along the subsequence to \(E D_{a,b}(P)\), by exact periodization and the intensity-tail estimate. Thus (6)'s limsup upper test identifies the full **weak** law. No native operator is here proved to possess the multiplier structure or the requisite upper bound. An unjustified determinant-Gibbs or Haar replacement would invalidate this application. The sharp dimension-free result concerns the multiplier itself; for an abstract law different kernels related by spatial gauge or phase induce the same unmarked statistics, and the proof is not a reconstruction of eigenvectors of the literal matrix.

A randomly shifted rigid lattice has at d=1,s=3 a Hardy value strictly **below** the minimal Sine value in the multiplier class. Among general unit-intensity processes, mixing such a lattice with a Poisson process can reproduce the one-probe Sine value without producing Sine. A split-mark process using two frequency intervals and orthogonal marks cannot attain equality: it pays the cross-layer cost of (M6) even if an entire unmarked post-Heisenberg plateau agrees. The comparison proves that the new scalar test detects this particular failure of plateau-only criteria; it cannot turn that comparison class into a theorem about native limits.


## 5. Exact finite-size circle extremum: the benchmark is CUE(N)

Fix \(N\ge1\) and a circle lens \(1-g(\theta)=(\cosh A-\cos\theta)/(\cosh B-\cos\theta)\) with \(0<A<B\). Its loss satisfies \(0<\min g\le g\le\max g<1\) and its Fourier coefficients are \(c_0 v^{|j|}\), \(v=e^{-B}\in(0,1)\), \(c_0=(\cosh B-\cosh A)/\sinh B\). Take a marked Fourier-multiplier DPP on the circle, normalized angular measure \(d\theta/(2\pi)\), finite mark dimension, with symbol matrices \(0\le P_n\le I\) (\(n\in\mathbb Z\)) satisfying \(\sum_n\operatorname{tr}P_n=N\). This is an **expected** particle count (we do not assume the random process has exactly N points). Then
\[
  \mathbb E_P \prod_x(1-g(x))\ge
    \det_{0\le i,j<N}\big[\delta_{ij}-c_0 v^{|i-j|}\big].
\tag{M10}
\]
Equality iff \(P_n\) consists of the same single mark projector on N consecutive frequencies and zero elsewhere. Thus the extremizer is precisely CUE(N) after removing marks. At the native radial parameters of F1, the RHS is its exact finite scalar (11).

*Proof.* Let C be convolution by \(c_0 v^{|i-j|}\) on the Fourier sequence space (identity on marks), corresponding to multiplication by \(g\) in physical space. It is positive, bounded and bounded below; \(\|C\|=\max g<1\). As in (M3), each trace \(T_m(P)=\operatorname{Tr}[(C^{1/2}P C^{1/2})^m]\) enters the log determinant with coefficient \(-1/m\). The trace is a convex function of the positive symbol \(P\), since it is the m-th power of the Schatten m-norm of a linear image.

**Projection reduction with exactly N particles.** Diagonalize each \(P_n\); enumerate the countably many eigenmodes with positive occupations \(\lambda_i\). Split \([0,N)\) into consecutive half-open intervals of lengths \(\lambda_i\le1\). For \(u\) uniform on [0,1), select precisely the intervals hit by \(u+j,\ j=0,\ldots,N-1\). Almost surely there are exactly N selected intervals with distinct modes; each mode has selection probability \(\lambda_i\). Diagonal projections \(\Pi\) onto these modes therefore have \(\operatorname{rank}\Pi=N\) and \(E\Pi=P\); integrability holds in trace norm since the projections are countably valued and all have trace N. Jensen gives \(T_m(P)\le E T_m(\Pi)\).

For a deterministic rank-N block projection, write \(r_n=\operatorname{rank}\Pi_n\). The discrete sum version of (M4) and (M5) bounds each m-cycle by the sum of scalar cycles over frequency sets \(S_j=\{n:r_n\ge j\}\) of total cardinality N. The ordered injection \(Q(i)\) of the integers \(i=1,\ldots,|S_j|\) into \(S_j\) satisfies \(|Q(i)-Q(i')|\ge |i-i'|\); therefore each scalar cycle is bounded by the consecutive-interval one of the same length. Place these intervals adjacently in \(\{1,\ldots,N\}\): all omitted crossing cycles are positive. Thus every \(T_m(P)\) is bounded by its value for the single consecutive scalar projection, \(T_1\) is fixed, and (M3) proves (M10).

If the determinant attains equality, all nonnegative deficits vanish. In the m=2 Jensen step the exact difference equals \(E\|C^{1/2}(\Pi-P)C^{1/2}\|_{HS}^2\); C bounded below implies \(\Pi=P\) a.s. Thus P is itself a rank-N projection. Equality then forces a single nonempty layer by strict cross-pair positivity; a consecutive support by strict distance decay (including singleton supports); and one common mark line by equality of pair projector overlaps. The converse is direct. This finite argument does not assert any closed circle DPP representation for the deterministic spectrum or any tiny residual.

