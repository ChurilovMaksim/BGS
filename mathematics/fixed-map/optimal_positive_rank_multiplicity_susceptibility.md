# BGS-TRACE-2014: optimal positive-rank susceptibility at every multiplicity

## 1. Exact finite variational principle

Fix \(d\ge2,\ r=d-1,\ N\ge d\). Let \(U\) have simple eigenvalues \(e^{2\pi i\theta_j}\), indexed by increasing lifts \(\theta_{j+N}=\theta_j+1\), and write \(h_j=N(\theta_{j+1}-\theta_j)>0\). For \(0\le\sigma<1\) allow \(V=e^{2\pi iH}U\) with \(H\ge0\), \({\rm rank}\,H\le r\), \({\rm spec}\,H\subset[0,1)\), and \({\rm Tr}\,H\le\sigma\). The budget is the sum of **positive phase turns**, not a trace norm, and its use is optional. Define \(D_{N,d}(\sigma)\) as the maximum number of *distinct sites of multiplicity exactly \(d\)* in \(V\), divided by \(N\).

A cyclic block starting at \(j\) consists of the \(d\) vertices \(j,\ldots,j+r\) modulo \(N\), with the indicated orientation. Its unfolded price is
\[
 c_j=N\sum_{i=0}^{r-1}(\theta_{j+r}-\theta_{j+i})
     =\sum_{q=1}^r qh_{j+q-1}.
\]
A packing is a collection of vertex-disjoint such blocks. Then
\[
 D_{N,d}(\sigma)=\frac1N\max_{\mathcal M}
 \left\{|\mathcal M|:\sum_{j\in\mathcal M}c_j\le N\sigma\right\},
 \qquad
 \inf_{U\ {\rm simple}}D_{N,d}(\sigma)
 =\frac1N\min\left(\left\lfloor\frac{N\sigma}{d(d-1)/2}\right\rfloor,
                       \left\lfloor\frac Nd\right\rfloor\right).          \tag{1}
\]
Every affordable prescribed packing is realized at exactly its price: all \(r\) nonterminal eigenvalues of each selected block move to its terminal eigenvalue and every other eigenvalue stays put. No site can have multiplicity larger than \(d\).

**Necessity.** Factor \(e^{2\pi iH}\) into at most \(r\) commuting positive rank-one rotations, with angles \(s_\ell\in[0,1)\), adding identities up to \(r\) steps. For one step and increasing input lifts \(a_{j+N}=a_j+1\), there are increasing (nonstrict) output lifts \(b_{j+N}=b_j+1\) satisfying \(a_j\le b_j\le a_{j+1}\) and \(\sum_{j=1}^N(b_j-a_j)=s_\ell\). For simple input this is the closed-gap interlacing proved in TRACE-2008 §1 (cotangent equation, followed by approximation of zero spectral weights). That proof of the rank-one interlacing identity applies without change for N=2: there are two cyclic gaps, the cotangent sum is strictly decreasing on each when both weights are positive, and the same compact-limit and determinant arguments apply at zero weights. Repeated input points are allowed here: approximate the input matrix by simple ones with compatible ordered lifts converging to the given lifts, keeping the multiplier fixed. The compact gap intervals, continuity of the characteristic polynomial, and the displacement identity pass to the limit. The case \(s_\ell=0\) is the identity. Apply these inequalities in the *same* doubly infinite indexing at consecutive steps. The final lifts satisfy
\[
   \theta_j\le\eta_j\le\theta_{j+r},\qquad
   \sum_{j=1}^N(\eta_j-\theta_j)={\rm Tr}\,H .
\]
Thus a run of \(d\) equal lifts starting at \(j\) necessarily has common value \(\theta_{j+r}\): use the upper bound at \(j\) and lower bound at \(j+r\). A run of \(d+1\) is impossible by strict increase of \(\theta\). Different \(d\)-fold sites therefore force disjoint blocks and contribute their full respective costs to the nonnegative displacement sum. If a site is at the chosen circle cut, use a single lifted run across that cut; the costs and sums are \(N\)-periodic in the index. This includes \(N=d\).

**Sufficiency.** For the empty packing use \(H=0\). For a nonempty packing and for each \(i=0,\ldots,r-1\), restrict initially to the subspace spanned by the *original* eigenvectors at \(j+i\), \(j\in\mathcal M\). In circular order these source phases strictly alternate with their desired target phases \(\theta_{j+r}\): disjointness puts the next source strictly after the previous target. The sum in turns \(s_i=\sum_{j\in\mathcal M}(\theta_{j+r}-\theta_{j+i})\) is in \((0,1)\), because these forward arcs have disjoint interiors and strictly positive complementary gaps. On this subspace a rank-one positive rotation replaces all the source eigenvalues by exactly those targets (the endpoints need not be consecutive in the full spectrum). Explicitly let \(u_b,v_b\) be the alternating source/target eigenvalues, \(p(z)=\prod(z-u_b)\), \(q(z)=\prod(z-v_b)\), and \(\alpha=\prod_b v_b/u_b=e^{2\pi i s_i}\). Partial fractions give
\[
 q/p=1+(1-\alpha)\sum_b w_b u_b/(z-u_b),\qquad
 w_b=q(u_b)/[(1-\alpha)u_bp'(u_b)].
\]
Writing each difference as \(2i e^{i(t+t')/2}\sin((t-t')/2)\), alternation makes every \(w_b>0\); evaluation at zero gives \(\sum w_b=1\). This is the rank-one determinant identity for a vector whose squared coordinates are \(w_b\), exactly as shown in TRACE-2008 §1. Different \(i\) use pairwise orthogonal \(U\)-invariant spans, and the rotations act trivially off their respective spans. Their projections \(P_i\) are orthogonal; taking \(H=\sum_i s_iP_i\) costs exactly \(\sum_{j\in\mathcal M}c_j/N\) and yields the claimed spectrum. All other sites stay simple and distinct. Finally cyclically translate a fixed \(k\)-block packing. Its mean unfolded price is \(k d(d-1)/2\) by \(\sum h_j=N\), hence some translate costs at most this much. Equally spaced eigenvalues attain this bound for all \(k\) simultaneously. This proves (1).

## 2. A full limiting curve from the local process

For periodic unfolded simple spectra shifted by a uniform common origin, suppose the point measures converge vaguely in law to a stationary simple process \(\mu\) of intensity exactly one. For each fixed \(0<\sigma<1\),
\[
 \begin{split}
 D_{N,d}(\sigma)&\longrightarrow D_{\mu,d}(\sigma)
       =\inf_{t\ge0}\{t\sigma+P_{\mu,d}(t)\},\\
 P_{\mu,d}(t)&=\lim_{L\to\infty}\frac1L\,\mathbb E_\mu B_{L,t}.
 \end{split}                                                         \tag{2}
\]
Here \(B_{L,t}\) is the maximum sum of \((1-tc_j)_+\) over disjoint blocks of \(d\) consecutive points wholly in \([0,L)\), with price given by their unfolded point differences. No assumption of ergodicity or higher-moment convergence appears.

**Proof.** Let \(K=\lfloor N/d\rfloor\) and let \(m_N(k)\) be the minimum unfolded price of \(k\) blocks. It is finite for \(0\le k\le K\), vanishes at zero, and is strictly increasing by deletion, since prices are positive. It is discretely convex. For \(0<k<K\), form the bipartite conflict graph of minimizers of sizes \(k-1,k+1\) after removing identical blocks from both lists. A conflict is vertex intersection. Each block meets at most two mutually disjoint \(d\)-blocks of the other family: the possible start indices lie in a cyclic arc of \(2d-1\) vertices while distinct such starts are at least \(d\) apart. Here \(N\ge2d\) when the assertion is nonvacuous. Thus components are alternating paths, isolated vertices, or even cycles. Total imbalance is two, so some component has one extra vertex of the larger family. Swapping its colors gives two \(k\)-packings of unchanged combined price; common blocks can be restored. Hence \(2m_N(k)\le m_N(k-1)+m_N(k+1)\).

Define \(P_N(t)=N^{-1}\max_{\mathcal M}\sum_{j\in\mathcal M}(1-tc_j)_+\). Dropping negative benefits expresses this as \(\max_{0\le k\le K}(k-tm_N(k))/N\). The inverse of the piecewise-linear interpolation of \((k/N,m_N(k)/N)\), saturated at \(K/N\), is \(\inf_{t\ge0}(t\sigma+P_N(t))\): a supporting slope on the unsaturated segment is \(t=1/(m_N(k+1)-m_N(k))\), otherwise take \(t=0\). Its difference from (1) is less than \(1/N\).

Partition the circle into \(\lfloor N/L\rfloor\) cells of length \(L\) and one possible remainder. Splitting an optimal packing loses at most one bonus per cut: the oriented intervals from first to terminal vertex of disjoint blocks have disjoint interiors. Conversely local optimal packings combine. After averaging the common origin, the remainder has expected count at most \(L\), and the main cells have the same bonus expectation. Thus \(|P_N(t)-\mathbb E_{\mu_N} B_{L,t}/L|\le 1/L+(2L+1)/N\) for fixed \(L<N\). On simple configurations with no boundary atom the local optimization over finitely many ordered points is continuous. Its value is dominated by the cell count; such counts converge in law and have expectation \(L\) both before and after the limit, giving uniform integrability. First take \(N\to\infty\), then \(L\to\infty\): all accumulation points of \(P_N(t)\) are within \(1/L\) of the same block mean for every \(L\), which proves the first pressure limit. Disjoint blocks have total unfolded price at most \(rN\), so the \(P_N\) are \(r\)-Lipschitz in \(t\), and convergence is uniform on compact \(t\)-intervals. The infimum need only use \(0\le t\le1/(d\sigma)\), because \(P_N(0)\le1/d\) and \(P_N\ge0\). This proves (2).

## 3. Sine-kernel susceptibility: exponent, coefficient and next term

For the intensity-one unitary sine process (kernel \(K(z)=\sin(\pi z)/(\pi z)\)), put \(m=d(d-1),\ \nu=d^2-1\). With \(y_0=0\), write
\[
 \Omega_d=\{0<y_1<\cdots<y_r:\ W(y):=\sum_{i=0}^{r-1}(y_r-y_i)\le1\}.
\]
For \(S_d(z;y)=\det[K(z(y_i-y_j))]_{i,j=0}^r\) define
\[
 \begin{split}
 g_d&=\frac{(2\pi)^m}{d!\prod_{i=0}^r(i!)^2}
       \int_{[-1/2,1/2]^d}\Delta(v)^2\,dv,\qquad
 A_d=g_d\int_{\Omega_d}\Delta(0,y_1,\ldots,y_r)^2\,dy>0,\\
 E_d&=\int_{\Omega_d}[z^{m+2}]S_d(z;y)\,dy,\qquad
 Y=\left(\frac{\nu+1}{\nu A_d}\sigma\right)^{1/(\nu+1)} .
 \end{split}
\]
\(\Delta\) is the Vandermonde product, and the bracket denotes a Taylor coefficient at zero (a finite polynomial in \(y\)). Then
\[
 D_{{\rm Sine}_2,d}(\sigma)
   = A_dY^\nu+\frac{E_d}{\nu+3}Y^{\nu+2}+O_d(Y^{\nu+4}).           \tag{3}
\]
In particular the leading exponent is \(1-1/d^2\), with coefficient
\(A_d^{1/d^2}\big(d^2/(d^2-1)\big)^{1-1/d^2}\) in powers of \(\sigma\). For \(d=2\), \(A_2=\pi^2/9,\ E_2=-2\pi^4/225\), recovering TRACE-2008's first two coefficients. The order of limits is \(N\to\infty\) at fixed positive budget, then \(\sigma\downarrow0\), not an arbitrary sequence of shrinking budgets.

**Proof: local optimization bounds.** Let \(F_N(x)=N^{-1}\#\{j:c_j\le x\}\), \(C_N(x)=N^{-1}\sum_{c_j\le x}c_j\), and \(J_N(x)\) be the fraction of all starts with price at most \(x\) whose block intersects a *different* such affordable block. Leaving only isolated affordable blocks produces a packing. Bounding the bonus by all positive bonuses gives, for \(x>0\),
\[
 C_N(x)\le\sigma\ \Longrightarrow\ D_{N,d}(\sigma)\ge F_N(x)-J_N(x),
 \qquad
 D_{N,d}(\sigma)\le \sigma/x+F_N(x)-C_N(x)/x.                     \tag{4}
\]
Under common-origin convergence to the sine process, each fraction is the expectation of the relevant rooted score summed over roots in \([0,1)\) and converges to the corresponding unit-intensity Palm score \(F(x),C(x),J(x)\). Indeed an affordable block spans at most \(x\); any overlapping affordable block is contained within distance \(2x\) of the first start. The scores are local and bounded by \(\max(1,x)\) times the unit-cell count. Sine factorial measures are diffuse, so points at the observation boundaries and the nontrivial linear price equalities \(c=x\) occur with probability zero. The first-moment uniform integrability from §2 suffices. Here the Palm version means that one point is at zero and the remaining points have factorial densities \(\rho_{k+1}(0,\cdot)\); this follows from the Campbell identity at intensity one.

**Proof: clustering coefficient.** The Fourier Gram determinant identity (expand both determinants and integrate) gives
\[
 S_d(x;y)=\frac1{d!}\int_{[-1/2,1/2]^d}
           |\det[e^{2\pi i x y_i v_j}]_{i,j=0}^r|^2\,dv .
\]
By multilinearity the first nonzero homogeneous power in the alternant uses distinct degrees \(0,\ldots,r\), giving
\((2\pi i x)^{m/2}\Delta(y)\Delta(v)/\prod_{i=0}^r i!\); only its sign would depend on the Vandermonde convention. The remaining Taylor series is uniform for bounded \(y,v\) by absolute convergence. The real determinant \(S_d(x;y)\) is even analytic in \(x\). Thus, uniformly in bounded \(y\),
\[
 S_d(x;y)=g_d x^m\Delta(y)^2
            +x^{m+2}[z^{m+2}]S_d(z;y)+O_d(x^{m+4})
\]
(on each fixed bounded set, with the corresponding bound). In particular \(\rho_{k+1}(0,t_1,\ldots,t_k)=O_{d}(x^{k(k+1)})\) for \(k=d,\ |t_i|\le2x\), by the same argument with \(d+1\) points.

Under the reduced Palm law let \(Z\) count the points of \((0,x]\). Count all ordered increasing \(r\)-tuples of these points with \(W\le x\). This count majorizes the indicator that the *consecutive* first \(r\) neighbors qualify, agrees with it when \(Z\le r\), and otherwise their discrepancy is at most \(\binom Zr\le(r+1)\binom Z{r+1}\). The expected last binomial is \(O_d(x^{(d+1)^2-1})\) by the preceding \((d+1)\)-point bound and the \(d\) integrations. Thus \(F(x)\) differs from the factorial integral on \(x\Omega_d\) by that order. Likewise two overlapping qualifying blocks have at least \(d+1\) distinct union vertices in \([-2x,2x]\) about the rooted start; hence \(J(x)=O_d(x^{(d+1)^2-1})\), by the same local Palm estimate. Since \((d+1)^2-1=\nu+2d+1>\nu+4\), scaling the factorial integral gives
\[
 \begin{split}
 F(x)&=A_dx^\nu+E_dx^{\nu+2}+O_d(x^{\nu+4}),\\
 C(x)&=xF(x)-\int_0^xF(s)\,ds
       =C_0 x^{\nu+1}+C_2x^{\nu+3}+O_d(x^{\nu+5}),\\
 C_0&=\frac{\nu}{\nu+1}A_d,\qquad C_2=\frac{\nu+2}{\nu+3}E_d .
 \end{split}
\]
There is no factorial factor on \(\Omega_d\): the \(r\) free variables are already integrated in increasing order.

**Proof: optimize at small cost.** In the upper bound (4) use \(x=Y\), \(\sigma=C_0Y^{\nu+1}\), to obtain \(A_dY^\nu+(E_d-C_2)Y^{\nu+2}+O_d(Y^{\nu+4})\). For the lower bound choose \(x=Y+vY^3-JY^5\), with \(v=-C_2/((\nu+1)C_0)\) and fixed sufficiently large \(J>0\). In \(C(x)\) the \(Y^{\nu+3}\) coefficient vanishes, and \(-(\nu+1)C_0JY^{\nu+5}\) dominates the bounded remainder at that order. Thus \(C(x)<\sigma\) for small \(Y\), and at each such fixed \(Y\), \(C_N(x)\le\sigma\) eventually. The lower bound gives \(A_dY^\nu+(E_d+A_d\nu v)Y^{\nu+2}+O_d(Y^{\nu+4})\). Both correction coefficients equal \(E_d/(\nu+3)\). This proves (3).

## 4. Scope and provenance

The four distinctions are material: rank at most \(d-1\), positive total phase budget, maximal *attainable* multiplicity \(d\), and number of *distinct* \(d\)-fold sites per label. Reversing all rotations reverses the weights inside a block, which need not give the same finite packing optimum for \(d>2\); unrestricted mixtures of signs, prescribed eigenspaces, and exact rather than upper phase budgets are not asserted here. Positivity and the untouched terminal endpoints are used essentially in (1). For a simple native spectrum the finite result applies to *additional, spectrally chosen* perturbations. The Sine formula applies **if** its uniformly translated native spectrum has that limit. It does not prove or refute the fixed native BGS law, its signed factorial comparisons, or its scalar window.

Explicit antecedent: TRACE-2008, §§1–3, gives the rank-one \(d=2\) theorem, the rank-one endpoint identity, the block-pressure method, and the first two sine coefficients. For the classical unitary rank-one perturbation background see P. J. Forrester and E. M. Rains, *Jacobians and rank 1 perturbations relating to unitary Hessenberg matrices*, IMRN (2006), article 48306, [DOI](https://doi.org/10.1155/IMRN/2006/48306), [arXiv, §4.1, Prop. 6 and Lemma 1](https://arxiv.org/pdf/math/0505552). The present proof uses the defining sine determinantal correlations; the required small-cluster estimate, normalization and endpoint construction are derived above. No literature-priority claim is made. Finite Lean and computational controls verify explicitly identified algebra and finite examples, not the spectral realization, general pressure convergence, or Palm asymptotics as machine-certified theorems.
