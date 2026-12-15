# Uniform critical-scale position anti-sparsity for every physical quasimode

**BGS-TRACE-760.** 15 December 2026.

## U1. Theorem

Let \(U_N=\exp(i\tau N A_N)M_N\) be the original zero-character physical unitary at the literal kick \(\tau=10^{-80}\). Through all odd N, for each fixed \(D<\infty\) and every sequence \(\epsilon_N\downarrow0\),
\[
 \sup_{\substack{\|\psi\|_2=1,\ |\lambda|=1\\
           \|(U_N-\lambda)\psi\|_2\le\epsilon_N}}
 \ \sup_{|A|\le D\sqrt N}\ \sum_{i\in A}|\psi(i)|^2
       \longrightarrow 0 .                                          \tag{U1}
\]
The inner supremum is over **arbitrary** subsets of position sites. Both the state and the set may vary with N. No weak-limit regularity, phase averaging, arithmetic condition beyond odd N, simplicity assumption, entropy hypothesis or quantitative rate of quasimode accuracy is required. This includes every individual eigenvector and every unit vector in any spectral subspace cut out by an arc of vanishing width. The result is not a microscopic crowding bound and does not determine the unmarked form factor.

The proof uses K2--K8 and K10 from [TRACE-758](physical_native_pinned_critical_sparsity.md) as the regular-case input. S1--S6 below exclude the atomic and singular diffuse alternatives using positive matrix-valued semiclassical measures, three time coordinates and a real-variable quantile obstruction. All time lags are fixed before the dimension tends to infinity. The density-one observation K9 of TRACE-758 is not used. The S1--S6 argument applies to other torus quantizations with this regular-case input, fixed-symbol Egorov, finite-sheet fixed-power kernels, and nonsingular pairs of position-time coordinates with a uniform exponential bound on each individual sheet amplitude in the lag. These requirements, including the last uniformity only after fixing the lag and taking the dimension limit, are verified here for the pinned family.

## S1. Selecting a potentially singular critical set

Assume critical mass survives, along some sequence of \(o(1)\) quasimodes \(U\psi=\lambda\psi+o(1)\), \(|\lambda|=1\), on sets of at most \(D K,\ K=\sqrt N\) sites. Trim away probabilities below \(c/K\) and above \(C/K\) with c small and C large, preserving mass at least \(\delta>0\). For the upper trim use K3's preliminary \(o(K)\)-site bound by contradiction with \(C\to\infty\); C can therefore be fixed. Extract a limit \(\kappa\) of \(K^{-1}\sum_{x\in A}\delta_{x/N}\) on the retained sets. The lower trim and K10 imply that \(\kappa\) is singular. If it has an atom, keep only the sites in neighborhoods shrinking slowly to this one atom so the new \(\kappa\) is supported on that single position \(q_0\) and retained mass is still bounded below (decrease \(\delta\)). Otherwise \(\kappa\) is nonatomic.

## S2. The matrix of time-translated states

Put \(f=P_A\psi,\ v_j=\lambda^{-j}U^jf,\ 0\le j<L\) for each fixed L. The quasimode condition implies
\[
  \liminf_N\Big\|\sum_j v_j\Big\|^2\ge\delta^2 L^2.
\]
Here F denotes the unreflected physical classical map of K2. We use only smooth fixed-symbol calculus. For clarity, write \(\operatorname{Op}_N\) in the ordinary Weyl convention of physical_native_weyl_column_morse.md before (Q3). For fixed smooth test functions the product rule has \(o(1)\) operator error by the exact Weyl multiplication factors, convergence on individual pairs of Fourier harmonics and absolute Fourier summability. The same holds for
\[
  U^{-j}\operatorname{Op}_N(c)U^j=\operatorname{Op}_N(c\circ F^j)+o(1).
\]
Indeed the sine expansion in (Q3) gives an \(O_c(N^{-2})\) operator error for the infinitesimal comparison by summing absolute coefficients, since g has finite Fourier support and c is smooth. Integrate along the fixed smooth flow by Duhamel; conjugation by the positive kick pulls back by \(\Phi_\tau\) and the metaplectic covariance (3.5) pulls back by S, giving \(U\operatorname{Op}(c)U^*=\operatorname{Op}(c\circ S\circ\Phi_\tau)+o(1)\) in the ordinary coordinates where \(F=\Phi_{-\tau}\circ S^{-1}\). This is the map in (2.4) of the fixed-power source. Iterate only a fixed number of times.

Take weak matrix Wigner limits \(\Omega_{jk}(c)=\lim\langle v_j,\operatorname{Op}_N(c)v_k\rangle\), with the first input conjugated. These are positive matrix measures: take subsequences on trigonometric polynomials, approximate fixed smooth symbols in Fourier \(\ell^1\), and use the smooth square root of \(c+\epsilon\) for nonnegative smooth c, the fixed product rule and \(\epsilon\downarrow0\) to prove positivity on each scalar polarization. This gives bounded functionals in the uniform norm and hence measures. Write \(d\Omega=M\,d\omega,\ \omega=\operatorname{Tr}\Omega\). Then \(M\ge0,\ \operatorname{Tr}M=1\) almost everywhere and \(\omega(\mathbb T^2)\le L\). In particular \(\int {\bf1}^*M{\bf1}\,d\omega\ge\delta^2 L^2\).

## S3. Total variation in endpoint charts and single-sheet atom bounds

Let F be the physical classical map, \(q_j(z)=q(F^{-j}z)\). For \(k>j\), fixed smooth endpoint tests A,B on the circle and c on phase space, Egorov and the product rule give
\[
 \int A(q_j)c B(q_k)\,d\Omega_{jk}
   =\lim_N \lambda^{j-k}
       \langle f,D_A\operatorname{Op}_N(c\circ F^j)U^{k-j}D_B f\rangle .
\]
The right side uses grid diagonal multipliers \(D_A,D_B\); if the scalar phase does not separately converge, keep it inside the limit. In the fixed sheet representation (8.1)–(8.2) the left symbol acts to leading order by evaluating \(c\circ F^j\) at the output point of each individual sheet. Indeed for a fixed Fourier harmonic \((p,l)\) the Weyl rule shifts the output grid by l, multiplying by \(e(p(x+l/2)/N)\). Taylor of each lifted action contributes \(e(l\Phi_1)\), the ordinary output momentum. Extend slightly through endpoints by the sheet comb identities (or first discard the O(1) boundary sites for each fixed shift; the matrix elements tested on trimmed f there contribute \(o(1)\) by flatness and \(|f_i|\le\sqrt{C/K}\)). The fixed-sheet approximation has \(o(1)\) operator error before the insertion; the entrywise Taylor remainder \(O_{k-j}(N^{-3/2})\) times a fixed harmonic constant costs \(o(1)\). Approximation of c in smooth Fourier norm justifies the formula since \(\ell^1\) controls the operator error. In particular the bound on the leading symbols uses \(\|c\|_\infty\), **not** their derivative norms.

Each sheet has entries bounded by \(C_{k-j}/K\), and \(|f_i|\le\sqrt{C/K}\). Thus the displayed integral is bounded by
\[
 C'_{k-j} \|c\|_\infty\!\int |A|\,d\kappa\int |B|\,d\kappa.
\]
Taking the supremum over smooth \(|c|\le1\) and then using nonnegative endpoint tests gives
\[
       (q_j,q_k)_*|\Omega_{jk}|\le C'_{k-j}\,\kappa\otimes\kappa.       \tag{1}
\]
Indeed smooth tests approximate the polar function of the finite measure in its own \(L^1\), and the resulting positive inequality on product tests extends to rectangles by regularity and to arbitrary continuous nonnegative functions by positive product partitions of unity. This use of total variation excludes cancellation between different momentum sheets. In addition every individual phase atom satisfies
\[
                 |\Omega_{jk}(\{z_0\})|\le C' \rho^{k-j},
                     \qquad 0<\rho<1.                              \tag{2}
\]
To see this, localize c about \(z_0\); at the fixed pair of endpoint positions there are finitely many distinct momentum sheets by the twist and invertibility. In sufficiently small endpoint neighborhoods at most one sheet per lifted chart can meet this phase cutoff; restrictions can be chosen separately for every fixed lag. If one endpoint is a cut point, split into the at most four one-sided chart pairs. For all other endpoint pairs the cutoff vanishes on the graph when small enough by continuity of F. The absolute coefficient of an individual sheet in (8.1) is \(N^{-1/2}(\partial_r Q_{k-j})^{-1/2}\). The global twist (3.4) therefore bounds it by \(C_0 \rho^{k-j}/K\) with constants independent of the lag. The same trimmed-vector argument and shrinking smooth cutoffs give (2); their derivatives do not appear in the limiting estimate. Diagonally \((q_j)_*\Omega_{jj}\) is the limiting position measure of f by Egorov.

## S4. Exclusion of a limiting position atom

In the single-atom case \(M_{jj}\) vanishes outside \(q_j=q_0\). Thus at any point with fewer than \(\epsilon L\) such visits one has \({\bf1}^*M{\bf1}\le\epsilon L\operatorname{Tr} M\). All points with at least \(\epsilon L\) visits belong to a **fixed finite set** depending only on \(\epsilon,q_0\) once L is large. Indeed at least \(\epsilon L/2\) consecutive return gaps are at most \(4/\epsilon\). The corresponding earlier orbit points are in a finite set S since two prescribed positions at fixed distinct times have only finitely many preimages by twist. Some state is repeated at least \(\epsilon L/(2|S|)\) times, forcing periodicity with period at most \(4|S|/\epsilon\). Hence the original point lies on one of finitely many such orbits. By (2) the contribution of the finite set to \(\int{\bf1}^*M{\bf1}\,d\omega\) is \(O_\epsilon(L)\), including the diagonal. The whole integral is at most \(\epsilon L^2+O_\epsilon(L)\), impossible for small \(\epsilon\).

## S5. A triangle of times in the diffuse case

In the nonatomic case suppose first that the undirected graph of nonzero off-diagonals of M is triangle free at almost every point. Write \(M_{jk}=\langle u_j,u_k\rangle\). The vectors at the neighbors of j are mutually orthogonal, so
\(\sum_{k\sim j}|\langle u_j,u_k\rangle|\le\|u_j\|(\sum_k\|u_k\|^2)^{1/2}\)
by Cauchy and Bessel after normalizing the neighbor vectors. Thus \({\bf1}^*M{\bf1}\le (1+\sqrt L)\operatorname{Tr}M\), contradicting S2 for large L. Fix a triangle occurring on a positive-measure set, with the three entry moduli bounded below there. Restrict \(\omega\) to it and a sufficiently small chart. The three position coordinates \(x,y,z\) at the corresponding distinct times satisfy \(z=h(x,y)\) with both partials nonzero, since every two time coordinates have independent differentials by twist. Work in a rectangular chart and change coordinate signs so h increases in each variable and its partials are bounded above and below by positive constants. By (1) any pair of these coordinates has distribution absolutely continuous relative to \(\kappa\otimes\kappa\) in the appropriate coordinates, so all three marginals are singular nonatomic and each pair is absolutely continuous relative to the product of **its own** marginals. The latter follows since the pair density vanishes where either marginal density with respect to the corresponding copy of \(\kappa\) vanishes.

## S6. The three-chart obstruction

The elementary three-chart obstruction. Normalize the restricted law to a probability. Take the increasing quantiles \(X(u),Y(v)\) of the x,y marginals and the continuous distribution function \(F_Z\) of z. Passing to marginal probability coordinates sends each marginal to Lebesgue measure on \([0,1]\), and the three pairs to absolutely continuous measures. In these coordinates
\[
          w=W(u,v)=F_Z(h(X(u),Y(v)))
\]
almost surely. The function W is monotone in both variables. At almost every point for the joint \((u,v)\)-law both partial derivatives of W exist, are finite, and are strictly positive. Existence and finiteness follow by monotonicity and pair density. For positivity, condition on v: the distribution of w given v is almost surely absolutely continuous. The set of u where the derivative of \(W(\cdot,v)\) vanishes has image of Lebesgue measure zero. Indeed for each \(\epsilon>0\) take the increasing union over n of sets with all local difference quotients at distances below \(1/n\) bounded by \(\epsilon\); subdividing into intervals shorter than \(1/n\) bounds the image lengths in total by \(\epsilon\), then let \(\epsilon\downarrow0\). The same proof applies to the other derivative.

By Fubini there is one fixed interior v and a positive Lebesgue measure set E of u, away from endpoints, with
\[
      W(u,v+c t)<W(u+t,v)<W(u,v+C t)
\]
for fixed \(0<c<C\) and all sufficiently small \(t>0\) uniformly on E. This follows by restricting the two positive derivatives to a common bounded range bounded away from zero and their one-sided difference quotients to that range for a common sufficiently small radius, using monotonicity to check the bounds on rational increments. Strict order under \(F_Z\) implies strict order of the h arguments. By the two-sided derivative bounds for h,
\[
 A_0 G(c t)\le X(u+t)-X(u)\le A_1 G(C t),
        \qquad G(t)=Y(v+t)-Y(v)>0,                                \tag{3}
\]
with fixed positive constants. Here quantiles of nonatomic distributions are strictly increasing (jumps are allowed). G is doubling at small t: choose a fixed integer M with \(cM\ge2C\). For every sufficiently small t there exists u with \(u,u+t,\ldots,u+(M-1)t\in E\) by continuity of translations of the indicator of E in \(L^1\). Apply the lower estimate of (3) at step Mt and the upper estimate on the M steps to get \(A_0G(2Ct)\le M A_1G(Ct)\). Thus both sides of (3) may be taken comparable to \(G(t)\) uniformly on E.

For a singular nonatomic x distribution the monotone quantile X has derivative zero almost everywhere. Indeed almost all u are mapped into one fixed null set; a positive finite derivative would put a positive-measure subset on countably many pieces with a Lipschitz inverse, impossible. The Stieltjes variation of X is therefore a singular measure. By (3), \(G(t)/t\to0\). Take a compact positive-measure subset of E of zero Stieltjes mass on which X is continuous at every point (omit its countably many jump points), and rename it E. At a density point \(u\in E\) consider the complementary gaps inside \((u,u+t)\), counting any truncated last gap. Their lengths \(\ell\) sum to \(o(t)\); each has its left endpoint in E. All variation of X on this interval comes from these gaps. Each costs at most \(C' G(\ell)\) by (3), using \(2\ell\) instead at a truncated endpoint if necessary and then doubling to cover jumps. Choose a sequence \(t\downarrow0\) with
\(\sup_{0<\ell\le t}G(\ell)/\ell\le 2G(t)/t\), possible by taking successive near-maximizers on shrinking intervals since this positive ratio tends to zero. Total variation on the gaps is then \(o(G(t))\), contradicting the lower bound in (3). This proves the obstruction.

These contradictions exclude every possible weak limit of a retained set of positive mass. This proves U1. In particular at the square-root positional scale the arithmetic possibility of concentration on combs or other sparse sets does not persist for the actual fixed nonzero kick. The argument does not bound spectral multiplicities, yield a power rate, or estimate powers of the nonunitary spectra produced by deleting individual edges.
