# Corrected native primitive-orbit contractions and full-band factorial product

**Claim:** BGS-TRACE-1134.

**Scope.** Original pin \(\tau=10^{-80}\), zero character, \(N=41^n\), unchanged TRACE-765 corrected orbit coefficients for the actual classical map \(F\) and its calibrated prequantum lift. This is a theorem for those coefficients, whose scalar trace sum is exponentially close to the trace of the conditioned corrected **outer band**, not exponentially close to \(\operatorname{Tr}U_N^m\) at \(m\asymp N\). It does not apply verbatim to the literal exact W6 sector coefficients, and says nothing by itself about the value of the complete unmarked count law or \(V_N\).  The new input for an equal-clock same-sign collision is the actual damped level-\(2N\) action estimate (C) in [the auxiliary transfer theorem](native_pressure_zero_action_dephasing_and_primitive_determinant.md).

## 1. One orbit, arbitrarily many trace factors

Index genuine **geometric primitive orbits** \(O\) of \(F\) by their least period \(d=d_O\). Let \(\Lambda_O\ge 5^d\) be the expanding multiplier over one turn. The calibrated holonomy and feedback phase over one primitive turn have product \(\zeta_O\in S^1\), including the exact \(e^{B_d/N}\). At a repeated period \(m=k d\) both holonomy and feedback multiply/add exactly (the periodic lifted fibre is unique). Because all \(d\) rooted copies have the same weight, the contribution of the full orbit is exactly
\[
 b_m(O)=d\,\frac{\Lambda_O^{-k/2}}{1-\Lambda_O^{-k}}\,\zeta_O^k
 \quad(d\mid m),\qquad b_m(O)=0\quad(d\nmid m).
\tag{1}
\]
Thus \(P_N(m)=\sum_O b_m(O)\) is TRACE-765's corrected coefficient. Put \(b^+_m=b_m,b^-_m=\overline b_m\). Signed clocks are indexed by *factor*, so repeated frequencies remain separate labelled indices. For \(J\) a nonempty finite factor set, define its weak single-orbit block
\[
 K_J=\sum_O\prod_{i\in J}b_{m_i}^{\epsilon_i}(O).
\]
Distinct blocks in a weak equality sum need not be distinct orbits. This is important for exact factorization.

The classical inverse determinant bound is the constant-mark case of the maintained `weighted_periodic_equidistribution.md`, §1 (T), equivalently the classical trace proof already used in W6. The determinant weight and period agree for inverse dynamics, so the convention for F is immaterial here:
\[
 S_d=\sum_{F^d x=x}|\det(I-DF^d(x))|^{-1}=1+O(\theta^d),\qquad \theta<1.
\tag{2}
\]
In particular \(\sum_{O:d_O=d}d\Lambda_O^{-1}\le S_d\le C\). If \(r=|J|\ge2\) and \(L=\sum_{i\in J}m_i\), (1) at a fixed allowed \(d\mid\gcd(m_i:i\in J)\) gives the absolute bound
\[
 \sum_{O:d_O=d}\prod_i|b_{m_i}(O)|
 \le C_r d^{r-1}5^{-(L/2-d)}.
\tag{3}
\]
Indeed factor \(\Lambda_O^{-1}\) and use \((1-\Lambda_O^{-k})^{-1}\le5/4\). If \(r\ge3\), then \(d\le L/r\) and so \(L/2-d\ge L/6\). If \(r=2\) and the two clocks differ, their two distinct positive repetition numbers sum to at least 3, giving the same inequality. Summing over allowed \(d\) therefore bounds **the sum of absolute orbit products**, not only the signed block, by
\[
 C_r(1+L)^r5^{-L/6}
 \quad(r\ge3,\ \text{or }r=2\text{ with unequal clocks}).
\tag{4}
\]
This handles repetitions without putting an equal-clock or same-phase assumption into a higher block.

For a pair whose clocks are both \(m\) and signs opposite, (1) gives
\[
 K_{+,-}(m,m)=\sum_{d\mid m}d\sum_{\substack{x\in\operatorname{Fix}F^m\\\mathrm{least}(x)=d}}|\det(I-DF^m(x))|^{-1}
 =m+O(m\theta_1^m)
\tag{5}
\]
for fixed \(\theta_1<1\). Relative to \(m S_m\) only the weights for \(d\le m/2\) change. At a fixed such \(d\), their inverse determinant total is at most \(C5^{-(m-d)}\) by (2), after factoring \(\Lambda_O^{-1}\). The sum is \(O(5^{-m/2})\); (2) proves (5). In particular \(\sum_O|b_m(O)|^2\le C m\) at every \(m\).

For equal clocks and identical signs, keep \(d=m\) first. Then \(\sum_{O:d=m}b_m(O)^2\) is \(m\) times the primitive part of the full inverse determinant action sum at auxiliary level \(2N\), with exact doubled physical phase \(2B_m/N\). In the convention \(\exp(c B_m/\ell)\), it is \(\ell=2N,c=4\), not \(c=2\). The damped transfer bound is \(C N .6^m\) before the factor \(m\). Subtracting its nonprimitive roots and adding back the correct \(d<m\) products in \(K_{+,+}\) cost \(O(m5^{-m/2})\) by the same absolute estimate as above. Conjugation handles minus/minus. Hence for fixed \(\rho<1\),
\[
 |K_{\pm,\pm}(m,m)|\le C m\min(1,N\rho^m).
\tag{6}
\]
The bound without exponential is Cauchy or (5). This signed pair conclusion uses the auxiliary **inverse determinant** weight at tensor level \(2N\); it does not apply that gap to a half-density singleton.

## 2. Finite canonical products and exact injectivity inversion

Let \(I\) be a fixed set of \(r\) signed factors and \(\mathscr D_I\) the sum of their products over **injective** assignments \(i\mapsto O_i\); \(\mathscr D_\varnothing=1\). Finite set-partition Möbius inversion (or inclusion-exclusion of equality partitions) is exactly
\[
 \mathscr D_I=
 \sum_{\pi\in\mathcal P(I)}
 \prod_{J\in\pi}(-1)^{|J|-1}(|J|-1)!\,K_J.
\tag{7}
\]
Indeed for an orbit assignment with equality partition \(\sigma\), its coefficient is \(\sum_{\pi\le\sigma}\mu(0,\pi)=1_{\sigma=0}\). This holds at every \(N\) for the actual corrected coefficients, including simultaneous frequencies and all signs.

For any fixed \(0<a<b<\infty\), uniformly over all clocks \(m_i\in[aN,bN]\), classify blocks by (4)–(6). Set
\[
 W_{ij}=m_i\,1_{\{m_i=m_j,\ \epsilon_i=-\epsilon_j\}},\qquad p_i=P_N(m_i)^{\epsilon_i}
\]
where the superscript \(+\) means unchanged and \(-\) means conjugated. TRACE-765 gives \(|P_N(m)|\le C N e^{C m/N^2}\), hence \(O_b(N)\) per singleton. A partition containing any discarded block then has an exponentially small product, since all other factors/singletons are polynomially bounded. Replacing (5) by \(m\) costs exponentially too. Consequently for fixed \(a,b,r\) and some \(c_{a,r}>0\),
\[
 \mathscr D_I=\sum_{\text{partial labelled matchings }M\text{ on }I}
 (-1)^{|M|}\Big(\prod_{ij\in M}W_{ij}\Big)
 \Big(\prod_{i\notin V(M)}p_i\Big)+O_{a,b,r}(e^{-c_{a,r}N}).
\tag{8}
\]
A given exact equality partition consisting of a prescribed set of good pairs and singletons has subtotal with leading term \(\prod W_{ij}\,\mathscr D_{I\setminus V(M)}\). To check this, regard the prescribed blocks as grouped factor labels and apply the same injectivity inversion between groups. Any merged group involving one of the pairs has size at least 3 and is exponentially small. The other merges are exactly the injectivity correction on singletons. A prescribed partition with any other type of nonsingleton has exponentially small subtotal by the same argument: its block either stays put, with (4) or (6), or merges to size at least 3, with (4).

The error in (8) remains exponential after summing at most \(O(N^r)\) clock tuples and polynomially bounded coefficient arrays; with bounded interval-count Fourier weights \(O(1/N)\) at each factor, their canonical-band \(\ell^1\) norms are bounded, so there is not even this \(N^r\) loss. In (7) the singleton sums are computed *signed before taking bounds*, not by exponentially large absolute half-density masses. This avoids the otherwise invalid summation of a small collision error multiplied by all other absolute orbit assignments.

Optional replacement of a **scalar** singleton by \(\operatorname{Tr}(B_N^{m_i})\) is exponentially accurate by TRACE-765. Replacing by \(\operatorname{Tr}U_N^{m_i}\) instead only gives the separate size bound \(O(m_i/N)\) in unnormalized trace by a telescoping \(B_N-U_N=O(N^{-2})\), and does not preserve the exponential error asserted here. For the **exact physical W6** inverse determinant sector, its known balanced collision error is \(O(m^2N^{-2}e^{Cm/N^2}+N^{-1}m^3b^m)\), not exponentially small; no claim about its unbalanced block is needed here.

## 3. Full Fourier support: relative entire factorial factorization

Work in turns of the unfolded circle of circumference \(N\). Take a fixed finite collection of intervals \(I_j\), lengths \(L_j\), relative to common origin \(x\) (the intervals can move with \(N\), and only the lengths enter error bounds). Put
\[
 A_{j,m}=\frac1N(2e^{-a m/N}-e^{-2a m/N})\int_{I_j}e^{2\pi i m u/N}\,du,\quad
 X_j(x)=2\Re \sum_{m\ge1} A_{j,m}P_N(m)e^{2\pi i m x/N}.
\]
Thus \(X_j\) is the exactly corrected two-radius smoothed count minus \(L_j\). The same proof applies to any coefficients with \(|A_{j,m}|\le 2L_jN^{-1}e^{-a m/N}\) and \(|A_{j,m}|\le L_j/N\), irrespective of positivity of the underlying test. Here \(a=a_N>0\) can be fixed or tend to zero; assume \(a/N>C_0/N^2\) where \(C_0\) is the constant in \(|P_N(m)|\le C N e^{C_0m/N^2}\). In particular \(Na\to\infty\) suffices. For each orbit set its real contribution
\[
 z_{j,O}(x)=2\Re\sum_{k\ge1} A_{j,k d_O} b_{k d_O}(O)e^{2\pi i k d_O x/N}.
\]
For \(t=(t_j)\in\mathbb C^s\), put \(L(t)=\sum_j|t_j|L_j\), \(v_O(t,x)=\sum_jt_j z_{j,O}(x)\). Define the factorial product in increasing primitive period, with an entire factor per orbit,
\[
 \mathfrak F_N(t,x)=\lim_{D\to\infty}\prod_{O:d_O\le D}\big(1+v_O(t,x)\big).
\tag{9}
\]
This order is essential for the signed linear term. In that order the linear sum equals \(\sum_j t_j X_j(x)\): the repeated \(k\ge2\) contributions can be absolutely reordered, because at each summed time \(m\) their absolute coefficient is bounded by
\[
 C\sum_{d\mid m,\ d\le m/2}5^{-(m/2-d)}\le C',
\]
using \(\Lambda_O^{-1}\) as before, and the Fourier weights decay exponentially at every fixed \(N,a>0\). The un-repeated part is exactly the primitive coefficient at clock \(d\); the bound on \(P_N\) and the same absolute repeat bound imply convergence in the claimed order, uniformly in \(x\) at fixed \(N,a\).

From (1), the bound \(|A_{j,m}|\le L_j/N\) gives
\[
 |v_O(t,x)|\le C L(t)\,d_O N^{-1}\Lambda_O^{-1/2},\qquad
 \max_O|v_O|\le C L(t)/N,\qquad
 \sum_O|v_O|^3\le C L(t)^3/N^3 .
\tag{10}
\]
For the last inequality, factor \(\Lambda_O^{-1}\), apply (2) at each \(d\), and sum \(d^2 5^{-d/2}\). Also \(\sum_O|v_O|^2<\infty\) at every fixed \(N,a\): the decaying bound in \(m\) gives the extra factor \(e^{-a d_O/N}\) in the first estimate in (10), and the pressure mass leaves \(\sum_d d e^{-2a d/N}<\infty\). All statements are uniform in \(x\). Normal convergence on compact \(t\)-sets for the product of \((1+v_O)e^{-v_O}\), and convergence of the signed linear sums, prove existence and entire dependence in (9). Its labelled derivatives at zero are the full all-distinct assignment sums in this specified cutoff order.

Define the real deterministic covariance matrix
\[
 \Sigma_{ij,N}=2\Re \sum_{m\ge1}m A_{i,m}\overline{A_{j,m}}.
\tag{11}
\]
The \(e^{2\pi imx/N}\) factors cancel at opposite signs and equal clocks; interval offsets are retained in \(A_{i,m}\). Equations (4)–(6) now give, **uniformly** in \(x,a\) in the allowed range,
\[
 \sum_O z_{i,O}(x)z_{j,O}(x)
 =\Sigma_{ij,N}+O\!\left(\frac{L_i L_j(\log(2N))^2}{N^2}\right).
\tag{12}
\]
For justification of expanding the squares over \(m,n\), the sum of absolute orbit products in (4) is summable in \(m,n\) after the \(O(L_iL_j/N^2)\) bound; at \(m=n\) it is at most \(C m\), and exponential damping gives absolute convergence for fixed \(N,a\). Thus changes of summation order here are legitimate even though the original linear sum was only grouped. The equal opposite-sign error sums as \(\sum_m m\theta_1^m\); same-sign errors sum as \(\sum_m m\min(1,N\rho^m)=O((\log(2N))^2)\) by splitting at a constant multiple of \(\log(2N)\). Equation (12) does not rely on any actual spectral gap or short trace bound beyond TRACE-765.

For \(L(t)\le c N\) with an absolute sufficiently small \(c\), every \(|v_O|\le1/2\), so use each factor's analytic logarithm at zero and the cubic Taylor remainder bounded by \(C |v_O|^3\). Summing (10)–(12) proves the deterministic **relative** factorization
\[
 \boxed{
 \mathfrak F_N(t,x)=
 \exp\left(
 \sum_j t_j X_j(x)-\tfrac12 t^\mathsf T\Sigma_N t+R_N(t,x)\right),\quad
 |R_N(t,x)|\le C\left(
 \frac{L(t)^2(\log(2N))^2}{N^2}+\frac{L(t)^3}{N^3}\right).
 }
\tag{13}
\]
This holds for complex \(t\) in the indicated ball with signed tests too; positivity is not used. If a length is zero, its contribution is zero. The normalization is exactly the coefficient \(1/N\) in each interval-count Fourier term and unnormalized orbit traces \(P_N\). No uniform boundedness of high count moments is used. It is not valid to turn the relative remainder into an absolute high-moment error times an unknown unbounded count; the compact-band fixed-order conclusion (8) handles that situation with an exponential absolute remainder.

For example, one test gives
\[
 \mathfrak F_N(iu,x)
 =e^{iuX(x)}e^{u^2\Sigma_N/2}(1+O_u(L^2(\log N)^2/N^2+L^3/N^3))
\]
for fixed real \(u\) and bounded \(L\), with relative error uniform in \(x\). Recovering the actual characteristic function still requires evaluating the signed distinct-orbit product. The inverse Gaussian factor on the imaginary axis is deterministic Wick subtraction, not a Gaussian law. At fixed canonical support, the coefficient hierarchy (8) gives the associated Wick polynomials after summing the clock variables. All complete same-orbit collisions are thereby accounted for at every fixed order. Off-diagonal classical shadowing families (different geometric orbits, even if actions coincide), the full count law and the pinned \(V_N\) remain unevaluated.

## 4. Novelty/scope check

Prior [TRACE-017](factorial_wkb_reduction.md) and [TRACE-020](factorial_ordered_diagonal.md) already use factorial partitions at the distinct eigenvalue-label level; [TRACE-684, W17](physical_native_split_line_fejer_bridge.md) separately suppresses older signed repeats. Here the equality partitions are geometric primitive orbit identities in corrected trace coefficients. TRACE-450 is a different object: balanced site occupations in exact quantum coordinate histories under static independent site phases, at clocks \(o(N^{1/12})\). Same-primitive pair formulae in the maintained classical diagonal, W6, TRACE-690/693/696 and action filtration derive individual sector results or adjacent-clock sums. They do not provide the corrected unbalanced equal-clock contraction or the exact all-clock factorial product (13). The same-orbit equality inversion and second-order log expansion are elementary; novelty here is their deterministic native application with repeated orbit feedback at the physical pin, exact equal-clock wrong-sign dephasing at auxiliary level \(2N\), and fixed down to submicroscopic radial regularization without errors multiplied by high spectral moments. No novelty priority claim is made.


## 5. Evaluated renormalized all-distinct limit at vanishing radial width

Fix bounded intervals \(I_j=[A_j,B_j]\) with endpoints independent of \(N\); intervals may overlap or have shared endpoints. Degenerate intervals contribute zero. Let \(s_j(v)\) equal \(+1\) at \(B_j\), \(-1\) at \(A_j\), and zero at other endpoints. Assume \(a=a_N\downarrow0\), \(Na\to\infty\), and put \(S=\log(1/a)\). There is an **evaluated** all-distinct product limit in \(L^1(dx/N)\) at common uniform origin, for every fixed \(u\in\mathbb R^s\):
\[
 \mathfrak F_N(iu/\sqrt S,x)\ \longrightarrow\
 \exp\!\left(\tfrac12u^\mathsf T\Gamma u\right),\qquad
 \Gamma_{ij}=\frac1{2\pi^2}\sum_{\text{all endpoint locations }v}s_i(v)s_j(v).
\tag{14}
\]
In particular a fixed positive-length interval has diagonal \(\Gamma_{ii}=1/\pi^2\); two adjacent intervals with the same shared endpoint on opposite sides have entry \(-1/(2\pi^2)\). The matrix is positive semidefinite because it is an endpoint-incidence Gram matrix.

For details, write
\[
 A_{j,m}=\frac{2e^{-am/N}-e^{-2am/N}}{2\pi i m}
             \sum_vs_j(v)e^{2\pi i m v/N}.
\]
Thus (11) gives exactly
\[
 \Sigma_{ij,N}=\frac1{2\pi^2}\sum_{v,w}s_i(v)s_j(w) H_{N,a}(v-w),
\]
\[
 H_{N,a}(\delta)
 =-4\log|1-e^{(-2a+2\pi i\delta)/N}|
  +4\log|1-e^{(-3a+2\pi i\delta)/N}|
  -\log|1-e^{(-4a+2\pi i\delta)/N}|.
\tag{15}
\]
This is the absolutely convergent harmonic series formula, since the squared multiplier coefficients are \(4,-4,1\). At \(\delta=0\) each log is \(\log(ja)-\log N+O(a/N)\) for \(j=2,3,4\), giving \(H_{N,a}(0)=\log N+S+O(1)\). At fixed nonzero \(\delta\), each log is \(\log |ja-2\pi i\delta|-\log N+O_\delta(1/N)\), giving \(H_{N,a}(\delta)=\log N+O_\delta(1)\). The common \(\log N\) cancels since \(\sum_v s_j(v)=0\); this proves \(\Sigma_N/S\to\Gamma\) even if \(\log N/S\) diverges.

For the linear term in (13), the true unitary two-radius smoothing is nonnegative, with mean exactly \(L_j\), by the kernel \(2P_r-P_{r^2}\ge0\). The corrected Poisson versus true one-radius Poisson comparison in [the corrected orbit determinant theorem](native_corrected_orbit_determinant_micro_matching.md) gives \(L^1(dx/N)\) error at most \(C L_j/(Na)+ C L_j N^{-\delta}\) after integrating over the two shifted radii separately and using their unit masses. In particular \(\|X_j\|_1\le 2L_j+o(1)\); no square or higher uniform integrability is asserted. As \(X_j\) is real, \(\|e^{i u\cdot X/\sqrt S}-1\|_1\le \|u\cdot X\|_1/\sqrt S\to0\). Applying (13) with \(t=i u/\sqrt S\) and its uniform remainder proves (14), including the numerical sign in the real exponential.

One can also stabilize both radii a common distance inward, and get a negative-Laplace version. This is **optional**, and modifies only the smoothing multiplier to \(e^{-c_0m/N^2}(2e^{-am/N}-e^{-2am/N})\) for a fixed \(c_0\) larger than the conditioned \(B_N\) outer-band uniform eigenradius error in logarithmic units. All of §3 remains true and (15) simply uses \(ja+2c_0/N\) for \(ja\); this leaves (14) unchanged because \(Na\to\infty\). For every eigenvalue of \(B_N\), even if \(B_N\) is not normal, its two real positive Poisson width parameters are \(\eta=\xi+c_0/N^2-\log|\lambda|\ge\xi\) and \(\eta+\xi\), with \(\xi=a/N\). Let \(P_\eta(\phi)=\sinh\eta/(\cosh\eta-\cos\phi)\). Since
\[
 \max_\phi\partial_\eta\log P_\eta(\phi)
 =\coth\eta-\tanh(\eta/2)=1/\sinh\eta\le1/\eta,
\]
we have \(P_{\eta+\xi}/P_\eta\le(\eta+\xi)/\eta\le2\). The two-radius difference for each eigenvalue is therefore nonnegative. It has mean one, and the trace of the resolvent counts all eigenvalues with algebraic multiplicity, so the \(B_N\) smoothed count is nonnegative, with mean \(L_j\). TRACE-765's normalized analytic orbit-log derivative residual is \(O(N^{-\delta})\) on the shared closed unit disk, hence the corrected count satisfies \(X_j\ge-L_j(1+CN^{-\delta})\) pointwise and has exact mean zero. For real \(t_j\le0\), all product factors in (9) are positive in the ball of (13), and Jensen plus that deterministic lower bound give the evaluated logarithmic asymptotic
\[
  \log\mathbb E_x\mathfrak F_N(t,x)
       =-\tfrac12 t^\mathsf T\Sigma_Nt+O\!\left(L(t)+
        \frac{L(t)^2(\log(2N))^2}{N^2}+\frac{L(t)^3}{N^3}\right).
\tag{16}
\]
For fixed such \(t\), the logarithm divided by \(S\) tends to \(-t^\mathsf T\Gamma t/2\), including if the quadratic form vanishes. For complex \(b\) with \(\Re b_j\le0\) and \(t=b/\sqrt S\), the common lower bound keeps \(|e^{t\cdot X}|\) uniformly bounded, and the \(L^1\) scalar limit is \(e^{-b^\mathsf T\Gamma b/2}\). The per-orbit logarithm and the normalization are those of (13); no positivity is needed for the unshifted imaginary-axis statement.

These are values of the **all-distinct signed factorial generating product under a vanishing radial regulator**, not laws of the original microscopic count at fixed test, not Gaussianity of its moments, and not an evaluation of the canonical form factor. The diverging reference logarithm in (15) comes from times extending to \(m\sim N/a\); the fixed count \(X_j\) disappears on the \(\sqrt S\) scale by \(L^1\) alone. Differentiating (14) to obtain moment convergence is not warranted.
